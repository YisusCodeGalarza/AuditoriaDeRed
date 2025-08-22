#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de Auditoría de Red Completa - Versión Mejorada
Autor: [Tu nombre]
Descripción: Herramienta profesional para análisis y auditoría de redes locales
"""

import os
import sys
import time
import socket
import logging
import subprocess
import json
from datetime import datetime, timedelta

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('auditoria_red.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('AuditoriaRed')

# Intento de importación de librerías
try:
    import netifaces
except ImportError:
    print("Error: netifaces no está instalado. Ejecuta: pip install netifaces")
    sys.exit(1)

class AuditoriaRed:
    def __init__(self):
        """Inicializador de la clase AuditoriaRed"""
        self.resultados = {
            'descubrimiento': [],
            'puertos': [],
            'velocidad': {},
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'errores': [],
            'advertencias': []
        }
        
        try:
            self.interfaz = self.obtener_interfaz_activa()
            logger.info(f"Interfaz activa detectada: {self.interfaz}")
        except Exception as e:
            error_msg = f"Error al detectar interfaz activa: {e}"
            logger.error(error_msg)
            self.resultados['errores'].append(error_msg)
            self.interfaz = "wlp0s20f3"  # Tu interfaz WiFi
        
    def obtener_interfaz_activa(self):
        """Obtiene la interfaz de red activa automáticamente"""
        try:
            gateways = netifaces.gateways()
            default_interface = gateways['default'][netifaces.AF_INET][1]
            return default_interface
        except Exception as e:
            logger.warning(f"No se pudo determinar la interfaz automáticamente: {e}")
            return "wlp0s20f3"  # Valor por defecto basado en tu sistema
    
    def ejecutar_comando(self, comando, timeout=60):
        """Ejecuta un comando de sistema y retorna el resultado"""
        try:
            resultado = subprocess.run(comando, shell=True, capture_output=True, text=True, timeout=None)
            return resultado.stdout, resultado.stderr, resultado.returncode
        except subprocess.TimeoutExpired:
            return "", "Comando timeout", 1
        except Exception as e:
            return "", f"Error ejecutando comando: {e}", 1
    
    def descubrimiento_red_nmap(self):
        """Descubre dispositivos usando nmap (más confiable)"""
        logger.info("Iniciando descubrimiento de red con nmap...")
        
        try:
            # Ejecutar nmap para descubrir hosts con timeout más corto
            #comando = "sudo nmap -sn -T4 192.168.1.0/24"
            comando = "sudo nmap -sS -T4 -p 22,80,443,445,3389,8080  192.168.1.0/24"

            
            #comando = "sudo nmap  - -sS -T4 --open -p1-1000 192.168.1.0/24"
            stdout, stderr, returncode = self.ejecutar_comando(comando, timeout=None)
            
            if returncode != 0:
                error_msg = f"Error en nmap: {stderr}"
                logger.error(error_msg)
                self.resultados['errores'].append(error_msg)
                return []
            
            dispositivos = []
            lineas = stdout.split('\n')
            dispositivo_actual = {}
            
            for linea in lineas:
                if "Nmap scan report for" in linea:
                    # Guardar dispositivo anterior si existe
                    if dispositivo_actual:
                        dispositivos.append(dispositivo_actual)
                    
                    # Nuevo dispositivo
                    if "(" in linea and ")" in linea:
                        ip = linea.split("(")[1].split(")")[0]
                        nombre = linea.split("for")[1].split("(")[0].strip()
                    else:
                        ip = linea.split()[-1]
                        nombre = ip
                    
                    dispositivo_actual = {
                        'ip': ip,
                        'nombre': nombre,
                        'mac': 'Desconocida',
                        'fabricante': 'Desconocido'
                    }
                
                elif "MAC Address:" in linea and dispositivo_actual:
                    partes = linea.split("MAC Address:")
                    if len(partes) > 1:
                        mac_info = partes[1].strip()
                        if "(" in mac_info:
                            dispositivo_actual['mac'] = mac_info.split("(")[0].strip()
                            dispositivo_actual['fabricante'] = mac_info.split("(")[1].split(")")[0].strip()
                        else:
                            dispositivo_actual['mac'] = mac_info
            
            # Añadir el último dispositivo
            if dispositivo_actual:
                dispositivos.append(dispositivo_actual)
            
            self.resultados['descubrimiento'] = dispositivos
            logger.info(f"Descubrimiento completado. Encontrados: {len(dispositivos)} dispositivos")
            
            # Mostrar dispositivos encontrados
            for dispositivo in dispositivos:
                logger.info(f"Dispositivo: {dispositivo['ip']} - {dispositivo['mac']} - {dispositivo['fabricante']}")
            
            return dispositivos
            
        except Exception as e:
            error_msg = f"Error en descubrimiento de red con nmap: {e}"
            logger.error(error_msg)
            self.resultados['errores'].append(error_msg)
            return []
    
    def escaneo_puertos_nmap(self, ip, puertos=None, timeout=30):
        """Escanea puertos usando nmap con timeout configurable"""
        logger.info(f"Iniciando escaneo de puertos en {ip} con nmap")
        
        try:
            if puertos is None:
                #puertos = "21,22,23,80,443,3389"  # Puertos más comunes y rápidos
               puertos = ','.join(str(i) for i in range(1, 1001))

            # Usar -T4 para mayor velocidad y --host-timeout para evitar bloqueos
            comando = f"sudo nmap -T4 -p {puertos} --host-timeout {timeout}s {ip}"
            stdout, stderr, returncode = self.ejecutar_comando(comando, timeout=timeout + 10)
            
            if returncode != 0:
                if "timeout" in stderr.lower():
                    error_msg = f"Timeout escaneando {ip}. El host puede no responder."
                    logger.warning(error_msg)
                    self.resultados['advertencias'].append(error_msg)
                else:
                    error_msg = f"Error en escaneo nmap: {stderr}"
                    logger.error(error_msg)
                    self.resultados['errores'].append(error_msg)
                return []
            
            puertos_abiertos = []
            lineas = stdout.split('\n')
            
            for linea in lineas:
                if "/tcp" in linea and "open" in linea:
                    partes = linea.split()
                    if len(partes) >= 3:
                        puerto = partes[0].split('/')[0]
                        estado = partes[1]
                        servicio = partes[2] if len(partes) > 2 else "desconocido"
                        
                        try:
                            puerto_data = {
                                "puerto": int(puerto),
                                "servicio": servicio,
                                "estado": estado
                            }
                            puertos_abiertos.append(puerto_data)
                            logger.info(f"Puerto abierto: {puerto} ({servicio})")
                        except ValueError:
                            continue
            
            self.resultados['puertos'] = puertos_abiertos
            logger.info(f"Escaneo de puertos completado. Abiertos: {len(puertos_abiertos)} puertos")
            return puertos_abiertos
            
        except Exception as e:
            error_msg = f"Error en escaneo de puertos con nmap: {e}"
            logger.error(error_msg)
            self.resultados['errores'].append(error_msg)
            return []
    
    def test_velocidad_speedtest(self):
        """Test de velocidad usando speedtest-cli (más preciso)"""
        logger.info("Realizando test de velocidad con speedtest-cli...")
        
        try:
            # Ejecutar speedtest-cli con formato JSON
            comando = "speedtest --accept-license --accept-gdpr --format=json"
            stdout, stderr, returncode = self.ejecutar_comando(comando, timeout=120)
            
            if returncode != 0:
                error_msg = f"Error en speedtest: {stderr}"
                logger.error(error_msg)
                self.resultados['errores'].append(error_msg)
                return self.test_velocidad_alternativo()  # Fallback al método alternativo
            
            # Parsear resultados JSON
            datos = json.loads(stdout)
            
            resultados = {
                "download": round(datos['download']['bandwidth'] * 8 / 1_000_000, 2),  # Convertir a Mbps
                "upload": round(datos['upload']['bandwidth'] * 8 / 1_000_000, 2),      # Convertir a Mbps
                "ping": round(datos['ping']['latency'], 2),
                "servidor": datos['server']['name'],
                "proveedor": datos['isp']
            }
            
            logger.info(f"Test de velocidad completado: Download={resultados['download']} Mbps, Upload={resultados['upload']} Mbps, Ping={resultados['ping']} ms")
            self.resultados['velocidad'] = resultados
            return resultados
            
        except Exception as e:
            error_msg = f"Error en test de velocidad con speedtest-cli: {e}"
            logger.error(error_msg)
            self.resultados['errores'].append(error_msg)
            # Fallback al método alternativo si speedtest falla
            return self.test_velocidad_alternativo() 
    
    def test_velocidad_alternativo(self):
        """Test de velocidad alternativo (fallback)"""
        logger.info("Usando método alternativo de test de velocidad...")
        
        try:
            # Test de ping para medir latencia
            comando = "ping -c 4 8.8.8.8"
            stdout, stderr, returncode = self.ejecutar_comando(comando)
            
            if returncode == 0:
                lineas = stdout.split('\n')
                for linea in lineas:
                    if "avg" in linea and "rtt" in linea:
                        partes = linea.split('=')
                        if len(partes) > 1:
                            tiempos = partes[1].split('/')
                            if len(tiempos) >= 2:
                                ping_promedio = float(tiempos[1])
                                break
                else:
                    ping_promedio = 0
            else:
                ping_promedio = 0
            
            # Método simple de descarga
            import requests
            from datetime import datetime
            
            try:
                start_time = datetime.now()
                response = requests.get('http://httpbin.org/stream-bytes/100000', stream=True, timeout=10)
                total_bytes = 0
                
                for chunk in response.iter_content(chunk_size=1024):
                    if chunk:
                        total_bytes += len(chunk)
                        if total_bytes >= 100000:
                            break
                
                end_time = datetime.now()
                tiempo_descarga = (end_time - start_time).total_seconds()
                
                if tiempo_descarga > 0:
                    velocidad_mbps = (total_bytes * 8) / tiempo_descarga / 1_000_000
                else:
                    velocidad_mbps = 0
                    
            except requests.RequestException:
                velocidad_mbps = 0
            
            resultados = {
                "download": round(velocidad_mbps, 2),
                "upload": round(velocidad_mbps * 0.5, 2),
                "ping": round(ping_promedio, 2),
                "servidor": "Método alternativo",
                "proveedor": "No disponible"
            }
            
            logger.info(f"Test de velocidad alternativo: Download={resultados['download']} Mbps, Upload={resultados['upload']} Mbps, Ping={resultados['ping']} ms")
            return resultados
            
        except Exception as e:
            error_msg = f"Error en test de velocidad alternativo: {e}"
            logger.error(error_msg)
            return None

    def obtener_info_sistema(self):
        """Obtiene información del sistema para el reporte"""
        logger.info("Recolectando información del sistema...")
        
        info = {}
        
        # Hostname
        stdout, stderr, returncode = self.ejecutar_comando("hostname")
        info['hostname'] = stdout.strip() if returncode == 0 else "Desconocido"
        
        # Sistema operativo
        stdout, stderr, returncode = self.ejecutar_comando("lsb_release -d")
        info['sistema_operativo'] = stdout.replace("Description:", "").strip() if returncode == 0 else "Desconocido"
        
        # Interfaces de red
        stdout, stderr, returncode = self.ejecutar_comando("ip addr show")
        info['interfaces'] = stdout if returncode == 0 else "No disponible"
        
        # Gateway
        stdout, stderr, returncode = self.ejecutar_comando("ip route show default")
        info['gateway'] = stdout.strip() if returncode == 0 else "Desconocido"
        
        # Usuario
        info['usuario'] = os.getlogin()
        
        return info
    
    def generar_reporte_profesional(self):
        """Genera un reporte profesional con toda la información"""
        logger.info("Generando reporte profesional...")
        
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        nombre_archivo = f"Auditoria_Red_Profesional_{timestamp}.md"
        
        # Obtener información del sistema
        info_sistema = self.obtener_info_sistema()
        
        # Crear contenido del reporte
        contenido = f"""# 🔍 Reporte de Auditoría de Red Profesional

