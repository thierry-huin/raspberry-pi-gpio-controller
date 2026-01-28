#!/bin/bash
# Script para configurar sudo sin contraseña para el programa GPIO

echo "======================================"
echo "Configuración de sudo sin contraseña"
echo "======================================"
echo ""

# Crear archivo sudoers para el programa
SUDOERS_FILE="/etc/sudoers.d/gpio_controller"

echo "Creando regla de sudoers..."

# Crear el contenido del archivo
cat << EOF | sudo tee $SUDOERS_FILE > /dev/null
# Permitir ejecutar el controlador GPIO sin contraseña
thierry ALL=(ALL) NOPASSWD: /usr/bin/python3 /home/thierry/opto_i2c.py
thierry ALL=(ALL) NOPASSWD: /home/thierry/dist/gpio_controller
EOF

# Establecer permisos correctos
sudo chmod 0440 $SUDOERS_FILE

# Verificar la configuración
if sudo visudo -c -f $SUDOERS_FILE; then
    echo "✅ Configuración completada exitosamente"
    echo ""
    echo "Ahora puedes ejecutar el programa sin contraseña:"
    echo "  sudo python3 /home/thierry/opto_i2c.py"
    echo ""
else
    echo "❌ Error en la configuración de sudoers"
    sudo rm -f $SUDOERS_FILE
    exit 1
fi
