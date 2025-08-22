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
    import scapy.all as scapy
    from scapy.layers.l2 import ARP, Ether
except ImportError:
    print("Error: Scapy no está instalado. Ejecuta: pip install scapy")
    sys.exit(1)

try:
    import netifaces
except ImportError:
    print("Error: netifaces no está instalado. Ejecuta: pip install netifaces")
    sys.exit(1)

try:
    import requests
except ImportError:
    print("Error: requests no está instalado. Ejecuta: pip install requests")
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
    
    def ejecutar_comando(self, comando):
        """Ejecuta un comando de sistema y retorna el resultado"""
        try:
            resultado = subprocess.run(comando, shell=True, capture_output=True, text=True, timeout=30)
            return resultado.stdout, resultado.stderr, resultado.returncode
        except subprocess.TimeoutExpired:
            return "", "Comando timeout", 1
        except Exception as e:
            return "", f"Error ejecutando comando: {e}", 1
    
    def descubrimiento_red_nmap(self):
        """Descubre dispositivos usando nmap (más confiable que scapy)"""
        logger.info("Iniciando descubrimiento de red con nmap...")
        
        try:
            # Ejecutar nmap para descubrir hosts
            comando = "sudo nmap -sn 192.168.1.0/24"
            stdout, stderr, returncode = self.ejecutar_comando(comando)
            
            if returncode != 0:
                error_msg = f"Error en nmap: {stderr}"
                logger.error(error_msg)
                self.resultados['errores'].append(error_msg)
                return []
            
            dispositivos = []
            lineas = stdout.split('\n')
            
            for i, linea in enumerate(lineas):
                if "Nmap scan report for" in linea:
                    # Extraer IP
                    if "(" in linea and ")" in linea:
                        ip = linea.split("(")[1].split(")")[0]
                    else:
                        ip = linea.split()[-1]
                    
                    # Buscar MAC y fabricante en las siguientes líneas
                    mac = "Desconocida"
                    fabricante = "Desconocido"
                    
                    for j in range(i+1, min(i+5, len(lineas))):
                        if "MAC Address:" in lineas[j]:
                            partes = lineas[j].split("MAC Address:")
                            if len(partes) > 1:
                                mac_info = partes[1].strip()
                                if "(" in mac_info:
                                    mac = mac_info.split("(")[0].strip()
                                    fabricante = mac_info.split("(")[1].split(")")[0].strip()
                                else:
                                    mac = mac_info
                            break
                    
                    dispositivo = {
                        "ip": ip,
                        "mac": mac,
                        "fabricante": fabricante
                    }
                    dispositivos.append(dispositivo)
                    logger.info(f"Dispositivo encontrado: {ip} - {mac} - {fabricante}")
            
            self.resultados['descubrimiento'] = dispositivos
            logger.info(f"Descubrimiento completado. Encontrados: {len(dispositivos)} dispositivos")
            return dispositivos
            
        except Exception as e:
            error_msg = f"Error en descubrimiento de red con nmap: {e}"
            logger.error(error_msg)
            self.resultados['errores'].append(error_msg)
            return []
    
    def descubrimiento_red_arp(self):
        """Intenta descubrir dispositivos con arp-scan como fallback"""
        logger.info("Intentando descubrimiento con arp-scan...")
        
        try:
            comando = "sudo arp-scan --localnet --interface=wlp0s20f3"
            stdout, stderr, returncode = self.ejecutar_comando(comando)
            
            if returncode != 0:
                error_msg = f"Error en arp-scan: {stderr}"
                logger.error(error_msg)
                self.resultados['errores'].append(error_msg)
                return []
            
            dispositivos = []
            lineas = stdout.split('\n')
            
            for linea in lineas:
                partes = linea.split()
                if len(partes) >= 2 and partes[0].count('.') == 3:
                    ip = partes[0]
                    mac = partes[1]
                    fabricante = " ".join(partes[2:]) if len(partes) > 2 else "Desconocido"
                    
                    dispositivo = {
                        "ip": ip,
                        "mac": mac,
                        "fabricante": fabricante
                    }
                    dispositivos.append(dispositivo)
                    logger.info(f"Dispositivo encontrado: {ip} - {mac} - {fabricante}")
            
            self.resultados['descubrimiento'] = dispositivos
            logger.info(f"ARP-Scan completado. Encontrados: {len(dispositivos)} dispositivos")
            return dispositivos
            
        except Exception as e:
            error_msg = f"Error en arp-scan: {e}"
            logger.error(error_msg)
            self.resultados['errores'].append(error_msg)
            return []
    
    def escaneo_puertos_nmap(self, ip, puertos=None):
        """Escanea puertos usando nmap (mucho más confiable)"""
        logger.info(f"Iniciando escaneo de puertos en {ip} con nmap")
        
        try:
            if puertos is None:
                puertos = "21,22,23,25,53,80,110,135,139,143,443,445,993,995,1723,3306,3389,5900,8080"
            
            comando = f"sudo nmap -p {puertos} -sV {ip}"
            stdout, stderr, returncode = self.ejecutar_comando(comando)
            
            if returncode != 0:
                error_msg = f"Error en escaneo nmap: {stderr}"
                logger.error(error_msg)
                self.resultados['errores'].append(error_msg)
                return []
            
            puertos_abiertos = []
            lineas = stdout.split('\n')
            escaneando_puertos = False
            
            for linea in lineas:
                if "PORT" in linea and "STATE" in linea and "SERVICE" in linea:
                    escaneando_puertos = True
                    continue
                
                if escaneando_puertos and linea.strip() and not linea.startswith("Nmap"):
                    partes = linea.split()
                    if len(partes) >= 3:
                        puerto_info = partes[0].split('/')
                        if len(puerto_info) >= 1:
                            try:
                                puerto = int(puerto_info[0])
                                estado = partes[1]
                                servicio = partes[2] if len(partes) > 2 else "desconocido"
                                
                                if estado == "open":
                                    puerto_data = {
                                        "puerto": puerto,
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
    
    def test_velocidad(self):
        """Test de velocidad usando speedtest-cli si está disponible"""
        logger.info("Verificando speedtest-cli...")
        
        # Verificar si speedtest-cli está instalado
        stdout, stderr, returncode = self.ejecutar_comando("which speedtest-cli")
        
        if returncode != 0:
            error_msg = "speedtest-cli no está instalado. Instala con: sudo apt install speedtest-cli"
            logger.warning(error_msg)
            self.resultados['advertencias'].append(error_msg)
            return None
        
        try:
            logger.info("Ejecutando test de velocidad...")
            comando = "speedtest-cli --json"
            stdout, stderr, returncode = self.ejecutar_comando(comando)
            
            if returncode != 0:
                error_msg = f"Error en test de velocidad: {stderr}"
                logger.error(error_msg)
                self.resultados['errores'].append(error_msg)
                return None
            
            try:
                datos = json.loads(stdout)
                resultados = {
                    "download": round(datos.get('download', 0) / 1_000_000, 2),
                    "upload": round(datos.get('upload', 0) / 1_000_000, 2),
                    "ping": round(datos.get('ping', 0), 2)
                }
                
                logger.info(f"Test de velocidad: Download={resultados['download']} Mbps, Upload={resultados['upload']} Mbps, Ping={resultados['ping']} ms")
                self.resultados['velocidad'] = resultados
                return resultados
                
            except json.JSONDecodeError:
                error_msg = "No se pudo parsear el resultado de speedtest"
                logger.error(error_msg)
                self.resultados['errores'].append(error_msg)
                return None
                
        except Exception as e:
            error_msg = f"Error en test de velocidad: {e}"
            logger.error(error_msg)
            self.resultados['errores'].append(error_msg)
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
| **Interfaz de Red** | {self.interfaz} |
| **Gateway** | {info_sistema['gateway']} |
| **Herramientas Utilizadas** | Nmap, ARP-Scan, Speedtest-CLI |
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

**Puertos escaneados:** 21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1723, 3306, 3389, 5900, 8080
**Puertos abiertos:** """ + str(len(self.resultados['puertos'])) + """
**Servicios identificados:** """ + ", ".join(set([p['servicio'] for p in self.resultados['puertos']])) + """

### 📋 Detalle de Puertos Abiertos

| Puerto | Servicio | Protocolo | Estado | Riesgo | Recomendación |
|--------|----------|-----------|--------|--------|---------------|
"""
        
        # Añadir información de puertos
        for puerto in self.resultados['puertos']:
            riesgo = self.clasificar_riesgo_puerto(puerto['puerto'])
            recomendacion = self.generar_recomendacion_puerto(puerto['puerto'])
            
            contenido += f"| {puerto['puerto']} | {puerto['servicio']} | TCP | 🔓 Abierto | {riesgo} | {recomendacion} |\n"
        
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
            contenido += "**Test de Velocidad:** No realizado (speedtest-cli no disponible o error)\n"
        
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

**Responsable de Seguridad:** seguridad@empresa.com  
**Urgencias:** +1-234-567-8900  
**Siguiente Auditoría Programada:** """ + (datetime.now() + timedelta(days=90)).strftime("%Y-%m-%d") + """  

---

*Este reporte es confidencial y para uso exclusivo del departamento de TI.*
*Generado automáticamente por Sistema de Auditoría de Red v2.1 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
        
        # Guardar reporte
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write(contenido)
        
        logger.info(f"Reporte profesional guardado: {nombre_archivo}")
        return nombre_archivo

    # Funciones auxiliares (mantener las mismas del código anterior)
    def identificar_tipo_dispositivo(self, fabricante):
        tipos = {
            'Tenda Technology,Ltd.Dongguan branch': 'Router/Dispositivo Red',
            'Tuya Smart': 'Dispositivo IoT',
            'Amazon Technologies': 'Dispositivo IoT/Electrónica',
            'ASUSTek Computer': 'Computadora/Server',
            'Arcadyan': 'Router/Módem',
            'Unknown': 'Dispositivo No Identificado'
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
        desconocidos = [d for d in self.resultados['descubrimiento'] if d['fabricante'] == 'Desconocido']
        if desconocidos:
            analisis += f"**⚠️ Se encontraron {len(desconocidos)} dispositivos no identificados.**\n\n"
        return analisis if analisis else "✅ No se detectaron problemas de seguridad críticos."

    def generar_alertas_seguridad(self):
        alertas = []
        desconocidos = len([d for d in self.resultados['descubrimiento'] if d['fabricante'] == 'Desconocido'])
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
        desconocidos = len([d for d in self.resultados['descubrimiento'] if d['fabricante'] == 'Desconocido'])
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
            print("="*50)
            print("1. Descubrimiento de dispositivos (Nmap)")
            print("2. Descubrimiento de dispositivos (ARP-Scan)")
            print("3. Escaneo de puertos en dispositivo")
            print("4. Test de velocidad de internet")
            print("5. Generar reporte completo")
            print("6. Realizar auditoría completa")
            print("7. Ver información del sistema")
            print("8. Ver log de errores")
            print("0. Salir")
            print("="*50)
            
            opcion = input("Selecciona una opción: ").strip()
            
            if opcion == "1":
                self.descubrimiento_red_nmap()
                
            elif opcion == "2":
                self.descubrimiento_red_arp()
                
            elif opcion == "3":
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
                        self.escaneo_puertos_nmap(ip)
                    else:
                        print("Selección inválida.")
                except ValueError:
                    print("Por favor introduce un número válido.")
                    
            elif opcion == "4":
                self.test_velocidad()
                
            elif opcion == "5":
                self.generar_reporte_profesional()
                print("[+] Reporte generado exitosamente")
                
            elif opcion == "6":
                print("[+] Iniciando auditoría completa...")
                self.descubrimiento_red_nmap()
                
                if self.resultados['descubrimiento']:
                    # Escanear puertos en el gateway
                    ip = "192.168.1.254"  # Tu gateway
                    self.escaneo_puertos_nmap(ip)
                
                self.test_velocidad()
                self.generar_reporte_profesional()
                print("[+] Auditoría completa finalizada.")
                
            elif opcion == "7":
                info = self.obtener_info_sistema()
                print("\n=== INFORMACIÓN DEL SISTEMA ===")
                print(f"Hostname: {info['hostname']}")
                print(f"Sistema Operativo: {info['sistema_operativo']}")
                print(f"Gateway: {info['gateway']}")
                
            elif opcion == "8":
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
