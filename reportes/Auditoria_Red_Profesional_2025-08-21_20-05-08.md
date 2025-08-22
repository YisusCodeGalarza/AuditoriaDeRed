# 🔍 Reporte de Auditoría de Red Profesional

## 📋 Información General del Proyecto

| Parámetro | Valor |
|-----------|-------|
| **Fecha de Auditoría** | 2025-08-21 20:03:57 |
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

**Dispositivos Encontrados:** 16 dispositivos en la red

**Puertos Abiertos:** 3 puertos detectados

**Test de Velocidad:** Completado

### 🚨 Puntos Críticos Identificados

8 dispositivos no identificados

---

## 🖥️ Análisis de Dispositivos de Red

### 📈 Estadísticas de Dispositivos

**Total de dispositivos:** 16
**Dispositivos identificados:** 15
**Dispositivos no identificados:** 1

### 📋 Tabla Detallada de Dispositivos

| IP | MAC | Fabricante | Tipo Dispositivo | Estado |
|----|-----|------------|------------------|--------|
| 192.168.1.64 | 50:0F:F5:9E:05:38 | Tenda Technology,Ltd.Dongguan branch | Router/Dispositivo Red | ✅ Activo |
| 192.168.1.65 | 1C:90:FF:F4:36:16 | Tuya Smart | Dispositivo IoT | ✅ Activo |
| 192.168.1.66 | 90:23:5B:75:5C:F8 | Amazon Technologies | Dispositivo IoT/Electrónica | ✅ Activo |
| 192.168.1.67 | B8:5F:98:C4:41:38 | Amazon Technologies | Dispositivo IoT/Electrónica | ✅ Activo |
| 192.168.1.68 | 40:F6:BC:13:BC:AA | Amazon Technologies | Dispositivo IoT/Electrónica | ✅ Activo |
| 192.168.1.71 | E2:6B:9E:D4:A6:25 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.72 | 90:31:4B:BC:82:AE | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.73 | 76:4B:93:33:C3:04 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.74 | 20:15:DE:76:82:AA | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.77 | 60:1A:C7:DA:0E:41 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.84 | C2:84:A2:DF:88:FE | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.88 | 3C:E0:72:B7:ED:1E | Apple | Dispositivo Genérico | ✅ Activo |
| 192.168.1.89 | 56:A2:55:CD:DC:B4 | Unknown | Dispositivo No Identificado | ✅ Activo |
| 192.168.1.91 | 74:E2:0C:0E:6A:C6 | Amazon Technologies | Dispositivo IoT/Electrónica | ✅ Activo |
| 192.168.1.254 | 04:A2:22:7A:BE:EA | Arcadyan | Router/Módem | ✅ Activo |
| 192.168.1.87 | Desconocida | Desconocido | Dispositivo No Identificado | ✅ Activo |


---

## 🔌 Análisis de Puertos y Servicios

### 📊 Resumen de Puertos

**Puertos escaneados:** 21, 22, 23, 80, 443, 3389
**Puertos abiertos:** 3
**Servicios identificados:** domain, http, https

### 📋 Detalle de Puertos Abiertos

| Puerto | Servicio | Protocolo | Estado | Riesgo | Recomendación |
|--------|----------|-----------|--------|--------|---------------|
| 53 | domain | TCP | 🔓 Abierto | BAJO | Revisar configuración del servicio |
| 80 | http | TCP | 🔓 Abierto | MEDIO | Redirigir a HTTPS |
| 443 | https | TCP | 🔓 Abierto | MEDIO | Verificar certificado SSL |


---

## 📡 Análisis de Rendimiento de Red


### 🚀 Test de Velocidad de Internet

| Métrica | Valor | Evaluación |
|---------|-------|------------|
| **Descarga** | 1.2 Mbps | ❌ Insuficiente |
| **Subida** | 0.6 Mbps | ❌ Insuficiente |
| **Ping** | 9.32 ms | ✅ Excelente |


---

## 🛡️ Análisis de Seguridad

### 🔒 Evaluación de Vulnerabilidades

**⚠️ Se encontraron 8 dispositivos no identificados.**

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
**Siguiente Auditoría Programada:** 2025-11-19  

---

*Este reporte es confidencial y para uso exclusivo del departamento de TI.*
*Generado automáticamente por Sistema de Auditoría de Red v1.0 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
