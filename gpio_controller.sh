#!/bin/bash
# Raspberry Pi GPIO Controller Launcher
# Este script lanza la aplicación con los permisos necesarios

# Colores para mensajes
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Directorio del script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Verificar que Python 3 esté instalado
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 no está instalado${NC}"
    exit 1
fi

# Verificar que tkinter esté disponible
if ! python3 -c "import tkinter" 2>/dev/null; then
    echo -e "${RED}Error: tkinter no está instalado${NC}"
    echo "Instale con: sudo apt-get install python3-tk"
    exit 1
fi

# Verificar que el archivo principal exista
if [ ! -f "$SCRIPT_DIR/src/gpio_controller.py" ]; then
    echo -e "${RED}Error: No se encuentra gpio_controller.py${NC}"
    exit 1
fi

# Si estamos en Raspberry Pi, solicitar permisos sudo
if [ -f /proc/device-tree/model ] && grep -q "Raspberry Pi" /proc/device-tree/model 2>/dev/null; then
    echo -e "${YELLOW}Ejecutando en Raspberry Pi - se requieren permisos sudo${NC}"
    sudo python3 "$SCRIPT_DIR/src/gpio_controller.py"
else
    echo -e "${YELLOW}No se detectó Raspberry Pi - ejecutando en modo demo${NC}"
    python3 "$SCRIPT_DIR/src/gpio_controller.py"
fi
