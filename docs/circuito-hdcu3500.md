# Circuito Eléctrico: Raspberry Pi GPIO → 4 Sony HDCU-3500

## Descripción General

Este circuito permite conectar los 24 GPIO de la Raspberry Pi a 4 CCUs Sony HDCU-3500 independientes (una por cámara). Cada CCU controla una cámara con 2 micrófonos, usando 6 GPIO por CCU (3 pines por micrófono para control de atenuación).

---

## OPCIÓN 1: Módulo de Relés de 24 Canales (RECOMENDADO)

### Componentes Necesarios

| Cantidad | Componente | Especificación |
|----------|------------|----------------|
| 2 | Módulo de relés de 12 canales | 5V/3.3V trigger, optoacoplado |
| 4 | Conectores DB-25 machos | Uno para cada CCU |
| 1 | Fuente de alimentación 5V | 2A mínimo |
| 24 | Cables Dupont hembra-hembra | Para GPIO |
| 4 | Cables multipar o ribbon cable | 6 hilos c/u, para conectar a cada CCU |
| - | Caja/chasis de montaje | Opcional |

### Diagrama de Conexión

```
┌─────────────────────────────────────────────────────────────────┐
│                      RASPBERRY PI 4                              │
│                                                                   │
│  GPIO 2  ──────┐                                                │
│  GPIO 3  ──────┤                                                │
│  GPIO 4  ──────┤                                                │
│  GPIO 17 ──────┤                                                │
│  GPIO 27 ──────┤                                                │
│  GPIO 22 ──────┤                                                │
│  GPIO 10 ──────┤                                                │
│  GPIO 9  ──────┤                                                │
│  GPIO 11 ──────┤                                                │
│  GPIO 5  ──────┤                                                │
│  GPIO 6  ──────┤                                                │
│  GPIO 13 ──────┤                                                │
│  GPIO 19 ──────┤                                                │
│  GPIO 26 ──────┤                                                │
│  GPIO 14 ──────┤                                                │
│  GPIO 15 ──────┤                                                │
│  GPIO 18 ──────┤                                                │
│  GPIO 23 ──────┤                                                │
│  GPIO 24 ──────┤                                                │
│  GPIO 25 ──────┤                                                │
│  GPIO 8  ──────┤                                                │
│  GPIO 7  ──────┤                                                │
│  GPIO 12 ──────┤                                                │
│  GPIO 16 ──────┤                                                │
│  GND     ──────┼────┐                                           │
│                │    │                                           │
└────────────────┼────┼───────────────────────────────────────────┘
                 │    │
                 │    │
        ┌────────▼────▼──────────────────────────────┐
        │  MÓDULO DE RELÉS 24 CANALES                │
        │  (2x 12 canales)                           │
        │                                             │
        │  VCC ◄─── 5V (Fuente externa)             │
        │  GND ◄─── GND (Fuente + RPi común)        │
        │                                             │
        │  IN1  ◄─── GPIO 2                          │
        │  IN2  ◄─── GPIO 3                          │
        │  IN3  ◄─── GPIO 4                          │
        │  IN4  ◄─── GPIO 17                         │
        │  IN5  ◄─── GPIO 27                         │
        │  IN6  ◄─── GPIO 22                         │
        │  IN7  ◄─── GPIO 10                         │
        │  IN8  ◄─── GPIO 9                          │
        │  IN9  ◄─── GPIO 11                         │
        │  IN10 ◄─── GPIO 5                          │
        │  IN11 ◄─── GPIO 6                          │
        │  IN12 ◄─── GPIO 13                         │
        │  IN13 ◄─── GPIO 19                         │
        │  IN14 ◄─── GPIO 26                         │
        │  IN15 ◄─── GPIO 14                         │
        │  IN16 ◄─── GPIO 15                         │
        │  IN17 ◄─── GPIO 18                         │
        │  IN18 ◄─── GPIO 23                         │
        │  IN19 ◄─── GPIO 24                         │
        │  IN20 ◄─── GPIO 25                         │
        │  IN21 ◄─── GPIO 8                          │
        │  IN22 ◄─── GPIO 7                          │
        │  IN23 ◄─── GPIO 12                         │
        │  IN24 ◄─── GPIO 16                         │
        │                                             │
        │  Relé 1:  NO ───┐                          │
        │           COM ──┼─── A GND CCU             │
        │                                             │
        │  Relé 2:  NO ───┐                          │
        │           COM ──┼─── A GND CCU             │
        │                                             │
        │  ...  (24 relés)                           │
        │                                             │
        └──────────────┬──────────────────────────────┘
                       │
                       │  24 cables GPIO
                       │
        ╔══════════════╩══════════════════════════════╗
        ║    DISTRIBUCIÓN A 4 CCUs INDEPENDIENTES    ║
        ╚════════════════════════════════════════════╝
        │                    │                 │                 │
        │                    │                 │                 │
   ┌────▼────┐          ┌────▼────┐      ┌────▼────┐       ┌────▼────┐
   │ DB-25-1 │          │ DB-25-2 │      │ DB-25-3 │       │ DB-25-4 │
   │ CCU-CAM1│          │ CCU-CAM2│      │ CCU-CAM3│       │ CCU-CAM4│
   ├─────────┤          ├─────────┤      ├─────────┤       ├─────────┤
   │  P1  ◄──┼──Relé 1  │  P1  ◄──┼──R7  │  P1  ◄──┼──R13  │  P1  ◄──┼──R19 │
   │  P2  ◄──┼──Relé 2  │  P2  ◄──┼──R8  │  P2  ◄──┼──R14  │  P2  ◄──┼──R20 │
   │  P3  ◄──┼──Relé 3  │  P3  ◄──┼──R9  │  P3  ◄──┼──R15  │  P3  ◄──┼──R21 │
   │  P4  ◄──┼──Relé 4  │  P4  ◄──┼──R10 │  P4  ◄──┼──R16  │  P4  ◄──┼──R22 │
   │  P5  ◄──┼──Relé 5  │  P5  ◄──┼──R11 │  P5  ◄──┼──R17  │  P5  ◄──┼──R23 │
   │  P6  ◄──┼──Relé 6  │  P6  ◄──┼──R12 │  P6  ◄──┼──R18  │  P6  ◄──┼──R24 │
   │ P13 ◄───┼──────────┼─────────┼──────┼────────────────────────┤ GND COMÚN │
   │         │          │         │      │         │       │         │
   │ HDCU-   │          │ HDCU-   │      │ HDCU-   │       │ HDCU-   │
   │ 3500    │          │ 3500    │      │ 3500    │       │ 3500    │
   │ CAM 1   │          │ CAM 2   │      │ CAM 3   │       │ CAM 4   │
   └─────────┘          └─────────┘      └─────────┘       └─────────┘
```

