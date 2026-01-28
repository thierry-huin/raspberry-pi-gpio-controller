#!/bin/bash
# Script para compilar opto_i2c.py a ejecutable en Raspberry Pi

echo "======================================"
echo "Compilación de GPIO Controller"
echo "======================================"
echo ""

# Verificar si PyInstaller está instalado
if ! python3 -c "import PyInstaller" 2>/dev/null; then
    echo "PyInstaller no está instalado. Instalando..."
    
    # Intentar instalar con apt primero
    sudo apt-get update -qq
    sudo apt-get install -y python3-pyinstaller 2>/dev/null
    
    # Si apt falla, intentar con pip
    if ! python3 -c "import PyInstaller" 2>/dev/null; then
        echo "Instalando PyInstaller con pip..."
        pip3 install --break-system-packages pyinstaller
    fi
    
    if ! python3 -c "import PyInstaller" 2>/dev/null; then
        echo "❌ Error al instalar PyInstaller"
        echo ""
        echo "Intenta manualmente:"
        echo "  sudo apt-get install python3-pyinstaller"
        echo "O:"
        echo "  pip3 install --break-system-packages pyinstaller"
        exit 1
    fi
fi

echo "✅ PyInstaller disponible"

# Limpiar builds anteriores
echo "Limpiando builds anteriores..."
rm -rf build/ dist/ *.spec

# Compilar con PyInstaller
echo "Compilando programa..."
python3 -m PyInstaller --onefile \
    --name="gpio_controller" \
    --hidden-import=adafruit_blinka \
    --hidden-import=adafruit_mcp230xx \
    --hidden-import=adafruit_circuitpython_mcp230xx \
    --windowed \
    opto_i2c.py

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Compilación exitosa"
    echo ""
    echo "======================================"
    echo "Ejecutable creado en:"
    echo "======================================"
    echo "  dist/gpio_controller"
    echo ""
    echo "Para ejecutar:"
    echo "  sudo ./dist/gpio_controller"
    echo ""
else
    echo "❌ Error en la compilación"
    exit 1
fi
