#!/usr/bin/env python3
"""
Test script to detect and verify MCP23017 connection
"""

import sys

print("=" * 60)
print("MCP23017 Detection Test")
print("=" * 60)

# Test 1: Check if I2C is available
print("\n1. Checking I2C bus availability...")
try:
    import board
    import busio
    i2c = busio.I2C(board.SCL, board.SDA)
    print("   ✓ I2C bus initialized successfully")
except Exception as e:
    print(f"   ✗ ERROR: Cannot initialize I2C bus: {e}")
    print("\n   Solutions:")
    print("   - Enable I2C: sudo raspi-config → Interface Options → I2C")
    print("   - Install dependencies: pip3 install -r requirements.txt")
    sys.exit(1)

# Test 2: Scan I2C bus for devices
print("\n2. Scanning I2C bus for devices...")
try:
    while not i2c.try_lock():
        pass
    
    devices = i2c.scan()
    i2c.unlock()
    
    if devices:
        print(f"   ✓ Found {len(devices)} device(s):")
        for device in devices:
            print(f"     - Address: 0x{device:02x}")
    else:
        print("   ✗ No I2C devices found")
        print("\n   Check:")
        print("   - Wiring connections (SDA, SCL, VCC, GND)")
        print("   - A0, A1, A2 pins are connected to GND or VCC")
        print("   - Run: sudo i2cdetect -y 1")
        sys.exit(1)
        
except Exception as e:
    print(f"   ✗ ERROR scanning I2C bus: {e}")
    sys.exit(1)

# Test 3: Try to initialize MCP23017
print("\n3. Attempting to initialize MCP23017...")

# Try common addresses
addresses_to_try = [0x20, 0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27]
mcp = None
found_address = None

from adafruit_mcp230xx.mcp23017 import MCP23017

for addr in addresses_to_try:
    if addr in devices:
        try:
            print(f"   Trying address 0x{addr:02x}...")
            mcp = MCP23017(i2c, address=addr)
            found_address = addr
            print(f"   ✓ MCP23017 initialized at address 0x{addr:02x}")
            break
        except Exception as e:
            print(f"   ✗ Failed at 0x{addr:02x}: {e}")

if mcp is None:
    print("\n   ✗ Could not initialize MCP23017")
    print("\n   Detected devices but MCP23017 initialization failed.")
    print("   This might be a different I2C device or wiring issue.")
    sys.exit(1)

# Test 4: Test GPIO pins
print("\n4. Testing GPIO pins...")
try:
    from digitalio import Direction
    
    # Test pin GPA0
    pin = mcp.get_pin(0)
    pin.direction = Direction.OUTPUT
    
    print("   Testing GPA0 (pin 0)...")
    pin.value = True
    print("   - Set HIGH")
    pin.value = False
    print("   - Set LOW")
    
    print("   ✓ GPIO test successful")
    
except Exception as e:
    print(f"   ✗ ERROR testing GPIO: {e}")
    sys.exit(1)

# Summary
print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(f"✓ MCP23017 detected at address: 0x{found_address:02x}")
print(f"✓ GPIO pins working correctly")
print(f"\nAddress configuration (A2-A1-A0):")

a0 = (found_address & 0x01) != 0
a1 = (found_address & 0x02) != 0
a2 = (found_address & 0x04) != 0

print(f"  A0: {'VCC' if a0 else 'GND'}")
print(f"  A1: {'VCC' if a1 else 'GND'}")
print(f"  A2: {'VCC' if a2 else 'GND'}")

print("\nYou can now use this address in your main application.")
print("=" * 60)
