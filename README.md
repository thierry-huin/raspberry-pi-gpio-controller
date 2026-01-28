# Raspberry Pi GPIO Controller

Una aplicación con interfaz gráfica (GUI) para controlar los pines GPIO de salida de una Raspberry Pi.

## Descripción

Este programa proporciona una interfaz gráfica intuitiva para controlar los pines GPIO de salida en una Raspberry Pi. Permite encender y apagar pines individuales, así como controlar todos los pines simultáneamente.

## Características

- ✅ Interfaz gráfica fácil de usar con Tkinter
- ✅ Control individual de 26 pines GPIO
- ✅ Indicadores visuales del estado de cada pin (ON/OFF)
- ✅ Controles para activar/desactivar todos los pines a la vez
- ✅ Modo demo para desarrollo en sistemas que no sean Raspberry Pi
- ✅ Gestión segura de recursos GPIO
- ✅ Interfaz en español

## Requisitos

### Hardware
- Raspberry Pi (cualquier modelo con GPIO)
- Opcional: LEDs y resistencias para probar las salidas

### Software
- Python 3.7 o superior
- Raspberry Pi OS (anteriormente Raspbian) o sistema operativo compatible
- Tkinter (generalmente viene incluido con Python)

## Instalación

1. **Clonar o descargar el proyecto:**
   ```bash
   git clone <repository-url>
   cd raspberry-pi-gpio-controller
   ```

2. **Instalar dependencias:**
   ```bash
   pip3 install -r requirements.txt
   ```

   O instalar manualmente:
   ```bash
   pip3 install RPi.GPIO
   ```

3. **Hacer el script ejecutable (opcional):**
   ```bash
   chmod +x src/gpio_controller.py
   ```

## Uso

### Ejecutar la aplicación

En la Raspberry Pi, ejecutar con permisos de superusuario (necesario para acceder a GPIO):

```bash
sudo python3 src/gpio_controller.py
```

O si lo hiciste ejecutable:

```bash
sudo ./src/gpio_controller.py
```

### Modo Demo

Si ejecutas la aplicación en un sistema que no sea Raspberry Pi (por ejemplo, durante el desarrollo), funcionará en modo demo sin acceso real al hardware GPIO:

```bash
python3 src/gpio_controller.py
```

### Controles de la Interfaz

- **GPIO X: ON/OFF** - Botón individual para cada pin
- **Todos ON** - Activa todos los pines GPIO
- **Todos OFF** - Desactiva todos los pines GPIO
- **Reset** - Desactiva todos los pines y muestra confirmación
- **Salir** - Cierra la aplicación de forma segura

### Pines GPIO Disponibles

El programa controla los siguientes pines GPIO (numeración BCM):
```
2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27
```

## Estructura del Proyecto

```
raspberry-pi-gpio-controller/
├── src/
│   └── gpio_controller.py    # Aplicación principal
├── tests/                     # Directorio para pruebas
├── docs/                      # Documentación adicional
├── requirements.txt           # Dependencias Python
├── .gitignore                # Archivos ignorados por Git
└── README.md                 # Este archivo
```

## Conexión de Hardware

Para probar la aplicación, puedes conectar LEDs a los pines GPIO:

1. Conecta el ánodo (pata larga) del LED a un pin GPIO
2. Conecta una resistencia de 220-330Ω en serie
3. Conecta el otro extremo de la resistencia a GND
4. Repite para otros pines según necesites

**Diagrama de ejemplo:**
```
GPIO Pin -----> LED (+) ----> Resistencia (220Ω) ----> GND
```

## Seguridad

⚠️ **Advertencias importantes:**

- Nunca conectes cargas de más de 16mA directamente a los pines GPIO
- Usa resistencias apropiadas con LEDs
- No conectes los pines directamente a 5V o podrías dañar la Raspberry Pi
- Siempre verifica las conexiones antes de encender
- Ejecuta `GPIO.cleanup()` al cerrar (la aplicación lo hace automáticamente)

## Solución de Problemas

### Error: "No module named 'RPi.GPIO'"
Instala la librería:
```bash
pip3 install RPi.GPIO
```

### Error: "Permission denied"
Ejecuta con sudo:
```bash
sudo python3 src/gpio_controller.py
```

### Los pines no responden
- Verifica que estés ejecutando en una Raspberry Pi real
- Comprueba que tienes permisos de superusuario
- Verifica las conexiones del hardware

## Desarrollo

Para contribuir al proyecto:

1. Crea un branch para tu feature: `git checkout -b feature/nueva-funcionalidad`
2. Haz tus cambios y commits
3. Envía un pull request

## Licencia

Este proyecto está disponible para uso personal y educativo.

## Autor

Creado con ayuda de Warp AI Agent.

## Referencias

- [Documentación oficial de RPi.GPIO](https://sourceforge.net/p/raspberry-gpio-python/wiki/Home/)
- [Raspberry Pi GPIO Pinout](https://pinout.xyz/)
- [Documentación de Tkinter](https://docs.python.org/3/library/tkinter.html)