### Funcionamiento del Relé

Cada relé funciona como un interruptor controlado por GPIO:

```
GPIO HIGH (3.3V) → Optoacoplador activa → Relé cierra → Pin GPI conecta a GND
GPIO LOW (0V)    → Optoacoplador inactivo → Relé abierto → Pin GPI flotante
```

---

## OPCIÓN 2: Optoacopladores Discretos (Más Compacto)

### Componentes por Canal (x24)

```
                    +5V (Fuente externa)
                     │
                     ├─── 10kΩ ───┐
                     │             │
GPIO Pin ───┬────────┤             ├─── A Pin DB-25
            │        │  PC817     │
           220Ω      │  (Opto)    │
            │        │             │
           GND       └─────────────┴─── A GND CCU (Pin 13)
```

### Esquema Detallado de UN Canal

```
RPi GPIO Pin (ejemplo: GPIO 2)
      │
      ├──── 220Ω ────┤►├──── GND RPi
                      │
                   LED PC817
                      │
                Transistor PC817
                      │
                      ├──── 10kΩ ──── +5V (fuente externa)
                      │
                      └──── Pin 1 DB-25 (señal a CCU)


CCU Side:
Pin 1 DB-25 ────────┤ Entrada GPI
Pin 13 DB-25 ───────┤ GND común
```

