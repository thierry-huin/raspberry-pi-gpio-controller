# Placas y Módulos Relay para Raspberry Pi

## ✅ SÍ, EXISTEN PLACAS ESPECIALIZADAS

En lugar de armar un circuito manualmente, puedes comprar placas HAT o módulos que incluyen todo lo necesario.

---

## OPCIÓN 1: Módulos de Relés Estándar (MÁS ECONÓMICO)

### Módulo de 24 Canales (2x 12 canales)

**Descripción:**
- 24 canales de relés independientes
- Optoacoplamiento integrado
- Trigger: 3.3V compatible (perfecto para RPi)
- Contactos: Normalmente abierto (NO)
- Aislamiento eléctrico completo

**Especificaciones:**
- Voltaje entrada: 5V
- Voltaje salida: DC 30V / AC 240V máximo
- Corriente máx por relé: 10A
- Respuesta: ~30ms
- Ciclo de vida: >100,000 ciclos

**Conexión RPi:**
```
GPIO → Módulo Relay (IN1-IN24)
       ↓
       Contactos relay (NO/COM) → DB-50 de CCU
```

**Ventajas:**
- Muy barato (~$20-30 USD)
- Fácil de conseguir en Amazon, eBay, AliExpress
- No requiere componentes adicionales
- Ya está comprobado con RPi

**Desventajas:**
- Requiere soldar/crimpear 24 conexiones al DB-50
- Ocupa bastante espacio
- Necesita caja para montaje

**Marcas recomendadas:**
- SainSmart 24 Channel Relay Module
- Elegoo 24 Channel Relay Module
- HiLetgo 24 Channel Relay Module

**Búsqueda en línea:**
- Amazon: "24 Channel Relay Module 5V optocoupler Raspberry Pi"
- AliExpress: "24 channel relay module PLC"
- eBay: "24 channel relay board Arduino"

---

## OPCIÓN 2: Módulos Individuales (MODULAR)

Si prefieres mayor flexibilidad, usa módulos de 8 canales:

### Módulo de 8 Canales (x3 = 24 canales)

**Ventajas:**
- Más compacto que 1x24
- Fácil de organizar (1 módulo por 2 CCUs)
- Reemplazo simple si falla un módulo

**Configuración:**
```
Módulo A (8 canales) → CCU 1 (6 canales) + CCU 2 (2 canales)
Módulo B (8 canales) → CCU 2 (4 canales) + CCU 3 (4 canales)
Módulo C (8 canales) → CCU 3 (2 canales) + CCU 4 (6 canales)
```

**Productos:**
- SainSmart 8 Channel Relay Module
- Elegoo 8 Channel Relay Module
- Denkovi 8 Channel Relay Board 24V

---

## OPCIÓN 3: HAT Profesional (MÁS CARO, PERO COMPLETO)

### HAT con Relés Integrados

**Ventajas:**
- Se conecta directamente a GPIO header
- Sin cableado extra
- Protección integrada
- Enclosure profesional

**Opciones:**
- **Numato Lab 24 Channel USB GPIO Module** (~$150-200)
  - HAT profesional con 24 relés integrados
  - Interfaz USB o GPIO
  - Software incluido
  - Soporte técnico

- **Seeed Studio Grove Relay Modules** (~$5-10 por módulo)
  - Módulos individuales con interfaz Grove
  - Requiere shield Grove
  - Muy modular pero caro si necesitas 24

**Búsqueda:**
- "Raspberry Pi HAT relay 24 channel"
- "Numato Lab 24 Channel GPIO Module"

---

## OPCIÓN 4: CIRCUITO CUSTOMIZADO (LO QUE DISEÑAMOS)

### Características de nuestro diseño:

```
Componentes:
├── 2x Módulo de 12 relés ($15 c/u)
├── 4x Conector DB-50 macho ($5 c/u)
├── Cable multipar 7 hilos ($20)
├── Fuente 5V 2A ($15)
└── Cajetín y conectores ($20)
─────────────────────────────
Total: ~$120-150
```

**Ventajas:**
- Más barato que opciones profesionales
- Customizable para futuras necesidades
- Fácil de reparar
- Escalable

**Desventajas:**
- Requiere soldadura/crimpeado
- Más tiempo de ensamblaje
- Requiere conocimiento básico de electrónica

---

## COMPARATIVA

| Característica | 24 Relés | Módulos 8ch (x3) | HAT Professional | Nuestro Circuito |
|---|---|---|---|---|
| **Precio** | $25-35 | $45-60 | $150-200 | $120-150 |
| **Canales** | 24 | 24 | 24 | 24 |
| **Facilidad** | Fácil | Muy fácil | Muy fácil | Media |
| **Montaje** | Soldadura | Soldadura/Grove | Directo | Soldadura |
| **Enclosure** | No incluido | No incluido | Sí | No incluido |
| **Soporte técnico** | Comunidad | Seeed | Excelente | None |

---

## RECOMENDACIÓN PARA TU PROYECTO

