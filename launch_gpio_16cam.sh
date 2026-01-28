#!/bin/bash
# Script de lanzamiento para GPIO Controller con 16 cámaras
# Activa automáticamente el entorno virtual y ejecuta el programa

# Colores para mensajes
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}Iniciando GPIO Controller (16 cámaras)...${NC}"

# Verificar que existe el entorno virtual
if [ ! -d "$HOME/gpio-camera-controller/gpio_env" ]; then
    echo -e "${RED}Error: Entorno virtual no encontrado en ~/gpio-camera-controller/gpio_env${NC}"
    echo "Por favor ejecute primero:"
    echo "  python3 -m venv ~/gpio-camera-controller/gpio_env"
    echo "  source ~/gpio-camera-controller/gpio_env/bin/activate"
    echo "  pip install adafruit-circuitpython-mcp230xx adafruit-blinka"
    exit 1
fi

# Verificar que existe el programa
if [ ! -f "$HOME/gpio-camera-controller/gpio_controller_16cam.py" ]; then
    echo -e "${RED}Error: No se encuentra ~/gpio-camera-controller/gpio_controller_16cam.py${NC}"
    exit 1
fi

# Activar entorno virtual y ejecutar
source "$HOME/gpio-camera-controller/gpio_env/bin/activate"
python "$HOME/gpio-camera-controller/gpio_controller_16cam.py"

# Desactivar entorno virtual al salir
deactivate
