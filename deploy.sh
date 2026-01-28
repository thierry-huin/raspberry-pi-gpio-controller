#!/bin/bash
# Script de deployment para Raspberry Pi GPIO Controller

# Configuración
RPI_USER="thierry"
RPI_IP="192.168.0.35"
RPI_DIR="~/"
LOCAL_DIR="/Users/thierry/Projects/raspberry-pi-gpio-controller"

echo "======================================"
echo "Deployment a Raspberry Pi"
echo "======================================"
echo ""

# Verificar conexión
echo "Verificando conexión con Raspberry Pi..."
if ! ssh -o ConnectTimeout=5 ${RPI_USER}@${RPI_IP} "echo 'Conexión OK'" > /dev/null 2>&1; then
    echo "❌ Error: No se puede conectar a ${RPI_USER}@${RPI_IP}"
    echo "Verifica que:"
    echo "  - La Raspberry Pi esté encendida"
    echo "  - La IP sea correcta (${RPI_IP})"
    echo "  - Tengas acceso SSH configurado"
    exit 1
fi
echo "✅ Conexión exitosa"
echo ""

# Copiar archivos
echo "Copiando archivos..."
scp "${LOCAL_DIR}/src/opto_i2c.py" ${RPI_USER}@${RPI_IP}:${RPI_DIR}
scp "${LOCAL_DIR}/run_gpio_controller.sh" ${RPI_USER}@${RPI_IP}:${RPI_DIR}
scp "${LOCAL_DIR}/install_nopasswd.sh" ${RPI_USER}@${RPI_IP}:${RPI_DIR}

if [ $? -eq 0 ]; then
    echo "✅ Archivos copiados exitosamente"
    
    # Hacer scripts ejecutables
    ssh ${RPI_USER}@${RPI_IP} "chmod +x ~/run_gpio_controller.sh ~/install_nopasswd.sh"
    
    if [ $? -eq 0 ]; then
        echo "✅ Scripts configurados correctamente"
    fi
    
    # Instalar configuración sudo sin contraseña
    echo ""
    echo "Configurando sudo sin contraseña..."
    ssh -t ${RPI_USER}@${RPI_IP} "./install_nopasswd.sh"
    
    if [ $? -eq 0 ]; then
        echo "✅ Sudo configurado sin contraseña"
    fi
else
    echo "❌ Error al copiar los archivos"
    exit 1
fi

# Copiar icono del escritorio
echo "Copiando icono del escritorio..."
scp "${LOCAL_DIR}/GPIO_Controller.desktop" ${RPI_USER}@${RPI_IP}:~/Desktop/

if [ $? -eq 0 ]; then
    echo "✅ Icono del escritorio copiado"
    
    # Hacer el archivo ejecutable y marcarlo como confiable
    ssh ${RPI_USER}@${RPI_IP} "chmod +x ~/Desktop/GPIO_Controller.desktop && gio set ~/Desktop/GPIO_Controller.desktop metadata::trusted true"
    
    if [ $? -eq 0 ]; then
        echo "✅ Icono configurado como confiable"
    fi
else
    echo "⚠️  Advertencia: No se pudo copiar el icono del escritorio"
fi

echo ""
echo "======================================"
echo "Deployment completado"
echo "======================================"
echo "El icono 'Control de Cámaras' debería aparecer en el escritorio"
echo "Haz doble clic en el icono para ejecutar el programa"
echo ""
echo "Alternativamente, puedes ejecutar manualmente:"
echo "  ssh ${RPI_USER}@${RPI_IP}"
echo "  sudo python3 opto_i2c.py"
echo ""