### Mejor relación precio-facilidad:

**Opción 1 + Opción 2 COMBINADAS:**

```
┌─────────────────────────────────────────────────────┐
│ 1. Compra 24 Channel Relay Module ($25-30)          │
│    - Baratísimo                                      │
│    - Ya tiene optoacoplamiento                       │
│    - Compatible con 3.3V RPi                         │
│                                                      │
│ 2. Compra 4x Conector DB-50 + cable multipar        │
│    - Crimp los 24 cables directamente a relés       │
│    - Distribuye en 4 conectores DB-50              │
│                                                      │
│ 3. Tu código Python NO cambia                        │
│    - Ya tienes GPIO → Relé funcionando              │
│    - Solo cambias hardware de LEDs a relés          │
└─────────────────────────────────────────────────────┘
```

**Total: ~$50-80 USD + soldadura/crimpeado**

---

## ALTERNATIVA PROFESIONAL (SI TIENES PRESUPUESTO)

Si quieres algo listo para producción:

**Numato Lab 24 Channel USB GPIO Module**
- Precio: ~$150-200
- No necesita soldadura
- Interfaz USB + GPIO
- Enclosure profesional
- Software Windows/Linux/macOS incluido

**Ventajas:**
- Completamente listo
- Profesional
- Soporte técnico
- Garantía

**Búsqueda:**
```
Numato Lab 24 Channel USB GPIO Module
https://numato.com/
```

---

## CÓMO COMPRAR

### Para el módulo de 24 relés:

**Amazon (más rápido, +30% caro):**
- Buscar: "24 Channel 5V Relay Module Optocoupler"
- Filtrar: "Prime eligible", "Ships from US"

**AliExpress (más barato, 2-4 semanas):**
- Buscar: "24 channel relay module PLC"
- Filtrar: "Free Shipping", reviews >4.5 stars

**eBay (balanceado):**
- Buscar: "24 channel relay board Arduino"

### Para conectores DB-50:

**Digi-Key, Mouser, Arrow Electronics:**
- Buscar: "DB-50 Male Connector Solder Cup"
- Presupuestar: $5-10 USD

**AliExpress:**
- Buscar: "DB50 male connector" o "D-Sub 50"
- Precio: $2-5 USD

### Para cable multipar:

**Amazon:**
- Buscar: "multicore cable 7 conductor" o "ribbon cable 7 wire"
- Gauge: 24-28 AWG

**AliExpress:**
- Buscar: "multicore wire 7x0.75mm2"

---

## INSTALACIÓN RECOMENDADA

### Paso 1: Recibir módulo de relés

Verificar:
```
✓ 24 canales
✓ Optoacoplamiento visible
✓ Relés sin daños
✓ Jumper para 5V presente
```

### Paso 2: Preparar cables

```
Necesitas:
- 24 hilos de cable (del multipar)
- 1 hilo para GND común
- Herramientas: Multímetro, soldador, crimper
```

### Paso 3: Preparar conectores DB-50

```
Para 4x DB-50:
- Soldadores/crimper cada pin
- Dejar pin 25 para GND común de todas
- Usar termoencogible para aislamiento
```

### Paso 4: Cablear

```
Relé 1-6  → DB-50 #1 (Pines 36-38, 41-43 + 25)
Relé 7-12 → DB-50 #2 (Pines 36-38, 41-43 + 25)
Relé 13-18 → DB-50 #3 (Pines 36-38, 41-43 + 25)
Relé 19-24 → DB-50 #4 (Pines 36-38, 41-43 + 25)
```

### Paso 5: Probar

```bash
# En RPi:
sudo python3 -c "
import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(2, GPIO.OUT)
GPIO.output(2, GPIO.HIGH)  # ¿Suena el relé?
import time
time.sleep(2)
GPIO.output(2, GPIO.LOW)
GPIO.cleanup()
"
```

---

## RECURSOS ÚTILES

### Compras recomendadas:

1. **AliExpress Bundle:**
   - 24 Channel Relay Module: $25
   - DB-50 Male Connector x4: $8
   - Multicore Cable (10m): $5
   - **Total: $38**

2. **Amazon Quick Buy:**
   - 24 Channel Relay Module (Prime): $35
   - DB-50 Connector Kit: $15
   - **Total: $50**

3. **Professional (Numato):**
   - 24 Channel USB GPIO Module: $180
   - **Total: $180 (listo para instalar)**

---

## CONCLUSIÓN

**Recomendación final para ti:**

✅ **Compra el módulo de 24 relés (~$25-30) + conectores DB-50 (~$10)**

Razones:
1. Baratísimo comparado con otras opciones
2. Perfectamente compatible con RPi
3. Tu código Python NO necesita cambios
4. Solo requiere soldadura básica
5. Exactamente lo que diseñamos en el circuito

**Tiempo total de ensamblaje:** 2-3 horas
**Costo total:** ~$60-80 USD
**Resultado:** Sistema profesional y confiable
