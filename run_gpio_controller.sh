#!/bin/bash
# Wrapper script para ejecutar el controlador GPIO con privilegios

cd /home/thierry

# Verificar si existe el ejecutable compilado
if [ -f "/home/thierry/dist/gpio_controller" ]; then
    echo "Ejecutando versión compilada..."
    sudo /home/thierry/dist/gpio_controller
else
    echo "Ejecutable no encontrado. Ejecutando versión Python..."
    sudo python3 opto_i2c.py
fi

# Mantener la ventana abierta si hay error
if [ $? -ne 0 ]; then
    echo ""
    echo "Error al ejecutar el programa."
    echo "Presiona Enter para cerrar..."
    read
fi