## 📋 Información General del Proyecto

| Parámetro | Valor |
|-----------|-------|
| **Fecha de Auditoría** | {self.resultados['timestamp']} |
| **Hostname** | {info_sistema['hostname']} |
| **Sistema Operativo** | {info_sistema['sistema_operativo']} |
| **Usuario** | {info_sistema['usuario']} |
| **Interfaz de Red** | {self.interfaz} |
| **Gateway** | {info_sistema['gateway']} |
| **Herramientas Utilizadas** | Nmap, Comandos de sistema |
| **Confidencialidad** | Alto - Uso Interno |

---

## 🌐 Resumen Ejecutivo

### 📊 Resumen de Hallazgos

**Dispositivos Encontrados:** {len(self.resultados['descubrimiento'])} dispositivos en la red

**Puertos Abiertos:** {len(self.resultados['puertos'])} puertos detectados

**Test de Velocidad:** {'Completado' if self.resultados['velocidad'] else 'No realizado'}

### 🚨 Puntos Críticos Identificados

{self.generar_alertas_seguridad()}

---

## 🖥️ Análisis de Dispositivos de Red

### 📈 Estadísticas de Dispositivos

**Total de dispositivos:** {len(self.resultados['descubrimiento'])}
**Dispositivos identificados:** {len([d for d in self.resultados['descubrimiento'] if d['fabricante'] != 'Desconocido'])}
**Dispositivos no identificados:** {len([d for d in self.resultados['descubrimiento'] if d['fabricante'] == 'Desconocido'])}

