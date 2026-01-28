# Configuración Hardware MCP23017 para 16 Cámaras Sony

## Resumen del Sistema

- **16 cámaras Sony**
- **2 micrófonos por cámara** (32 micrófonos total)
- **3 relés por micrófono** (96 relés total)
- **6 chips MCP23017** (16 GPIO por chip = 96 GPIO total)
- **Control vía I2C** (solo 2 pines de Raspberry Pi: SDA y SCL)

---

## Direcciones I2C de los Chips MCP23017

Los MCP23017 tienen direcciones configurables mediante los pines A0, A1, A2:

| Chip | Dirección I2C | A2 | A1 | A0 | Cámaras asignadas | Relés |
|------|---------------|----|----|-------|-------------------|-------|
| 0 | 0x20 | 0 | 0 | 0 | CAM 1, CAM 2, CAM 3 (parcial) | 0-15 |
| 1 | 0x21 | 0 | 0 | 1 | CAM 3-5 | 16-31 |
| 2 | 0x22 | 0 | 1 | 0 | CAM 6-8 | 32-47 |
| 3 | 0x23 | 0 | 1 | 1 | CAM 9-11 | 48-63 |
| 4 | 0x24 | 1 | 0 | 0 | CAM 12-14 | 64-79 |
| 5 | 0x25 | 1 | 0 | 1 | CAM 15-16 | 80-95 |

**Configuración de pines de dirección:**
- **0** = conectar a GND
- **1** = conectar a VCC (5V)

---

## Mapeo de Pines por Cámara

### Nomenclatura de pines MCP23017:
- Cada chip tiene **16 pines GPIO**: GPA0-GPA7 (pines 0-7), GPB0-GPB7 (pines 8-15)

### Distribución completa:

```
CAM 1:
  MIKE 1: Chip 0, Pines 0,1,2
  MIKE 2: Chip 0, Pines 3,4,5

CAM 2:
  MIKE 1: Chip 0, Pines 6,7,8
  MIKE 2: Chip 0, Pines 9,10,11

CAM 3:
  MIKE 1: Chip 0, Pines 12,13,14
  MIKE 2: Chip 0, Pin 15 + Chip 1, Pines 0,1

CAM 4:
  MIKE 1: Chip 1, Pines 2,3,4
  MIKE 2: Chip 1, Pines 5,6,7

CAM 5:
  MIKE 1: Chip 1, Pines 8,9,10
  MIKE 2: Chip 1, Pines 11,12,13

CAM 6:
  MIKE 1: Chip 1, Pines 14,15 + Chip 2, Pin 0
  MIKE 2: Chip 2, Pines 1,2,3

CAM 7:
  MIKE 1: Chip 2, Pines 4,5,6
  MIKE 2: Chip 2, Pines 7,8,9

CAM 8:
  MIKE 1: Chip 2, Pines 10,11,12
  MIKE 2: Chip 2, Pines 13,14,15

CAM 9:
  MIKE 1: Chip 3, Pines 0,1,2
  MIKE 2: Chip 3, Pines 3,4,5

CAM 10:
  MIKE 1: Chip 3, Pines 6,7,8
  MIKE 2: Chip 3, Pines 9,10,11

CAM 11:
  MIKE 1: Chip 3, Pines 12,13,14
  MIKE 2: Chip 3, Pin 15 + Chip 4, Pines 0,1

CAM 12:
  MIKE 1: Chip 4, Pines 2,3,4
  MIKE 2: Chip 4, Pines 5,6,7

CAM 13:
  MIKE 1: Chip 4, Pines 8,9,10
  MIKE 2: Chip 4, Pines 11,12,13

CAM 14:
  MIKE 1: Chip 4, Pines 14,15 + Chip 5, Pin 0
  MIKE 2: Chip 5, Pines 1,2,3

CAM 15:
  MIKE 1: Chip 5, Pines 4,5,6
  MIKE 2: Chip 5, Pines 7,8,9

CAM 16:
  MIKE 1: Chip 5, Pines 10,11,12
  MIKE 2: Chip 5, Pines 13,14,15
```

---

## Esquema de Conexión

### Conexiones Raspberry Pi ↔ MCP23017

