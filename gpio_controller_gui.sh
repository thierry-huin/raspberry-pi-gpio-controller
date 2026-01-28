#!/bin/bash
# Wrapper para lanzar GPIO Controller desde el menú de aplicaciones

# Directorio del script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Verificar si hay display
if [ -z "$DISPLAY" ]; then
    export DISPLAY=:0
fi

# Ejecutar con pkexec directamente
pkexec env DISPLAY=$DISPLAY XAUTHORITY=$XAUTHORITY python3 "$SCRIPT_DIR/src/gpio_controller.py"