### 📋 Tabla Detallada de Dispositivos

| IP | MAC | Fabricante | Tipo Dispositivo | Estado |
|----|-----|------------|------------------|--------|
"""
        
        # Añadir información de dispositivos
        for dispositivo in self.resultados['descubrimiento']:
            tipo = self.identificar_tipo_dispositivo(dispositivo['fabricante'])
            estado = "✅ Activo"
            
            contenido += f"| {dispositivo['ip']} | {dispositivo['mac']} | {dispositivo['fabricante']} | {tipo} | {estado} |\n"
        
        contenido += """

---

## 🔌 Análisis de Puertos y Servicios

### 📊 Resumen de Puertos

**Puertos escaneados:** 21, 22, 23, 80, 443, 3389
**Puertos abiertos:** """ + str(len(self.resultados['puertos'])) + """
**Servicios identificados:** """ + ", ".join(set([p['servicio'] for p in self.resultados['puertos']])) + """

### 📋 Detalle de Puertos Abiertos

| Puerto | Servicio | Protocolo | Estado | Riesgo | Recomendación |
|--------|----------|-----------|--------|--------|---------------|
"""
        
        # Añadir información de puertos
        if self.resultados['puertos']:
            for puerto in self.resultados['puertos']:
                riesgo = self.clasificar_riesgo_puerto(puerto['puerto'])
                recomendacion = self.generar_recomendacion_puerto(puerto['puerto'])
                
                contenido += f"| {puerto['puerto']} | {puerto['servicio']} | TCP | 🔓 Abierto | {riesgo} | {recomendacion} |\n"
        else:
            contenido += "| No se encontraron puertos abiertos o el escaneo falló |\n"
        
        contenido += """

