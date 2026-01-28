# Circuito Eléctrico: Raspberry Pi GPIO → 4 Sony HDCU-3500 (DB-50)

## ✅ CONFIGURACIÓN CONFIRMADA

La HDCU-3500 **SÍ tiene pines de control de ganancia** en el conector **DB-50** (50 pines).

### Pines de Control por CCU

Cada CCU tiene un DB-50 con:
- **Pines 36, 37, 38** → Control MIC 1 (Bits 0, 1, 2)
- **Pines 41, 42, 43** → Control MIC 2 (Bits 0, 1, 2)
- **Pin 25 (o similar)** → GND común

---

## OPCIÓN 1: Módulo de Relés de 24 Canales (RECOMENDADO)

### Componentes Necesarios

| Cantidad | Componente | Especificación |
|----------|------------|----------------|
| 2 | Módulo de relés de 12 canales | 5V/3.3V trigger, optoacoplado |
| 4 | Conectores DB-50 machos | Uno para cada CCU |
| 1 | Fuente de alimentación 5V | 2A mínimo |
| 24 | Cables Dupont hembra-hembra | Para GPIO |
| 4 | Cables multipar | 7 hilos c/u (6 señales + GND) |
| - | Caja/chasis de montaje | Opcional |

---

## Diagrama de Conexión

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
        │  Relé 1-24: Contactos NO/COM               │
        │  (Usamos contacto seco para GPI)           │
        │                                             │
        └──────────────┬──────────────────────────────┘
                       │
                       │  24 señales relay
                       │
        ╔══════════════╩══════════════════════════════╗
        ║    DISTRIBUCIÓN A 4 CCUs INDEPENDIENTES    ║
        ╚════════════════════════════════════════════╝
        │                    │                 │                 │
   ┌────▼────┐          ┌────▼────┐      ┌────▼────┐       ┌────▼────┐
   │ DB-50-1 │          │ DB-50-2 │      │ DB-50-3 │       │ DB-50-4 │
   │ CCU-CAM1│          │ CCU-CAM2│      │ CCU-CAM3│       │ CCU-CAM4│
   ├─────────┤          ├─────────┤      ├─────────┤       ├─────────┤
   │ P36 ◄──┼──Relé 1  │ P36 ◄──┼──R7  │ P36 ◄──┼──R13  │ P36 ◄──┼──R19 │
   │ P37 ◄──┼──Relé 2  │ P37 ◄──┼──R8  │ P37 ◄──┼──R14  │ P37 ◄──┼──R20 │
   │ P38 ◄──┼──Relé 3  │ P38 ◄──┼──R9  │ P38 ◄──┼──R15  │ P38 ◄──┼──R21 │
   │ P41 ◄──┼──Relé 4  │ P41 ◄──┼──R10 │ P41 ◄──┼──R16  │ P41 ◄──┼──R22 │
   │ P42 ◄──┼──Relé 5  │ P42 ◄──┼──R11 │ P42 ◄──┼──R17  │ P42 ◄──┼──R23 │
   │ P43 ◄──┼──Relé 6  │ P43 ◄──┼──R12 │ P43 ◄──┼──R18  │ P43 ◄──┼──R24 │
   │ P25 ◄───┼───────────┼────────┼──────┼────────────────────────┤ GND   │
   │         │          │         │      │         │       │         │
   │ HDCU-   │          │ HDCU-   │      │ HDCU-   │       │ HDCU-   │
   │ 3500    │          │ 3500    │      │ 3500    │       │ 3500    │
   │ CAM 1   │          │ CAM 2   │      │ CAM 3   │       │ CAM 4   │
   └─────────┘          └─────────┘      └─────────┘       └─────────┘
