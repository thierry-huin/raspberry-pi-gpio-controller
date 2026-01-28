# Instalación de GPIO Controller

Este documento explica cómo crear un ejecutable del programa GPIO Controller en tu Raspberry Pi.

## Instalación Rápida

Desde el directorio del proyecto, ejecuta:

```bash
chmod +x install.sh
./install.sh
```

El script de instalación te preguntará:
1. Si deseas crear un comando global `gpio-controller`
2. Si deseas crear un lanzador en el menú de aplicaciones

## ¿Qué hace la instalación?

### 1. Script Launcher (`gpio_controller.sh`)
- Detecta automáticamente si estás en una Raspberry Pi
- Solicita permisos sudo cuando es necesario
- Verifica que todas las dependencias estén instaladas
- Lanza el programa Python

### 2. Comando Global (opcional)
Si eliges esta opción, podrás ejecutar el programa desde cualquier terminal con:
```bash
gpio-controller
```

### 3. Lanzador de Escritorio (opcional)
Si eliges esta opción, aparecerá "GPIO Controller" en el menú de aplicaciones de tu Raspberry Pi, permitiéndote ejecutarlo con un solo clic.

## Formas de Ejecutar el Programa

Después de la instalación, puedes ejecutar el programa de varias formas:

### Opción 1: Script Directo
```bash
./gpio_controller.sh
```

### Opción 2: Comando Global (si lo instalaste)
```bash
gpio-controller
```

### Opción 3: Menú de Aplicaciones (si lo instalaste)
Busca "GPIO Controller" en el menú de aplicaciones de tu Raspberry Pi.

### Opción 4: Ejecución Manual
```bash
sudo python3 src/gpio_controller.py
```

## Requisitos

- Python 3.x
- tkinter (python3-tk)
- RPi.GPIO (en Raspberry Pi)

El script de instalación instalará automáticamente las dependencias faltantes.

## Desinstalación

Para eliminar los componentes instalados:

```bash
# Eliminar comando global
sudo rm /usr/local/bin/gpio-controller

# Eliminar lanzador de escritorio
rm ~/.local/share/applications/gpio-controller.desktop

# Actualizar base de datos de aplicaciones
update-desktop-database ~/.local/share/applications
```

## Notas Importantes

- El programa requiere permisos sudo para acceder a los pines GPIO
- Si te conectas por SSH, asegúrate de usar `ssh -X` para X11 forwarding
- En modo demo (sin Raspberry Pi), el programa funciona pero no controla GPIO real