---

## 📡 Análisis de Rendimiento de Red

"""
        
        # Añadir información de velocidad si está disponible
        if self.resultados['velocidad']:
            velocidad = self.resultados['velocidad']
            contenido += f"""
### 🚀 Test de Velocidad de Internet

| Métrica | Valor | Evaluación |
|---------|-------|------------|
| **Descarga** | {velocidad['download']} Mbps | {self.evaluar_velocidad('download', velocidad['download'])} |
| **Subida** | {velocidad['upload']} Mbps | {self.evaluar_velocidad('upload', velocidad['upload'])} |
| **Ping** | {velocidad['ping']} ms | {self.evaluar_latencia(velocidad['ping'])} |

"""
        else:
            contenido += "**Test de Velocidad:** No realizado (problemas de conectividad)\n"
        
        contenido += """
---

## 🛡️ Análisis de Seguridad

### 🔒 Evaluación de Vulnerabilidades

""" + self.generar_analisis_seguridad() + """

---

## ⚠️ Incidencias y Errores

### 🔴 Errores Críticos

"""
        
        # Mostrar errores
        if self.resultados['errores']:
            for error in self.resultados['errores']:
                contenido += f"- ❌ {error}\n"
        else:
            contenido += "- ✅ No se registraron errores críticos\n"
        
        contenido += """
### 🟡 Advertencias

"""
        
        # Mostrar advertencias
        if self.resultados['advertencias']:
            for warning in self.resultados['advertencias']:
                contenido += f"- ⚠️ {warning}\n"
        else:
            contenido += "- ✅ No se registraron advertencias\n"
        
        contenido += """
---

## 📝 Recomendaciones y Plan de Acción

### 🎯 Prioridad Alta

""" + self.generar_recomendaciones_alta() + """

### 📋 Prioridad Media

""" + self.generar_recomendaciones_media() + """

### 💡 Mejoras Continuas

""" + self.generar_recomendaciones_baja() + """

---

## 👥 Información de Contacto

**Responsable de Seguridad:** Jesus Eduardo Galarza Unidepseguridad@Unidep.edu.mx  
**Urgencias:** +52 
**Siguiente Auditoría Programada:** """ + (datetime.now() + timedelta(days=90)).strftime("%Y-%m-%d") + """  

