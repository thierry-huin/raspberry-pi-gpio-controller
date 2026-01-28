#!/bin/bash
# Build script for GPIO Controller executable

set -e

echo "====================================="
echo "GPIO Controller - Build Script"
echo "====================================="
echo ""

# Check if PyInstaller is installed
if ! python3 -m PyInstaller --version &> /dev/null; then
    echo "❌ PyInstaller no está instalado"
    echo "   Instalando PyInstaller..."
    pip3 install pyinstaller
fi

# Clean previous builds
echo "🧹 Limpiando builds anteriores..."
rm -rf build dist

# Build executable
echo "🔨 Construyendo ejecutable..."
python3 -m PyInstaller gpio_controller.spec

# Check if build was successful
if [ -f "dist/gpio-controller" ]; then
    echo ""
    echo "====================================="
    echo "✅ Build completado exitosamente"
    echo "====================================="
    echo ""
    echo "Ejecutable creado en: dist/gpio-controller"
    echo ""
    echo "Siguiente paso:"
    echo "  - En Raspberry Pi: ./install.sh"
    echo "  - Para probar: ./dist/gpio-controller"
    echo ""
else
    echo ""
    echo "❌ Error: El build falló"
    exit 1
fi