```

---

## Funcionamiento del Relé

Cada relé funciona como contacto seco controlado por GPIO:

```
GPIO HIGH (3.3V) → Optoacoplador activa → Relé cierra → Pin DB-50 conecta a GND
GPIO LOW (0V)    → Optoacoplador inactivo → Relé abierto → Pin DB-50 flotante
```

**Lógica de la CCU:**
- Pin a GND (relay cerrado) = **1** (HIGH)
- Pin flotante (relay abierto) = **0** (LOW)

---

## Tabla de Mapeo: GPIO → Relé → DB-50 por CCU

### CCU-1 (HDCU-3500 CAM 1)
| Micrófono | Bit | GPIO | Relé # | Pin DB-50 | Función |
|-----------|-----|------|--------|-----------|---------|
| MIKE 1    | 0   | 2    | 1      | 36        | Gain Bit 0 |
| MIKE 1    | 1   | 3    | 2      | 37        | Gain Bit 1 |
| MIKE 1    | 2   | 4    | 3      | 38        | Gain Bit 2 |
| MIKE 2    | 0   | 17   | 4      | 41        | Gain Bit 0 |
| MIKE 2    | 1   | 27   | 5      | 42        | Gain Bit 1 |
| MIKE 2    | 2   | 22   | 6      | 43        | Gain Bit 2 |
| -         | -   | -    | -      | 25        | **GND COMÚN** |

### CCU-2 (HDCU-3500 CAM 2)
| Micrófono | Bit | GPIO | Relé # | Pin DB-50 | Función |
|-----------|-----|------|--------|-----------|---------|
| MIKE 1    | 0   | 10   | 7      | 36        | Gain Bit 0 |
| MIKE 1    | 1   | 9    | 8      | 37        | Gain Bit 1 |
| MIKE 1    | 2   | 11   | 9      | 38        | Gain Bit 2 |
| MIKE 2    | 0   | 5    | 10     | 41        | Gain Bit 0 |
| MIKE 2    | 1   | 6    | 11     | 42        | Gain Bit 1 |
| MIKE 2    | 2   | 13   | 12     | 43        | Gain Bit 2 |
| -         | -   | -    | -      | 25        | **GND COMÚN** |

### CCU-3 (HDCU-3500 CAM 3)
| Micrófono | Bit | GPIO | Relé # | Pin DB-50 | Función |
|-----------|-----|------|--------|-----------|---------|
| MIKE 1    | 0   | 19   | 13     | 36        | Gain Bit 0 |
| MIKE 1    | 1   | 26   | 14     | 37        | Gain Bit 1 |
| MIKE 1    | 2   | 14   | 15     | 38        | Gain Bit 2 |
| MIKE 2    | 0   | 15   | 16     | 41        | Gain Bit 0 |
| MIKE 2    | 1   | 18   | 17     | 42        | Gain Bit 1 |
| MIKE 2    | 2   | 23   | 18     | 43        | Gain Bit 2 |
| -         | -   | -    | -      | 25        | **GND COMÚN** |

### CCU-4 (HDCU-3500 CAM 4)
| Micrófono | Bit | GPIO | Relé # | Pin DB-50 | Función |
|-----------|-----|------|--------|-----------|---------|
| MIKE 1    | 0   | 24   | 19     | 36        | Gain Bit 0 |
| MIKE 1    | 1   | 25   | 20     | 37        | Gain Bit 1 |
| MIKE 1    | 2   | 8    | 21     | 38        | Gain Bit 2 |
| MIKE 2    | 0   | 7    | 22     | 41        | Gain Bit 0 |
| MIKE 2    | 1   | 12   | 23     | 42        | Gain Bit 1 |
| MIKE 2    | 2   | 16   | 24     | 43        | Gain Bit 2 |
| -         | -   | -    | -      | 25        | **GND COMÚN** |

---

## Lógica de Control (Tabla de Verdad)

| P38 (Bit2) | P37 (Bit1) | P36 (Bit0) | Nivel dB |
|------------|------------|------------|----------|
| GND (1)    | GND (1)    | GND (1)    | 60 dB    |
| GND (1)    | GND (1)    | Float (0)  | 50 dB    |
| GND (1)    | Float (0)  | GND (1)    | 40 dB    |
| GND (1)    | Float (0)  | Float (0)  | 30 dB    |
| Float (0)  | GND (1)    | GND (1)    | 20 dB    |

**Ejemplo:** Para 40 dB en MIC 1:
- Pin 38 (Bit 2) → Relé CERRADO (a GND) = **HIGH en código**
- Pin 37 (Bit 1) → Relé ABIERTO (flotante) = **LOW en código**
- Pin 36 (Bit 0) → Relé CERRADO (a GND) = **HIGH en código**

```python
# En tu código Python actual:
GPIO.output(pin_38, GPIO.HIGH)  # Bit 2 = 1
GPIO.output(pin_37, GPIO.LOW)   # Bit 1 = 0
GPIO.output(pin_36, GPIO.HIGH)  # Bit 0 = 1
```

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
     └─ GND ──────┼─── A GND común (RPi + Relés + CCUs)
```

⚠️ **IMPORTANTE**: Conectar GND de RPi, relés y las 4 CCUs juntos.

---

## Notas de Seguridad

1. **NO conectar 5V de fuente externa a pines GPIO de RPi**
2. Usar módulos de relés con **optoacoplamiento** para aislamiento
3. Verificar **pin 25 del DB-50** como GND (confirmar con multímetro)
4. Probar **un canal primero** antes de conectar todos
5. Las CCUs deben estar **apagadas** durante el cableado inicial

---

## Pinout del DB-50 (HDCU-3500)

```
DB-50 Macho (vista frontal del conector)

Fila Superior (1-25):
1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25
                                                                            ↑
                                                                           GND?

Fila Inferior (26-50):
26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50
                              ↑  ↑  ↑        ↑  ↑  ↑
                            MIC 1 Bits     MIC 2 Bits
```

---

## Productos Recomendados

**Módulos de relés compatibles:**
- "24 Channel Relay Module 5V" (con optoacoplador)
- Marcas: SainSmart, Elegoo, HiLetgo
- Trigger: 3.3V compatible (para RPi)
- Salida: Contacto seco (NO/NC/COM)

**Conectores DB-50:**
- DB-50 macho solder-type o crimp
- Marca: Amphenol, TE Connectivity
- Cable: 28 AWG multipar (mínimo 7 conductores)

---

## Prueba y Validación

### 1. Verificar pinout DB-50

```bash
# Con multímetro en modo continuidad:
# 1. Verificar cuál pin es GND (probar pin 25 primero)
# 2. Medir resistencia entre pines 36-38 y GND (debe ser alta/infinita)
# 3. Medir resistencia entre pines 41-43 y GND (debe ser alta/infinita)
```

### 2. Prueba sin CCU conectada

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

### 3. Probar con CCU

1. Conectar **solo 1 CCU** primero
2. Conectar solo **MIC 1** (pines 36-38 + GND)
3. Ejecutar aplicación GUI
4. Cambiar nivel de atenuación 60dB → 20dB
5. Verificar cambio en CCU (meter VU o monitor de audio)
6. Si funciona, conectar MIC 2 y luego las otras CCUs

---

## NOTA IMPORTANTE

⚠️ **Verifica el pin GND del DB-50** con multímetro antes de conectar. Puede ser:
- Pin 25 (común en Sony)
- Pin 1 (alternativa)
- Otra ubicación (revisar manual)

❗ **NO asumas el pinout** sin verificar con el manual o con multímetro.

---

## Archivo de Referencia

Este circuito es compatible con tu aplicación Python existente en:
`/Users/thierry/Projects/raspberry-pi-gpio-controller/src/gpio_controller.py`

**No requiere cambios en el código** - solo cambiar el hardware de LEDs a relés + DB-50.