### Lista de Materiales (Opción 2)

| Cantidad | Componente | Especificación |
|----------|------------|----------------|
| 24 | PC817 (optoacoplador) | Salida transistor |
| 24 | Resistencia 220Ω | 1/4W |
| 24 | Resistencia 10kΩ | 1/4W |
| 1 | Conector DB-25 macho | Para CCU |
| 1 | Fuente 5V 1A | Aislada |
| 1 | PCB prototipo | Opcional |
| - | Cable multipar | 26 hilos mínimo |

---

## OPCIÓN 3: Level Shifter (Si CCU acepta TTL directo)

⚠️ **SOLO si confirmas que HDCU-3500 acepta 5V TTL en entradas GPI**

```
                   ┌──────────────────┐
GPIO 2 (3.3V) ─────┤ LV1         HV1  ├───── Pin 1 DB-25
GPIO 3 (3.3V) ─────┤ LV2         HV2  ├───── Pin 2 DB-25
   ...              │  TXS0108E      │         ...
GPIO 16 (3.3V) ────┤ LV8         HV8  ├───── Pin 8 DB-25
                   │                  │
RPi 3.3V ──────────┤ VCCA             │
+5V ext ───────────┤         VCCB     │
RPi GND ───────────┤ GND          GND ├───── CCU GND
                   └──────────────────┘

Se necesitan 3 chips TXS0108E (8 canales c/u)
```

---

## Tabla de Mapeo: GPIO → Relé → DB-25 por CCU

### CCU-1 (HDCU-3500 CAM 1)
| Micrófono | Bit | GPIO | Relé # | Pin DB-25 | Función |
|-----------|-----|------|--------|-----------|----------|
| MIKE 1    | 0   | 2    | 1      | 1         | Audio Gain Bit 0 |
| MIKE 1    | 1   | 3    | 2      | 2         | Audio Gain Bit 1 |
| MIKE 1    | 2   | 4    | 3      | 3         | Audio Gain Bit 2 |
| MIKE 2    | 0   | 17   | 4      | 4         | Audio Gain Bit 0 |
| MIKE 2    | 1   | 27   | 5      | 5         | Audio Gain Bit 1 |
| MIKE 2    | 2   | 22   | 6      | 6         | Audio Gain Bit 2 |
| -         | -   | -    | -      | 13        | **GND COMÚN** |

### CCU-2 (HDCU-3500 CAM 2)
| Micrófono | Bit | GPIO | Relé # | Pin DB-25 | Función |
|-----------|-----|------|--------|-----------|----------|
| MIKE 1    | 0   | 10   | 7      | 1         | Audio Gain Bit 0 |
| MIKE 1    | 1   | 9    | 8      | 2         | Audio Gain Bit 1 |
| MIKE 1    | 2   | 11   | 9      | 3         | Audio Gain Bit 2 |
| MIKE 2    | 0   | 5    | 10     | 4         | Audio Gain Bit 0 |
| MIKE 2    | 1   | 6    | 11     | 5         | Audio Gain Bit 1 |
| MIKE 2    | 2   | 13   | 12     | 6         | Audio Gain Bit 2 |
| -         | -   | -    | -      | 13        | **GND COMÚN** |

### CCU-3 (HDCU-3500 CAM 3)
| Micrófono | Bit | GPIO | Relé # | Pin DB-25 | Función |
|-----------|-----|------|--------|-----------|----------|
| MIKE 1    | 0   | 19   | 13     | 1         | Audio Gain Bit 0 |
| MIKE 1    | 1   | 26   | 14     | 2         | Audio Gain Bit 1 |
| MIKE 1    | 2   | 14   | 15     | 3         | Audio Gain Bit 2 |
| MIKE 2    | 0   | 15   | 16     | 4         | Audio Gain Bit 0 |
| MIKE 2    | 1   | 18   | 17     | 5         | Audio Gain Bit 1 |
| MIKE 2    | 2   | 23   | 18     | 6         | Audio Gain Bit 2 |
| -         | -   | -    | -      | 13        | **GND COMÚN** |

