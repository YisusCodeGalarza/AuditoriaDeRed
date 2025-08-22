# 🔍 Reporte de Auditoría de Red Profesional

## 📋 Información General del Proyecto

| Parámetro | Valor |
|-----------|-------|
| **Fecha de Auditoría** | 2025-08-22 10:35:59 |
| **Hostname** | YisusCode-Nitro-AN515-55 |
| **Sistema Operativo** | Ubuntu 24.04.3 LTS |
| **Usuario** | yisuscode |
| **Interfaz de Red** | wlp0s20f3 |
| **Gateway** | default via 192.168.1.254 dev wlp0s20f3 proto dhcp src 192.168.1.87 metric 600 |
| **Herramientas Utilizadas** | Nmap, Comandos de sistema |
| **Confidencialidad** | Alto - Uso Interno |

---

## 🌐 Resumen Ejecutivo

### 📊 Resumen de Hallazgos

**Dispositivos Encontrados:** 18 dispositivos en la red

**Puertos Abiertos:** 3 puertos detectados

**Test de Velocidad:** No realizado

### 🚨 Puntos Críticos Identificados

10 dispositivos no identificados

---

## 🖥️ Análisis de Dispositivos de Red

### 📈 Estadísticas de Dispositivos

**Total de dispositivos:** 18
**Dispositivos identificados:** 17
**Dispositivos no identificados:** 1

### 📋 Tabla Detallada de Dispositivos

| IP | MAC | Fabricante | Tipo Dispositivo | Estado |
|----|-----|------------|------------------|--------|
| 192.168.1.64 | 60:1A:C7:DA:0E:41 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.65 | 50:0F:F5:9E:05:38 | Tenda Technology,Ltd.Dongguan branch | Router/Dispositivo Red | ✅ Activo |
| 192.168.1.67 | 90:23:5B:75:5C:F8 | Amazon Technologies | Dispositivo IoT/Electrónica | ✅ Activo |
| 192.168.1.68 | B8:5F:98:C4:41:38 | Amazon Technologies | Dispositivo IoT/Electrónica | ✅ Activo |
| 192.168.1.69 | 40:F6:BC:13:BC:AA | Amazon Technologies | Dispositivo IoT/Electrónica | ✅ Activo |
| 192.168.1.71 | 90:31:4B:BC:82:AE | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.72 | 0A:D9:2E:82:23:1E | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.75 | 20:15:DE:76:82:AA | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.78 | 92:AD:92:A4:38:E6 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.79 | F6:25:52:3F:42:32 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.80 | 76:4B:93:33:C3:04 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.88 | 3C:E0:72:B7:ED:1E | Apple | Dispositivo Genérico | ✅ Activo |
| 192.168.1.91 | 74:E2:0C:0E:6A:C6 | Amazon Technologies | Dispositivo IoT/Electrónica | ✅ Activo |
| 192.168.1.92 | 60:D0:39:8A:12:64 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.93 | CC:4B:04:BC:86:19 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.104 | 9C:5C:8E:D3:D8:67 | ASUSTek Computer | Computadora/Server | ✅ Activo |
| 192.168.1.254 | 04:A2:22:7A:BE:EA | Arcadyan | Router/Módem | ✅ Activo |
| 192.168.1.87 | Desconocida | Desconocido | Dispositivo No Identificado | ✅ Activo |


---

## 🔌 Análisis de Puertos y Servicios

### 📊 Resumen de Puertos

**Puertos escaneados:** 21, 22, 23, 80, 443, 3389
**Puertos abiertos:** 3
**Servicios identificados:** http, domain, https

### 📋 Detalle de Puertos Abiertos

| Puerto | Servicio | Protocolo | Estado | Riesgo | Recomendación |
|--------|----------|-----------|--------|--------|---------------|
| 53 | domain | TCP | 🔓 Abierto | BAJO | Revisar configuración del servicio |
| 80 | http | TCP | 🔓 Abierto | MEDIO | Redirigir a HTTPS |
| 443 | https | TCP | 🔓 Abierto | MEDIO | Verificar certificado SSL |


---

## 📡 Análisis de Rendimiento de Red

**Test de Velocidad:** No realizado (problemas de conectividad)

---

## 🛡️ Análisis de Seguridad

### 🔒 Evaluación de Vulnerabilidades

**⚠️ Se encontraron 10 dispositivos no identificados.**

Estos dispositivos podrían representar riesgos de seguridad. Se recomienda:
- Investigar la procedencia de cada dispositivo
- Verificar si son dispositivos autorizados
- Aislar en red VLAN hasta su identificación



---

## ⚠️ Incidencias y Errores

### 🔴 Errores Críticos

- ✅ No se registraron errores críticos

### 🟡 Advertencias

- ✅ No se registraron advertencias

---

## 📝 Recomendaciones y Plan de Acción

### 🎯 Prioridad Alta

- Investigar y identificar dispositivos desconocidos

### 📋 Prioridad Media

- Realizar escaneo de vulnerabilidades más profundo
- Revisar políticas de firewall

### 💡 Mejoras Continuas

- Implementar monitoreo continuo de red
- Realizar auditorías periódicas cada 3 meses

---

## 👥 Información de Contacto

**Responsable de Seguridad:** Jesus Eduardo Galarza Unidepseguridad@Unidep.edu.mx  
**Urgencias:** +52 
**Siguiente Auditoría Programada:** 2025-11-20  

---

*Este reporte es confidencial y para uso exclusivo del departamento de TI.*
*Generado automáticamente por Sistema de Auditoría de Red v1.0 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