**Bus I2C (compartido por los 6 chips):**
```
Raspberry Pi          MCP23017 (todos los chips)
─────────────────────────────────────────────────
Pin 3 (GPIO 2) SDA ──→ SDA (pin 13)
Pin 5 (GPIO 3) SCL ──→ SCL (pin 12)
Pin 2 (+5V)     ────→ VDD (pin 9)
Pin 6 (GND)     ────→ VSS (pin 10)
                     └→ A0, A1, A2 según tabla
```

### Conexiones MCP23017 ↔ Módulos de Relés

**Cada pin GPIO del MCP23017:**
```
MCP23017 Pin GPAx/GPBx ──→ Módulo Relé INx
MCP23017 VDD           ──→ VCC (5V) del módulo relé
MCP23017 VSS           ──→ GND del módulo relé
```

**Nota importante:** 
- Los módulos de relés necesitan alimentación externa de 5V con suficiente corriente
- No alimentar los 96 relés directamente desde Raspberry Pi
- Usar fuente de alimentación de **5V 5-10A** mínimo

---

## Lista de Componentes Necesarios

### Electrónica:

1. **6× MCP23017** (expandidores I2C)
   - Precio: ~2€ cada uno = **12€ total**
   
2. **12× Módulos de relés de 8 canales** (96 relés total)
   - Waveshare, SainSmart, o genéricos
   - Precio: ~15-25€ cada uno = **180-300€ total**

3. **1× Raspberry Pi 4** (4GB recomendado)
   - Precio: ~50-60€

4. **1× Fuente de alimentación 5V 10A**
   - Para alimentar relés
   - Precio: ~20-30€

5. **6× Resistencias pull-up 4.7kΩ** (para I2C, si no están en la RPi)
   - Opcional, la mayoría de RPi ya las tienen
   - Precio: ~0.50€

6. **Cables Dupont hembra-hembra** (set de 120 cables mínimo)
   - Para conexiones MCP23017 ↔ Relés
   - Precio: ~10-15€

7. **PCB protoboard grande o PCB personalizada**
   - Para montar los 6 MCP23017
   - Precio: ~15-30€

8. **Caja/gabinete industrial**
   - Para montar todo el sistema
   - Precio: ~30-50€

### Herramientas:
- Soldador (si usas PCB)
- Multímetro (para verificar conexiones)
- Destornilladores

**Costo total aproximado: 320-500€**

---

## Esquema de Cableado Simplificado

```
┌─────────────────┐
│  Raspberry Pi   │
│   GPIO 2 (SDA)  │─────┬───────────────┬───────────────┬───────────────┬───────────────┬──────────────┐
│   GPIO 3 (SCL)  │─────┼───────────────┼───────────────┼───────────────┼───────────────┼──────────────┤
│   5V            │─────┼───────────────┼───────────────┼───────────────┼───────────────┼──────────────┤
│   GND           │─────┼───────────────┼───────────────┼───────────────┼───────────────┼──────────────┤
└─────────────────┘     │               │               │               │               │              │
                        │               │               │               │               │              │
                  ┌─────▼────┐    ┌─────▼────┐    ┌─────▼────┐    ┌─────▼────┐    ┌─────▼────┐   ┌──▼──────┐
                  │ MCP23017 │    │ MCP23017 │    │ MCP23017 │    │ MCP23017 │    │ MCP23017 │   │MCP23017 │
                  │  0x20    │    │  0x21    │    │  0x22    │    │  0x23    │    │  0x24    │   │  0x25   │
                  │ A2A1A0   │    │ A2A1A0   │    │ A2A1A0   │    │ A2A1A0   │    │ A2A1A0   │   │A2A1A0   │
                  │ 000      │    │ 001      │    │ 010      │    │ 011      │    │ 100      │   │ 101     │
                  │ 16 GPIO  │    │ 16 GPIO  │    │ 16 GPIO  │    │ 16 GPIO  │    │ 16 GPIO  │   │16 GPIO  │
                  └────┬─────┘    └────┬─────┘    └────┬─────┘    └────┬─────┘    └────┬─────┘   └───┬─────┘
                       │               │               │               │               │             │
                   ┌───▼───┐       ┌───▼───┐       ┌───▼───┐       ┌───▼───┐       ┌───▼───┐     ┌─▼─────┐
                   │Relays │       │Relays │       │Relays │       │Relays │       │Relays │     │Relays │
                   │ 0-15  │       │ 16-31 │       │ 32-47 │       │ 48-63 │       │ 64-79 │     │ 80-95 │
                   └───┬───┘       └───┬───┘       └───┬───┘       └───┬───┘       └───┬───┘     └───┬───┘
                       │               │               │               │               │             │
                   ┌───▼────────────────▼───────────────▼───────────────▼───────────────▼─────────────▼───┐
                   │                      Cámaras Sony 1-16 (control de atenuación)                        │
                   └──────────────────────────────────────────────────────────────────────────────────────┘
```

