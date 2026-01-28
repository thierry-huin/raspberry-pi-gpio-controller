# Instalación del GPIO Controller en Raspberry Pi

## Requisitos Previos

- Raspberry Pi con Raspbian/Raspberry Pi OS
- Python 3.7 o superior (ya incluido en Raspbian)
- Acceso a terminal

## Opción 1: Instalación desde ejecutable precompilado

### Paso 1: Construir el ejecutable (en cualquier sistema)

```bash
# Instalar PyInstaller si no lo tienes
pip3 install pyinstaller

# Construir el ejecutable
./build.sh
```

Esto creará el ejecutable en `dist/gpio-controller`

### Paso 2: Transferir a Raspberry Pi

Copia todo el proyecto a tu Raspberry Pi usando USB, SCP, o cualquier método:

```bash
# Ejemplo usando SCP desde tu Mac
scp -r /Users/thierry/Projects/raspberry-pi-gpio-controller pi@raspberrypi.local:~/
```

### Paso 3: Instalar en Raspberry Pi

Conéctate a tu Raspberry Pi por SSH o abre una terminal local:

```bash
cd ~/raspberry-pi-gpio-controller
chmod +x install.sh
./install.sh
```

Esto instalará el programa y creará un icono en el escritorio.

## Opción 2: Ejecutar desde código fuente

Si prefieres ejecutar directamente desde Python sin compilar:

```bash
cd ~/raspberry-pi-gpio-controller
sudo python3 src/gpio_controller.py
```

## Uso

### Desde el escritorio
- Busca el icono "GPIO Controller" en el escritorio o en el menú de aplicaciones
- Haz doble clic para ejecutar

### Desde terminal
```bash
sudo ~/gpio-controller/gpio-controller
```

⚠️ **IMPORTANTE**: Se requiere `sudo` para acceso a los pines GPIO.

## Verificación

Al ejecutar, deberías ver:
- **En Raspberry Pi real**: "GPIO disponible" en verde
- **En modo demo**: "Modo DEMO" en naranja

## Desinstalación

```bash
rm -rf ~/gpio-controller
rm ~/.local/share/applications/gpio-controller.desktop
rm ~/Desktop/GPIO\ Controller.desktop
```

## Troubleshooting

### Error: "Permission denied" al acceder GPIO
- Solución: Ejecuta con `sudo`

### La aplicación no inicia
- Verifica que tienes instalado `python3-tk`:
  ```bash
  sudo apt-get install python3-tk
  ```

### No se ve el icono en el escritorio
- Reinicia la sesión gráfica
- O ejecuta desde terminal: `sudo ~/gpio-controller/gpio-controller`
