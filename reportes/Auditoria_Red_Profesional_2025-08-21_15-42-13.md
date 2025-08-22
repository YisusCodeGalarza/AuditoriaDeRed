# 🔍 Reporte de Auditoría de Red Profesional

## 📋 Información General del Proyecto

| Parámetro | Valor |
|-----------|-------|
| **Fecha de Auditoría** | 2025-08-21 15:39:54 |
| **Equipo Auditor** | Departamento de Seguridad Informática |
| **Ámbito de Auditoría** | Red Local |
| **Herramientas Utilizadas** | Scapy, Python Custom Script |
| **Confidencialidad** | Alto - Uso Interno |

---

## 🌐 Resumen Ejecutivo

### 📊 Resumen de Hallazgos

**Dispositivos Encontrados:** 7 dispositivos en la red

**Puertos Abiertos:** 2 puertos detectados

**Estado General de Seguridad:** ✅ OPTIMO

### 🚨 Puntos Críticos Identificados

3 dispositivos no identificados

---

## 🖥️ Análisis de Dispositivos de Red

### 📈 Estadísticas de Dispositivos

**Total de dispositivos:** 7
**Dispositivos identificados:** 4
**Dispositivos no identificados:** 3

### 📋 Tabla Detallada de Dispositivos

| IP | MAC | Fabricante | Tipo Dispositivo | Estado | Vulnerabilidades |
|----|-----|------------|------------------|--------|------------------|
| 192.168.1.64 | 50:0f:f5:9e:05:38 | TendaTec | Router/Dispositivo Red | ✅ Activo | Por evaluar |
| 192.168.1.104 | 9c:5c:8e:d3:d8:67 | ASUSTekC | Computadora/Server | ✅ Activo | Por evaluar |
| 192.168.1.254 | 04:a2:22:7a:be:ea | Arcadyan | Router/Módem | ✅ Activo | Por evaluar |
| 192.168.1.86 | 92:ad:92:a4:38:e6 | Desconocido | Dispositivo Genérico | ✅ Activo | Dispositivo no identificado |
| 192.168.1.77 | 60:1a:c7:da:0e:41 | Desconocido | Dispositivo Genérico | ✅ Activo | Dispositivo no identificado |
| 192.168.1.91 | 74:e2:0c:0e:6a:c6 | AmazonTe | Dispositivo IoT | ✅ Activo | Por evaluar |
| 192.168.1.92 | 60:d0:39:8a:12:64 | Desconocido | Dispositivo Genérico | ✅ Activo | Dispositivo no identificado |


---

## 🔌 Análisis de Puertos y Servicios

### 📊 Resumen de Puertos

**Puertos escaneados:** 21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1723, 3306, 3389, 5900, 8080
**Puertos abiertos:** 2
**Servicios identificados:** https, http

### 📋 Detalle de Puertos Abiertos

| Puerto | Servicio | Protocolo | Estado | Riesgo | Recomendación |
|--------|----------|-----------|--------|--------|---------------|
| 80 | http | TCP | 🔓 Abierto | MEDIO | Redirigir a HTTPS |
| 443 | https | TCP | 🔓 Abierto | MEDIO | Verificar certificado SSL |


---

## 📡 Análisis de Rendimiento de Red


### 🚀 Test de Velocidad de Internet

| Métrica | Valor | Evaluación |
|---------|-------|------------|
| **Descarga** | 77.87 Mbps | ✅ Excelente |
| **Subida** | 89.48 Mbps | ✅ Excelente |
| **Ping** | 21.54 ms | ✅ Excelente |


---

## 🛡️ Análisis de Seguridad

### 🔒 Evaluación de Vulnerabilidades

**⚠️ Se encontraron 3 dispositivos no identificados.**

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

### 🎯 Prioridad Alta (Resolver en 24-48 horas)

- Investigar y identificar dispositivos desconocidos

### 📋 Prioridad Media (Resolver en 1 semana)

- Revisar configuración del puerto 80 (http)
- Revisar configuración del puerto 443 (https)

### 💡 Prioridad Baja (Mejoras continuas)

- Implementar monitoreo continuo de red
- Establecer políticas de seguridad perimetral
- Realizar auditorías periódicas cada 3 meses
- Capacitar al personal en conciencia de seguridad

---

## 👥 Información de Contacto

**Responsable de Seguridad:** seguridad@empresa.com  
**Urgencias:** +1-234-567-8900  
**Siguiente Auditoría Programada:** 2025-11-19  

---

*Este reporte es confidencial y para uso exclusivo del departamento de TI.*
*Generado automáticamente por Sistema de Auditoría de Red v2.0 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
