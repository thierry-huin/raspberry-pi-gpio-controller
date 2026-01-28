# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

This is a Python-based Raspberry Pi GPIO controller with a Tkinter GUI. It allows users to control GPIO output pins individually or collectively. The application runs in two modes:
- **Production mode**: On a Raspberry Pi with RPi.GPIO access (requires sudo)
- **Demo mode**: On any system without GPIO hardware (for development/testing)

The interface is in Spanish ("Control de GPIO - Raspberry Pi").

## Essential Commands

### Running the Application

**On Raspberry Pi (production):**
```bash
sudo python3 src/gpio_controller.py
```

**Development/Demo mode (any system):**
```bash
python3 src/gpio_controller.py
```

### Installation

```bash
pip3 install -r requirements.txt
```

### Testing

There are currently no automated tests. The `tests/` directory exists but is empty. When adding tests, consider:
- Mocking RPi.GPIO for testing on non-Raspberry Pi systems
- Testing both GPIO_AVAILABLE=True and GPIO_AVAILABLE=False code paths
- Testing UI state management without requiring X11/display

## Architecture

### Single-File Application

The entire application lives in `src/gpio_controller.py` (~244 lines). It follows a single-class architecture pattern:

**Main Class: `GPIOControllerApp`**
- Manages 26 GPIO pins (BCM numbering): `[2, 3, 4, 17, 27, 22, 10, 9, 11, 5, 6, 13, 19, 26, 14, 15, 18, 23, 24, 25, 8, 7, 12, 16, 20, 21]`
- Initializes GPIO mode as `GPIO.BCM` when hardware is available
- Stores pin state in `self.pin_states` dict with structure: `{pin_number: {'state': bool, 'status_label': ttk.Label, 'toggle_btn': ttk.Button}}`

### Key Design Patterns

**Graceful Degradation:**
The application detects GPIO availability at startup:
```python
try:
    import RPi.GPIO as GPIO
    GPIO_AVAILABLE = True
except (ImportError, RuntimeError):
    GPIO_AVAILABLE = False
```

All GPIO operations are wrapped in `if GPIO_AVAILABLE:` checks, allowing the UI to function without hardware.

**Resource Management:**
- `GPIO.cleanup()` is called in the `cleanup()` method
- Window close event is bound to `quit_application()` which calls `cleanup()`
- All GPIO pins are initialized as `GPIO.OUT` with `GPIO.LOW` state on startup

**UI State Synchronization:**
- Each pin has a visual state (label color/text + button text)
- State changes via `toggle_pin()` update both hardware (if available) and UI via `update_pin_ui()`
- Color coding: Green="ON", Red="OFF"

### Dependencies

**Python Standard Library:**
- `tkinter` / `tkinter.ttk`: GUI framework (should be bundled with Python)
- `sys`: System-specific parameters

**External Dependencies:**
- `RPi.GPIO>=0.7.1`: Raspberry Pi GPIO library (optional for demo mode)

## Important Constraints

### Hardware Limitations
The README.md emphasizes these safety rules:
- GPIO pins support maximum 16mA per pin
- Never connect GPIO pins directly to 5V (will damage the Pi)
- Always use appropriate resistors (220-330Ω) with LEDs
- Must run with `sudo` for GPIO access on Raspberry Pi

### Code Considerations

**When modifying GPIO operations:**
- Always maintain the `if GPIO_AVAILABLE:` guard pattern
- Wrap GPIO calls in try/except blocks with user-friendly error messages
- Ensure `GPIO.cleanup()` is called on exit
- Pin numbering uses BCM mode, not BOARD mode

**When modifying the UI:**
- Interface text should remain in Spanish (project convention)
- Maintain the color-coding scheme (green=ON, red=OFF)
- The scrollable canvas pattern is used because 26 pins don't fit on typical screens
- Status updates use `messagebox` for user confirmation (e.g., reset operations)

**State Management:**
- `pin_states` dict is the single source of truth for pin states
- UI updates should always go through `update_pin_ui()` to maintain consistency
- Bulk operations (`all_pins_on`, `all_pins_off`) iterate over `GPIO_PINS` and call `toggle_pin()`

## Development Notes

### Adding New Features

**For new GPIO-dependent features:**
1. Check `GPIO_AVAILABLE` before any GPIO operations
2. Provide visual feedback for demo mode users
3. Add error handling with Spanish error messages via `messagebox.showerror()`

**For UI enhancements:**
1. Use `ttk` widgets for consistent theming
2. Maintain the existing layout pattern (scrollable main area, fixed button bar at bottom)
3. Keep Spanish language for all UI text

### No Build System

This project has no build system, bundler, or package configuration beyond `requirements.txt`. It's designed to be run directly as a Python script.

### Project History

Created with assistance from Warp AI Agent (noted in README.md).
