# Pin Mapping - 8 MCP23017 Architecture

## Overview
- **16 cameras** total
- **16 relay modules** (8-relay each), 1 module per camera
- **8 MCP23017 chips**, each controlling 2 relay modules (2 cameras)
- **Total: 96 relays used** (6 per camera: 2 mics × 3 relays each)
- **32 unused relay positions** (2 per module)

## Module Layout per Camera
Each 8-relay module is organized as:
```
Relay Module (8 positions)
├── Relay 0-2: Microphone 1 (3 relays for attenuation control)
├── Relay 3-5: Microphone 2 (3 relays for attenuation control)
└── Relay 6-7: UNUSED
```

## MCP23017 to Camera Mapping

### Chip 0 - Address 0x20 (CAM 1-2)
**Address pins: A2=0, A1=0, A0=0**
```
Pins 0-7  → CAM 1 Module
  Pin 0-2   → CAM 1, Mic 1 (relays 0,1,2)
  Pin 3-5   → CAM 1, Mic 2 (relays 3,4,5)
  Pin 6-7   → UNUSED

Pins 8-15 → CAM 2 Module
  Pin 8-10  → CAM 2, Mic 1 (relays 0,1,2)
  Pin 11-13 → CAM 2, Mic 2 (relays 3,4,5)
  Pin 14-15 → UNUSED
```

### Chip 1 - Address 0x21 (CAM 3-4)
**Address pins: A2=0, A1=0, A0=1**
```
Pins 0-7  → CAM 3 Module
  Pin 0-2   → CAM 3, Mic 1
  Pin 3-5   → CAM 3, Mic 2
  Pin 6-7   → UNUSED

Pins 8-15 → CAM 4 Module
  Pin 8-10  → CAM 4, Mic 1
  Pin 11-13 → CAM 4, Mic 2
  Pin 14-15 → UNUSED
```

### Chip 2 - Address 0x22 (CAM 5-6)
**Address pins: A2=0, A1=1, A0=0**
```
Pins 0-7  → CAM 5 Module
Pins 8-15 → CAM 6 Module
```

### Chip 3 - Address 0x23 (CAM 7-8)
**Address pins: A2=0, A1=1, A0=1**
```
Pins 0-7  → CAM 7 Module
Pins 8-15 → CAM 8 Module
```

### Chip 4 - Address 0x24 (CAM 9-10)
**Address pins: A2=1, A1=0, A0=0**
```
Pins 0-7  → CAM 9 Module
Pins 8-15 → CAM 10 Module
```

### Chip 5 - Address 0x25 (CAM 11-12)
**Address pins: A2=1, A1=0, A0=1**
```
Pins 0-7  → CAM 11 Module
Pins 8-15 → CAM 12 Module
```

### Chip 6 - Address 0x26 (CAM 13-14)
**Address pins: A2=1, A1=1, A0=0**
```
Pins 0-7  → CAM 13 Module
Pins 8-15 → CAM 14 Module
```

### Chip 7 - Address 0x27 (CAM 15-16)
**Address pins: A2=1, A1=1, A0=1**
```
Pins 0-7  → CAM 15 Module
Pins 8-15 → CAM 16 Module
```

## Complete Pin Mapping Table

| Camera | Mic 1 Pins | Mic 2 Pins | Unused | MCP23017 Chip | Chip Address |
|--------|------------|------------|--------|---------------|--------------|
| CAM 1  | 0, 1, 2    | 3, 4, 5    | 6, 7   | 0             | 0x20         |
| CAM 2  | 8, 9, 10   | 11, 12, 13 | 14, 15 | 0             | 0x20         |
| CAM 3  | 0, 1, 2    | 3, 4, 5    | 6, 7   | 1             | 0x21         |
| CAM 4  | 8, 9, 10   | 11, 12, 13 | 14, 15 | 1             | 0x21         |
| CAM 5  | 0, 1, 2    | 3, 4, 5    | 6, 7   | 2             | 0x22         |
| CAM 6  | 8, 9, 10   | 11, 12, 13 | 14, 15 | 2             | 0x22         |
| CAM 7  | 0, 1, 2    | 3, 4, 5    | 6, 7   | 3             | 0x23         |
| CAM 8  | 8, 9, 10   | 11, 12, 13 | 14, 15 | 3             | 0x23         |
| CAM 9  | 0, 1, 2    | 3, 4, 5    | 6, 7   | 4             | 0x24         |
| CAM 10 | 8, 9, 10   | 11, 12, 13 | 14, 15 | 4             | 0x24         |
| CAM 11 | 0, 1, 2    | 3, 4, 5    | 6, 7   | 5             | 0x25         |
| CAM 12 | 8, 9, 10   | 11, 12, 13 | 14, 15 | 5             | 0x25         |
| CAM 13 | 0, 1, 2    | 3, 4, 5    | 6, 7   | 6             | 0x26         |
| CAM 14 | 8, 9, 10   | 11, 12, 13 | 14, 15 | 6             | 0x26         |
| CAM 15 | 0, 1, 2    | 3, 4, 5    | 6, 7   | 7             | 0x27         |
| CAM 16 | 8, 9, 10   | 11, 12, 13 | 14, 15 | 7             | 0x27         |

## Attenuation Control Mapping

Each microphone uses 3 relays to control attenuation levels:

| dB Level | Relay 0 | Relay 1 | Relay 2 |
|----------|---------|---------|---------|
| 60 dB    | ON      | ON      | ON      |
| 50 dB    | ON      | ON      | OFF     |
| 40 dB    | ON      | OFF     | ON      |
| 30 dB    | ON      | OFF     | OFF     |
| 20 dB    | OFF     | ON      | ON      |

## Physical Wiring Guide

### I2C Bus Connection
All MCP23017 chips share the same I2C bus:
- **SDA**: Connect all SDA pins together to Raspberry Pi SDA (GPIO 2)
- **SCL**: Connect all SCL pins together to Raspberry Pi SCL (GPIO 3)
- **VCC**: 3.3V or 5V (depending on module specification)
- **GND**: Common ground

### Address Configuration
Configure A0, A1, A2 pins for each chip according to the table above:
- Connect to GND for '0'
- Connect to VCC for '1'

### Relay Module Connections
- **MCP23017 GPIO pins** → Relay module control inputs (IN1-IN8)
- **JD-VCC** → External 5V power supply (for relay coils)
- **VCC** → Logic level power (from Raspberry Pi or separate supply)
- **GND** → Common ground (shared with Raspberry Pi and MCP23017)

## Cabling Simplification Benefits

This architecture provides:
1. **Organized layout**: Each camera = 1 relay module = 1 cable
2. **Easy troubleshooting**: Identify camera by module
3. **Simplified wiring**: 8 pins per module instead of distributed pins
4. **Future expansion**: 2 spare relays per camera for additional features
5. **Modular replacement**: Swap entire camera module without affecting others
