# 🔍 Reporte de Auditoría de Red Profesional

## 📋 Información General del Proyecto

| Parámetro | Valor |
|-----------|-------|
| **Fecha de Auditoría** | 2025-08-21 18:14:03 |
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

**Dispositivos Encontrados:** 3 dispositivos en la red

**Puertos Abiertos:** 3 puertos detectados

**Test de Velocidad:** Completado

### 🚨 Puntos Críticos Identificados

1 dispositivos no identificados

---

## 🖥️ Análisis de Dispositivos de Red

### 📈 Estadísticas de Dispositivos

**Total de dispositivos:** 3
**Dispositivos identificados:** 2
**Dispositivos no identificados:** 1

### 📋 Tabla Detallada de Dispositivos

| IP | MAC | Fabricante | Tipo Dispositivo | Estado |
|----|-----|------------|------------------|--------|
| 192.168.1.64 | 50:0F:F5:9E:05:38 | Tenda Technology,Ltd.Dongguan branch | Router/Dispositivo Red | ✅ Activo |
| 192.168.1.254 | 04:A2:22:7A:BE:EA | Arcadyan | Router/Módem | ✅ Activo |
| 192.168.1.87 | Desconocida | Desconocido | Dispositivo No Identificado | ✅ Activo |


---

## 🔌 Análisis de Puertos y Servicios

### 📊 Resumen de Puertos

**Puertos escaneados:** 21, 22, 23, 80, 443, 3389
**Puertos abiertos:** 3
**Servicios identificados:** http, https, domain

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
| **Descarga** | 1.21 Mbps | ❌ Insuficiente |
| **Subida** | 0.61 Mbps | ❌ Insuficiente |
| **Ping** | 10.66 ms | ✅ Excelente |


---

## 🛡️ Análisis de Seguridad

### 🔒 Evaluación de Vulnerabilidades

**⚠️ Se encontraron 1 dispositivos no identificados.**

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

**Responsable de Seguridad:** seguridad@empresa.com  
**Urgencias:** +1-234-567-8900  
**Siguiente Auditoría Programada:** 2025-11-19  

---

*Este reporte es confidencial y para uso exclusivo del departamento de TI.*
*Generado automáticamente por Sistema de Auditoría de Red v2.2 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
