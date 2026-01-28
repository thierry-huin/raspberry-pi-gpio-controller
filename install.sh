#!/bin/bash
# Script de instalación para GPIO Controller
# Crea un ejecutable accesible desde el menú de aplicaciones

# Colores
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}GPIO Controller - Instalación${NC}"
echo -e "${BLUE}========================================${NC}\n"

# Directorio del script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 1. Hacer ejecutable el script launcher
echo -e "${YELLOW}[1/4] Configurando permisos del launcher...${NC}"
chmod +x "$SCRIPT_DIR/gpio_controller.sh"
echo -e "${GREEN}✓ Permisos configurados${NC}\n"

# 2. Instalar dependencias si es necesario
echo -e "${YELLOW}[2/4] Verificando dependencias...${NC}"
if ! python3 -c "import tkinter" 2>/dev/null; then
    echo -e "${YELLOW}Instalando python3-tk...${NC}"
    sudo apt-get update
    sudo apt-get install -y python3-tk
fi

if [ -f "$SCRIPT_DIR/requirements.txt" ]; then
    echo -e "${YELLOW}Instalando dependencias de Python...${NC}"
    pip3 install -r "$SCRIPT_DIR/requirements.txt"
fi
echo -e "${GREEN}✓ Dependencias verificadas${NC}\n"

# 3. Crear enlace simbólico en /usr/local/bin (opcional)
echo -e "${YELLOW}[3/4] ¿Desea crear un comando 'gpio-controller' en el sistema? (s/n)${NC}"
read -r response
if [[ "$response" =~ ^([sS][iI]?|[yY])$ ]]; then
    sudo ln -sf "$SCRIPT_DIR/gpio_controller.sh" /usr/local/bin/gpio-controller
    echo -e "${GREEN}✓ Comando 'gpio-controller' creado. Puede ejecutarlo desde cualquier terminal.${NC}\n"
else
    echo -e "${YELLOW}Omitido${NC}\n"
fi

# 4. Instalar lanzador de escritorio
echo -e "${YELLOW}[4/4] ¿Desea crear un lanzador en el menú de aplicaciones? (s/n)${NC}"
read -r response
if [[ "$response" =~ ^([sS][iI]?|[yY])$ ]]; then
    # Actualizar rutas en el archivo .desktop con la ruta actual
    sed -i "s|Exec=.*|Exec=$SCRIPT_DIR/gpio_controller.sh|g" "$SCRIPT_DIR/gpio-controller.desktop"
    sed -i "s|Path=.*|Path=$SCRIPT_DIR|g" "$SCRIPT_DIR/gpio-controller.desktop"
    
    # Copiar a la ubicación de aplicaciones del usuario
    mkdir -p ~/.local/share/applications
    cp "$SCRIPT_DIR/gpio-controller.desktop" ~/.local/share/applications/
    chmod +x ~/.local/share/applications/gpio-controller.desktop
    
    # Actualizar base de datos de aplicaciones
    if command -v update-desktop-database &> /dev/null; then
        update-desktop-database ~/.local/share/applications
    fi
    
    echo -e "${GREEN}✓ Lanzador creado. Busque 'GPIO Controller' en el menú de aplicaciones.${NC}\n"
else
    echo -e "${YELLOW}Omitido${NC}\n"
fi

echo -e "${BLUE}========================================${NC}"
echo -e "${GREEN}Instalación completada${NC}"
echo -e "${BLUE}========================================${NC}\n"

echo -e "Formas de ejecutar el programa:\n"
echo -e "  1. Desde terminal: ${YELLOW}$SCRIPT_DIR/gpio_controller.sh${NC}"

if [ -L /usr/local/bin/gpio-controller ]; then
    echo -e "  2. Comando global: ${YELLOW}gpio-controller${NC}"
fi

if [ -f ~/.local/share/applications/gpio-controller.desktop ]; then
    echo -e "  3. Desde el menú: Busque ${YELLOW}'GPIO Controller'${NC}"
fi

echo ""
