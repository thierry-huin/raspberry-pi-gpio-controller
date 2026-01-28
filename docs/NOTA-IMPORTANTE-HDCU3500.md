# NOTA IMPORTANTE: Conectores HDCU-3500

## ✅ HALLAZGO CRÍTICO CONFIRMADO

### Pines de Control de Ganancia en DB-50

La **Sony HDCU-3500 TIENE pines GPI para control de ganancia** en el conector DB-50:

#### MIC 1 (Micrófono 1)
- **Pin 36** = Bit 0 de ganancia
- **Pin 37** = Bit 1 de ganancia
- **Pin 38** = Bit 2 de ganancia

#### MIC 2 (Micrófono 2)
- **Pin 41** = Bit 0 de ganancia
- **Pin 42** = Bit 1 de ganancia
- **Pin 43** = Bit 2 de ganancia

### Lógica de Control (3 bits = 8 niveles)

Cada micrófono usa 3 pines binarios para controlar 5 niveles de atenuación:

| Bit 2 | Bit 1 | Bit 0 | Nivel dB |
|-------|-------|-------|----------|
| 1     | 1     | 1     | 60 dB    |
| 1     | 1     | 0     | 50 dB    |
| 1     | 0     | 1     | 40 dB    |
| 1     | 0     | 0     | 30 dB    |
| 0     | 1     | 1     | 20 dB    |

## Especificaciones del DB-50

El conector DB-50 del panel trasero incluye:

- **INTERCOM** (PROD/ENG)
- **PGM** (Program audio)
- **TALLY** (Red, Green, Yellow)
- **FLAG**
- **PINES DE CONTROL DE GANANCIA** (36-38, 41-43)

### Opciones Alternativas:

1. **Control vía Protocolo RCP/MSU**
   - Usar el puerto RCP (Remote Control Panel)
   - Requiere implementar protocolo Sony RCP
   - Más complejo pero es el método profesional

2. **Control vía Red (Web Menu)**
   - La HDCU-3500 tiene interfaz web
   - Posible control remoto vía HTTP/API
   - Necesitas investigar la API de Sony

3. **Módulo Opcional GPIO**
   - Verificar si existe tarjeta opcional CN-3847 (mencionada en docs)
   - Esta tarjeta podría agregar pines GPIO al DB-50

4. **Control de Audio en Cámara HDC-3500**
   - Control directo de ganancia de audio en la cámara
   - Requeriría acceso a los menús de cámara

## Próximos Pasos Recomendados

1. **Verificar hardware real**:
   - Inspeccionar el panel trasero de tus CCUs
   - Anotar todos los conectores disponibles
   - Verificar si hay tarjetas opcionales instaladas

2. **Consultar con Sony**:
   - Contactar soporte técnico de Sony
   - Preguntar sobre control remoto de ganancia de audio
   - Solicitar documentación de protocolo RCP

3. **Considerar RCP-3500**:
   - Panel de control remoto Sony RCP-3500
   - Podría ser necesario emular este protocolo
   - Investigar si hay documentación disponible

## Referencias Encontradas

- Manual de servicio HDCU-3500 (ManualsLib)
- Especificaciones técnicas en pro.sony.com
- Cables breakout SA&J Electronics para DB-50
- CVP connector details document

## Información Adicional Encontrada

Según documentación de CVP sobre CCUs Sony:
- La **HDCU-4300** (modelo superior) tiene una tarjeta opcional **CN-3847** que añade:
  - INTERCOM/TALLY/PGM
  - MIC-REMOTE
  - WFREMOTE
  - ASPECT CONTROL
  - **GPIO** (50-pin Sub-D)

Sin embargo, **NO hay confirmación** de que la HDCU-3500 tenga esta tarjeta opcional disponible.

### Cables Breakout Disponibles

SA&J Electronics fabrica cables breakout para HDCU-3500:
- DB50 Male → 8 XLRs (Intercom + Tally)
- Confirma que el DB-50 es para audio/intercom/tally
- **NO mencionan GPIO** en las especificaciones

## Estado Actual

⚠️ **BLOQUEADO**: No podemos proceder con el diseño del circuito hasta confirmar:

### Preguntas Críticas:

1. **¿Cómo controlan actualmente la atenuación de audio en tus CCUs?**
   - ¿Manualmente desde la CCU?
   - ¿Con panel RCP-3500?
   - ¿Con software?

2. **¿Qué conectores tienes disponibles en el panel trasero?**
   - ¿Solo DB-50 para intercom?
   - ¿Tienes algún puerto RCP?
   - ¿Tienes red/Ethernet?

3. **¿Las CCUs tienen tarjetas opcionales instaladas?**
   - Abre el panel trasero y verifica
   - Busca etiqueta "CN-3847" o similar

### Opciones Realistas:

**A. Control por Red (Recomendado)**
- Las HDCU-3500 tienen interfaz web
- Raspberry Pi puede enviar comandos HTTP/API
- NO requiere hardware adicional
- Requiere ingeniería inversa del protocolo web

**B. Control por RCP (Profesional)**
- Emular panel RCP-3500 desde Raspberry Pi
- Requiere protocolo Sony RCP (propietario)
- Muy complejo sin documentación oficial

**C. Modificación Interna (NO RECOMENDADO)**
- Acceder a la placa interna de la CCU
- Conectar GPIOs directamente a circuitos de control
- **ANULA GARANTÍA**
- **RIESGO DE DAÑO**