---

## Instalación de Software

### 1. Habilitar I2C en Raspberry Pi:

```bash
sudo raspi-config
# Interfacing Options → I2C → Enable
```

### 2. Instalar dependencias:

```bash
sudo apt-get update
sudo apt-get install -y python3-pip i2c-tools
pip3 install adafruit-circuitpython-mcp230xx
pip3 install adafruit-blinka
```

### 3. Verificar chips I2C conectados:

```bash
sudo i2cdetect -y 1
```

**Salida esperada:**
```
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:          -- -- -- -- -- -- -- -- -- -- -- -- -- 
10: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
20: 20 21 22 23 24 25 -- -- -- -- -- -- -- -- -- -- 
30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
...
```

Deberías ver las direcciones **0x20, 0x21, 0x22, 0x23, 0x24, 0x25**.

### 4. Ejecutar el programa:

```bash
sudo python3 src/opto_i2c.py
```

---

## Pruebas y Diagnóstico

### Probar un chip individual:

```python
import board
import busio
from adafruit_mcp230xx.mcp23017 import MCP23017
import digitalio

# Inicializar I2C
i2c = busio.I2C(board.SCL, board.SDA)

# Conectar al chip 0 (dirección 0x20)
mcp = MCP23017(i2c, address=0x20)

# Configurar pin 0 como salida
pin0 = mcp.get_pin(0)
pin0.direction = digitalio.Direction.OUTPUT

# Encender relé
pin0.value = True

# Apagar relé
pin0.value = False
```

### Problemas comunes:

1. **Error "No I2C device at address"**
   - Verificar conexiones SDA/SCL
   - Verificar configuración A0/A1/A2
   - Comprobar alimentación 5V

2. **Algunos relés no responden**
   - Verificar alimentación de los módulos de relés
   - Comprobar conexiones individuales
   - Medir voltaje en pines del MCP23017

3. **I2C no detecta chips**
   - Verificar que I2C está habilitado en raspi-config
   - Comprobar resistencias pull-up (4.7kΩ)
   - Verificar cables no demasiado largos (<30cm recomendado)

---

## Notas de Seguridad

⚠️ **IMPORTANTE:**

1. **Nunca conectar/desconectar chips con el sistema encendido**
2. **Verificar direcciones I2C únicas** antes de conectar
3. **Usar fuente externa para relés**, no alimentar desde RPi
4. **Tierra común** entre RPi, MCP23017 y módulos de relés
5. **Proteger contra cortocircuitos** en las conexiones I2C

---

## Diagrama de Pines MCP23017

```
         ┌─────────────────────┐
    GPB0 │1                 28│ GPA7
    GPB1 │2                 27│ GPA6
    GPB2 │3                 26│ GPA5
    GPB3 │4                 25│ GPA4
    GPB4 │5                 24│ GPA3
    GPB5 │6                 23│ GPA2
    GPB6 │7                 22│ GPA1
    GPB7 │8                 21│ GPA0
     VDD │9                 20│ INTA
     VSS │10                19│ INTB
      NC │11                18│ RESET
     SCL │12                17│ A2
     SDA │13                16│ A1
      NC │14                15│ A0
         └─────────────────────┘
```

**Conexión de direcciones:**
- A0, A1, A2 → GND (0) o VDD (1) según tabla de direcciones
- RESET → VDD (siempre activo)
- INTA, INTB → no conectar (no se usan interrupciones)

---

## Mantenimiento

- **Revisión periódica** de conexiones
- **Limpieza** de polvo en componentes
- **Verificar temperatura** de los módulos de relés
- **Backup** de configuración del software

Para soporte técnico, consultar:
- Datasheet MCP23017: https://ww1.microchip.com/downloads/en/devicedoc/20001952c.pdf
- Adafruit CircuitPython: https://docs.circuitpython.org/projects/mcp230xx/