---

*Este reporte es confidencial y para uso exclusivo del departamento de TI.*
*Generado automáticamente por Sistema de Auditoría de Red v1.0 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
        
        # Guardar reporte
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write(contenido)
        
        logger.info(f"Reporte profesional guardado: {nombre_archivo}")
        return nombre_archivo

    # Funciones auxiliares
    def identificar_tipo_dispositivo(self, fabricante):
        tipos = {
            'Tenda Technology,Ltd.Dongguan branch': 'Router/Dispositivo Red',
            'Tuya Smart': 'Dispositivo IoT',
            'Amazon Technologies': 'Dispositivo IoT/Electrónica',
            'ASUSTek Computer': 'Computadora/Server',
            'Arcadyan': 'Router/Módem',
            'Unknown': 'Dispositivo No Identificado',
            'Desconocido': 'Dispositivo No Identificado'
        }
        return tipos.get(fabricante, 'Dispositivo Genérico')

    def clasificar_riesgo_puerto(self, puerto):
        riesgo = {
            21: 'MEDIO', 22: 'ALTO', 23: 'ALTO', 80: 'MEDIO', 
            443: 'MEDIO', 135: 'ALTO', 139: 'ALTO', 445: 'CRÍTICO', 
            3389: 'ALTO'
        }
        return riesgo.get(puerto, 'BAJO')

    def generar_recomendacion_puerto(self, puerto):
        recomendaciones = {
            21: 'Implementar FTP seguro (SFTP/FTPS)',
            22: 'Asegurar SSH con autenticación por clave',
            23: 'Deshabilitar Telnet (usar SSH)',
            80: 'Redirigir a HTTPS',
            443: 'Verificar certificado SSL',
            445: 'Deshabilitar SMB o asegurar configuración',
            3389: 'Restringir acceso RDP a IPs específicas'
        }
        return recomendaciones.get(puerto, 'Revisar configuración del servicio')

    def generar_analisis_seguridad(self):
        analisis = ""
        desconocidos = [d for d in self.resultados['descubrimiento'] if d['fabricante'] in ['Desconocido', 'Unknown']]
        if desconocidos:
            analisis += f"**⚠️ Se encontraron {len(desconocidos)} dispositivos no identificados.**\n\n"
            analisis += "Estos dispositivos podrían representar riesgos de seguridad. Se recomienda:\n"
            analisis += "- Investigar la procedencia de cada dispositivo\n"
            analisis += "- Verificar si son dispositivos autorizados\n"
            analisis += "- Aislar en red VLAN hasta su identificación\n\n"
        
        return analisis if analisis else "✅ No se detectaron problemas de seguridad críticos."

    def generar_alertas_seguridad(self):
        alertas = []
        desconocidos = len([d for d in self.resultados['descubrimiento'] if d['fabricante'] in ['Desconocido', 'Unknown']])
        if desconocidos > 0:
            alertas.append(f"{desconocidos} dispositivos no identificados")
        return ", ".join(alertas) if alertas else "Ninguna alerta crítica detectada"

    def evaluar_velocidad(self, tipo, valor):
        if tipo == 'download':
            return '✅ Excelente' if valor > 50 else '⚠️ Aceptable' if valor > 25 else '❌ Insuficiente'
        else:
            return '✅ Excelente' if valor > 20 else '⚠️ Aceptable' if valor > 10 else '❌ Insuficiente'

    def evaluar_latencia(self, valor):
        return '✅ Excelente' if valor < 50 else '⚠️ Aceptable' if valor < 100 else '❌ Problemática'

    def generar_recomendaciones_alta(self):
        recomendaciones = []
        desconocidos = len([d for d in self.resultados['descubrimiento'] if d['fabricante'] in ['Desconocido', 'Unknown']])
        if desconocidos > 0:
            recomendaciones.append("Investigar y identificar dispositivos desconocidos")
        return "\n".join([f"- {r}" for r in recomendaciones]) if recomendaciones else "- ✅ No se requieren acciones de alta prioridad"

    def generar_recomendaciones_media(self):
        return "- Realizar escaneo de vulnerabilidades más profundo\n- Revisar políticas de firewall"

    def generar_recomendaciones_baja(self):
        return "- Implementar monitoreo continuo de red\n- Realizar auditorías periódicas cada 3 meses"
    
    



    def mostrar_menu(self):
        """Menú interactivo mejorado"""
        while True:
            print("\n" + "="*50)
            print("       AUDITORÍA DE RED - MENÚ PRINCIPAL")
            print("         AUDITORÍA DE RED INTERACTIVA")
            print("       Herramienta de análisis de redes")
            print("        Jesus Eduardo Galarza Gonzalez ")
            print("            Redes y Conectividad")
            print("              Versión 1.0 - 2025")
            print("="*50)
            print("1. Descubrimiento de dispositivos (Nmap)")
            print("2. Escaneo de puertos en dispositivo")
            print("3. Test de velocidad de internet")
            print("4. Generar reporte completo")
            print("5. Realizar auditoría completa")
            print("6. Ver información del sistema")
            print("7. Ver log de errores")
            print("0. Salir")
            print("="*50)
            
            opcion = input("Selecciona una opción: ").strip()
            
            if opcion == "1":
                self.descubrimiento_red_nmap()
                
            elif opcion == "2":
                if not self.resultados['descubrimiento']:
                    print("Primero realiza un descubrimiento de red.")
                    continue
                    
                print("Dispositivos encontrados:")
                for i, dispositivo in enumerate(self.resultados['descubrimiento']):
                    print(f"{i+1}. {dispositivo['ip']} ({dispositivo['fabricante']})")
                
                try:
                    seleccion = int(input("Selecciona el número del dispositivo a escanear: ")) - 1
                    if 0 <= seleccion < len(self.resultados['descubrimiento']):
                        ip = self.resultados['descubrimiento'][seleccion]['ip']
                        puertos = input("Puertos a escanear (ej: 80,443,22) [Enter para escaneo completo de puertos]: ")
                        if not puertos:
                            puertos = None
                        self.escaneo_puertos_nmap(ip, puertos, timeout=15)
                    else:
                        print("Selección inválida.")
                except ValueError:
                    print("Por favor introduce un número válido.")
                    
            elif opcion == "3":
                self.test_velocidad_alternativo()
                
            elif opcion == "4":
                reporte = self.generar_reporte_profesional()
                if reporte:
                    print(f"[+] Reporte generado: {reporte}")
                else:
                    print("[-] Error al generar reporte")
                
            elif opcion == "5":
                print("[+] Iniciando auditoría completa...")
                self.descubrimiento_red_nmap()
                
                if self.resultados['descubrimiento']:
                    # Escanear puertos en dispositivos comunes
                    dispositivos_importantes = [d for d in self.resultados['descubrimiento'] 
                                              if d['fabricante'] not in ['Desconocido', 'Unknown']]
                    
                    for dispositivo in dispositivos_importantes[:20]:  # Máximo 2 dispositivos
                        print(f"Escaneando {dispositivo['ip']}...")
                        self.escaneo_puertos_nmap(dispositivo['ip'], timeout=10)
                
                self.test_velocidad_alternativo()
                reporte = self.generar_reporte_profesional()
                if reporte:
                    print(f"[+] Auditoría completa finalizada. Reporte: {reporte}")
                else:
                    print("[-] Auditoría completada con errores")
                
            elif opcion == "6":
                info = self.obtener_info_sistema()
                print("\n=== INFORMACIÓN DEL SISTEMA ===")
                print(f"Hostname: {info['hostname']}")
                print(f"Sistema Operativo: {info['sistema_operativo']}")
                print(f"Gateway: {info['gateway']}")
                print(f"Usuario: {info['usuario']}")
                
            elif opcion == "7":
                print("\n=== LOG DE ERRORES Y ADVERTENCIAS ===")
                if self.resultados['errores']:
                    print("\n🔴 ERRORES:")
                    for error in self.resultados['errores']:
                        print(f"  - {error}")
                if self.resultados['advertencias']:
                    print("\n🟡 ADVERTENCIAS:")
                    for warning in self.resultados['advertencias']:
                        print(f"  - {warning}")
                if not self.resultados['errores'] and not self.resultados['advertencias']:
                    print("✅ No hay errores o advertencias registradas")
                
            elif opcion == "0":
                print("Saliendo del programa...")
                break
                
            else:
                print("Opción no válida.")
            
            input("\nPresiona Enter para continuar...")

def main():
    """Función principal"""
    print("🔧 Auditoría de Red - Versión Mejorada")
    print("⚠️  Algunas funciones requieren sudo")
    
    auditoria = AuditoriaRed()
    auditoria.mostrar_menu()

if __name__ == "__main__":
    main()