### CCU-4 (HDCU-3500 CAM 4)
| Micrófono | Bit | GPIO | Relé # | Pin DB-25 | Función |
|-----------|-----|------|--------|-----------|----------|
| MIKE 1    | 0   | 24   | 19     | 1         | Audio Gain Bit 0 |
| MIKE 1    | 1   | 25   | 20     | 2         | Audio Gain Bit 1 |
| MIKE 1    | 2   | 8    | 21     | 3         | Audio Gain Bit 2 |
| MIKE 2    | 0   | 7    | 22     | 4         | Audio Gain Bit 0 |
| MIKE 2    | 1   | 12   | 23     | 5         | Audio Gain Bit 1 |
| MIKE 2    | 2   | 16   | 24     | 6         | Audio Gain Bit 2 |
| -         | -   | -    | -      | 13        | **GND COMÚN** |

---

## Alimentación

```
┌──────────────────────┐
│  Fuente 5V / 2A      │
│  (Aislada)           │
└────┬────────────┬────┘
     │            │
     ├─ VCC ──────┼─── A módulos de relés
     │            │
     └─ GND ──────┼─── A GND común (RPi + Relés)
```

⚠️ **IMPORTANTE**: Conectar GND de RPi, relés y fuente externa juntos.

---

## Notas de Seguridad

1. **NO conectar 5V de fuente externa a pines GPIO de RPi**
2. Usar módulos de relés con **optoacoplamiento** para aislamiento
3. Verificar **polaridad** antes de energizar
4. Probar **un canal primero** antes de conectar todos
5. La HDCU-3500 debe estar **apagada** durante el cableado

---

## Productos Recomendados

**Módulos de relés compatibles:**
- "24 Channel Relay Module 5V" (con optoacoplador)
- "16 Channel + 8 Channel Relay Module"
- Marcas: SainSmart, Elegoo, HiLetgo

**Alternativa profesional:**
- Numato Lab 24 Channel USB GPIO Module (requiere cambios en software)

---

## Prueba y Validación

### 1. Prueba sin CCU conectada

```bash
# En la Raspberry Pi, probar un GPIO
sudo python3 -c "
import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(2, GPIO.OUT)
GPIO.output(2, GPIO.HIGH)  # Debería escucharse el relé activar
import time
time.sleep(2)
GPIO.output(2, GPIO.LOW)   # Relé desactiva
GPIO.cleanup()
"
```

### 2. Medir continuidad

Con multímetro, verificar que al activar GPIO:
- Relé cierra contacto NO-COM
- Hay continuidad entre pin DB-25 y GND

### 3. Probar con CCU

1. Conectar cable DB-25 a HDCU-3500
2. Ejecutar aplicación GUI
3. Cambiar nivel de atenuación de un micrófono
4. Verificar cambio en CCU (monitor de audio o indicadores)

---

## Diagrama de Pines Raspberry Pi (Referencia)

```
     3V3  (1) (2)  5V    
   GPIO2  (3) (4)  5V    
   GPIO3  (5) (6)  GND   
   GPIO4  (7) (8)  GPIO14
     GND  (9) (10) GPIO15
  GPIO17 (11) (12) GPIO18
  GPIO27 (13) (14) GND   
  GPIO22 (15) (16) GPIO23
     3V3 (17) (18) GPIO24
  GPIO10 (19) (20) GND   
   GPIO9 (21) (22) GPIO25
  GPIO11 (23) (24) GPIO8 
     GND (25) (26) GPIO7 
   GPIO0 (27) (28) GPIO1 
   GPIO5 (29) (30) GND   
   GPIO6 (31) (32) GPIO12
  GPIO13 (33) (34) GND   
  GPIO19 (35) (36) GPIO16
  GPIO26 (37) (38) GPIO20
     GND (39) (40) GPIO21
```

---

## Archivo de Conexiones para Técnico

Guardar este archivo para referencia durante instalación:
`/Users/thierry/Projects/raspberry-pi-gpio-controller/docs/conexiones-hdcu3500.txt`
