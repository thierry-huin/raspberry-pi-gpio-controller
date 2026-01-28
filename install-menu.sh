#!/bin/bash
# Instalación rápida del lanzador en el menú de aplicaciones

# Colores
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Instalando GPIO Controller en el Menú${NC}"
echo -e "${BLUE}========================================${NC}\n"

# Directorio del script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Hacer ejecutables los launchers
chmod +x "$SCRIPT_DIR/gpio_controller.sh"
chmod +x "$SCRIPT_DIR/gpio_controller_gui.sh"

# Actualizar rutas en el archivo .desktop
sed -i "s|Exec=.*|Exec=$SCRIPT_DIR/gpio_controller.sh|g" "$SCRIPT_DIR/gpio-controller.desktop"
sed -i "s|Path=.*|Path=$SCRIPT_DIR|g" "$SCRIPT_DIR/gpio-controller.desktop"

# Crear directorio de aplicaciones si no existe
mkdir -p ~/.local/share/applications

# Copiar el lanzador
cp "$SCRIPT_DIR/gpio-controller.desktop" ~/.local/share/applications/
chmod +x ~/.local/share/applications/gpio-controller.desktop

# Actualizar base de datos de aplicaciones
if command -v update-desktop-database &> /dev/null; then
    update-desktop-database ~/.local/share/applications 2>/dev/null
fi

echo -e "${GREEN}✓ Lanzador instalado correctamente${NC}\n"
echo -e "Busca ${YELLOW}'GPIO Controller'${NC} en el menú de aplicaciones\n"
echo -e "${BLUE}========================================${NC}\n"
