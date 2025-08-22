#!/bin/bash
# install_auditoria_red.sh
# Instalador automático completo para Auditoría de Red

set -e  # Detener ejecución en caso de error

echo "=================================================="
echo "    INSTALADOR AUTOMÁTICO - AUDITORÍA DE RED"
echo "=================================================="
echo ""

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Función para imprimir con color
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Verificar si se ejecuta como root
check_root() {
    if [ "$EUID" -eq 0 ]; then
        print_error "No ejecutes este script como root. Se te pedirá sudo cuando sea necesario."
        exit 1
    fi
}

# Verificar sistema operativo
check_os() {
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        OS=$NAME
        VER=$VERSION_ID
    else
        print_error "No se pudo detectar el sistema operativo"
        exit 1
    fi

    case $ID in
        ubuntu|debian)
            print_status "Sistema operativo detectado: $OS $VER"
            ;;
        *)
            print_error "Sistema operativo no compatible: $OS"
            print_error "Este script solo es compatible con Ubuntu/Debian"
            exit 1
            ;;
    esac
}

# Instalar dependencias del sistema
install_system_dependencies() {
    print_status "Instalando dependencias del sistema..."

    # Actualizar lista de paquetes
    sudo apt update

    # Instalar paquetes esenciales
    sudo apt install -y \
        nmap \
        arp-scan \
        iproute2 \
        net-tools \
        curl \
        wget \
        python3 \
        python3-pip \
        python3-venv \
        git

    print_success "Dependencias del sistema instaladas"
}

# Crear y configurar entorno virtual
setup_virtualenv() {
    print_status "Configurando entorno virtual Python..."

    # Crear directorio del proyecto si no existe
    if [ ! -d "$HOME/AuditoriaRed" ]; then
        mkdir -p "$HOME/AuditoriaRed"
    fi

    cd "$HOME/AuditoriaRed"

    # Crear entorno virtual
    python3 -m venv auditoria_env

    # Activar entorno virtual
    source auditoria_env/bin/activate

    # Actualizar pip
    pip install --upgrade pip

    print_success "Entorno virtual configurado"
}

# Instalar dependencias de Python
install_python_dependencies() {
    print_status "Instalando dependencias de Python..."

    # Crear requirements.txt temporal
    cat > /tmp/requirements_auditoria.txt << 'EOF'
# Dependencias principales
scapy>=2.5.0
netifaces>=0.11.0
requests>=2.31.0

# Dependencias opcionales
speedtest-cli>=2.1.3
markdown2>=2.4.10
manuf>=1.1.4
matplotlib>=3.8.0
numpy>=1.26.0
psutil>=5.9.0
python-dateutil>=2.8.2
EOF

    # Instalar dependencias
    pip install -r /tmp/requirements_auditoria.txt

    # Limpiar archivo temporal
    rm /tmp/requirements_auditoria.txt

    print_success "Dependencias de Python instaladas"
}

