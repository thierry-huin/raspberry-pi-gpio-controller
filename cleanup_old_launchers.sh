#!/bin/bash
# Script para eliminar accesos directos antiguos de GPIO Controller

echo "==================================="
echo "Limpiando accesos directos antiguos"
echo "==================================="

# Directorios donde pueden estar los accesos directos
DIRS=(
    "$HOME/.local/share/applications"
    "/usr/share/applications"
)

# Patrones de archivos antiguos a eliminar
OLD_PATTERNS=(
    "GPIO_Controller_16cam.desktop"
    "GPIO_Controller.desktop"
    "gpio-controller.desktop"
    "gpio_controller.desktop"
)

removed_count=0

for dir in "${DIRS[@]}"; do
    if [ -d "$dir" ]; then
        echo ""
        echo "Buscando en: $dir"
        
        for pattern in "${OLD_PATTERNS[@]}"; do
            file="$dir/$pattern"
            if [ -f "$file" ]; then
                echo "  ✗ Eliminando: $pattern"
                if [ "$dir" = "/usr/share/applications" ]; then
                    sudo rm "$file"
                else
                    rm "$file"
                fi
                ((removed_count++))
            fi
        done
    fi
done

# Actualizar caché del menú
if [ $removed_count -gt 0 ]; then
    echo ""
    echo "Actualizando caché del menú..."
    update-desktop-database ~/.local/share/applications/ 2>/dev/null
    
    echo ""
    echo "✓ Se eliminaron $removed_count archivo(s) antiguo(s)"
else
    echo ""
    echo "✓ No se encontraron accesos directos antiguos"
fi

echo ""
echo "Accesos directos actuales:"
ls ~/.local/share/applications/ | grep -i gpio

echo ""
echo "==================================="
echo "Limpieza completada"
echo "==================================="
