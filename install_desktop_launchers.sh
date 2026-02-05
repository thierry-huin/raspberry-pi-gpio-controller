#!/bin/bash
# Script para instalar los accesos directos en el menú de aplicaciones de Raspberry Pi

echo "==================================="
echo "Instalando accesos directos GPIO Controller"
echo "==================================="

# Copiar archivos .desktop al directorio de aplicaciones del usuario
mkdir -p ~/.local/share/applications

echo "Copiando archivos .desktop..."
cp GPIO_Controller_Navigation.desktop ~/.local/share/applications/
cp GPIO_Controller_SinglePage.desktop ~/.local/share/applications/

# Hacer ejecutables los archivos .desktop
chmod +x ~/.local/share/applications/GPIO_Controller_Navigation.desktop
chmod +x ~/.local/share/applications/GPIO_Controller_SinglePage.desktop

echo "✓ Accesos directos instalados en el menú de aplicaciones"
echo ""
echo "Puedes encontrar las aplicaciones en:"
echo "  Menú → Accesorios → GPIO Controller"
echo ""
echo "Aplicaciones instaladas:"
echo "  1. GPIO Controller (Navegación) - Navega entre cámaras"
echo "  2. GPIO Controller (Página Única) - Ve todas las cámaras a la vez"
echo ""
echo "==================================="
echo "Instalación completada"
echo "==================================="