# Descargar el script de auditoría
download_auditoria_script() {
    print_status "Descargando script de auditoría..."

    cd "$HOME/AuditoriaRed"

    # Crear el script principal si no existe
    if [ ! -f "auditoria_red.py" ]; then
        cat > auditoria_red.py << 'EOF'
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de Auditoría de Red Completa - Instalación Automática
"""

import os
import sys
import subprocess
from datetime import datetime

def check_dependencies():
    """Verificar dependencias instaladas"""
    dependencies = [
        'scapy',
        'netifaces', 
        'requests',
        'speedtest',
        'markdown2',
        'manuf'
    ]
    
    missing = []
    for dep in dependencies:
        try:
            __import__(dep)
        except ImportError:
            missing.append(dep)
    
    return missing

def main():
    print("🔧 Auditoría de Red - Verificando instalación...")
    
    missing = check_dependencies()
    if missing:
        print(f"❌ Faltan dependencias: {', '.join(missing)}")
        print("Ejecuta: pip install " + " ".join(missing))
        return 1
    
    print("✅ Todas las dependencias están instaladas")
    print("🚀 Ejecuta el script principal para comenzar la auditoría")
    return 0

if __name__ == "__main__":
    sys.exit(main())
EOF

        chmod +x auditoria_red.py
    fi

    print_success "Script de auditoría descargado"
}

# Crear script de activación
create_activation_script() {
    print_status "Creando script de activación..."

    cd "$HOME/AuditoriaRed"

    cat > activate_auditoria.sh << 'EOF'
#!/bin/bash
# Script para activar el entorno de auditoría

cd "$(dirname "$0")"
source auditoria_env/bin/activate
echo "Entorno de auditoría activado"
echo "Ejecuta: python auditoria_red.py"
EOF

    chmod +x activate_auditoria.sh

    print_success "Script de activación creado"
}

# Configurar alias en bashrc
setup_aliases() {
    print_status "Configurando alias..."

    # Agregar alias al bashrc
    if ! grep -q "alias auditoria=" ~/.bashrc; then
        echo "" >> ~/.bashrc
        echo "# Alias para Auditoría de Red" >> ~/.bashrc
        echo "alias auditoria='cd \$HOME/AuditoriaRed && source auditoria_env/bin/activate && python auditoria_red.py'" >> ~/.bashrc
    fi

    print_success "Alias configurado"
}

# Verificar instalación
verify_installation() {
    print_status "Verificando instalación..."

    cd "$HOME/AuditoriaRed"
    source auditoria_env/bin/activate

    # Verificar dependencias
    missing_deps=$(python -c "
import importlib
deps = ['scapy', 'netifaces', 'requests', 'speedtest', 'markdown2', 'manuf']
missing = []
for dep in deps:
    try:
        importlib.import_module(dep)
    except ImportError:
        missing.append(dep)
print(','.join(missing))
")

    if [ -n "$missing_deps" ]; then
        print_error "Dependencias faltantes: $missing_deps"
        return 1
    fi

    # Verificar comandos del sistema
    commands=("nmap" "arp-scan" "ip")
    for cmd in "${commands[@]}"; do
        if ! command -v $cmd &> /dev/null; then
            print_error "Comando no encontrado: $cmd"
            return 1
        fi
    done

    print_success "Instalación verificada correctamente"
    return 0
}

# Mostrar resumen de instalación
show_summary() {
    echo ""
    echo "=================================================="
    echo "         INSTALACIÓN COMPLETADA"
    echo "=================================================="
    echo ""
    echo "📦 Dependencias instaladas:"
    echo "   - nmap, arp-scan, iproute2"
    echo "   - Python 3, pip, virtualenv"
    echo "   - scapy, netifaces, requests, speedtest-cli"
    echo ""
    echo "🚀 Para usar la auditoría:"
    echo ""
    echo "   1. Activación manual:"
    echo "      cd ~/AuditoriaRed"
    echo "      source auditoria_env/bin/activate"
    echo "      python auditoria_red.py"
    echo ""
    echo "   2. Usar el script de activación:"
    echo "      ~/AuditoriaRed/activate_auditoria.sh"
    echo ""
    echo "   3. Usar el alias (después de reiniciar terminal):"
    echo "      auditoria"
    echo ""
    echo "📝 El código fuente está en: ~/AuditoriaRed/"
    echo ""
}

# Función principal
main() {
    print_status "Iniciando instalación automática..."
    
    check_root
    check_os
    install_system_dependencies
    setup_virtualenv
    install_python_dependencies
    download_auditoria_script
    create_activation_script
    setup_aliases
    
    if verify_installation; then
        show_summary
        print_success "¡Instalación completada exitosamente!"
    else
        print_error "La instalación tuvo problemas. Revisa los mensajes anteriores."
        exit 1
    fi
}

# Ejecutar función principal
main "$@"