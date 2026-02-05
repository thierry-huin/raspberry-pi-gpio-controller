#!/usr/bin/env python3
"""
Raspberry Pi I2C Relay Controller - 16 Camera Attenuation Control
Controls 96 relays via 8x MCP23017 I2C expanders for camera microphone attenuation
Architecture: 16 relay modules (8-relay each), 1 module per camera, 2 modules per MCP23017
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sys
import json
import os

# Try to import MCP23017 library
try:
    from adafruit_mcp230xx.mcp23017 import MCP23017
    import board
    import busio
    import digitalio
    I2C_AVAILABLE = True
except (ImportError, RuntimeError, NotImplementedError) as e:
    I2C_AVAILABLE = False
    print(f"Warning: MCP23017/I2C not available. Running in demo mode. Error: {e}")


class I2CRelayControllerApp:
    """Main application class for I2C relay controller with 16 camera/microphone attenuation presets"""
    
    # I2C Configuration: 8x MCP23017 chips
    # Each MCP23017 has 16 GPIO pins (GPA0-GPA7, GPB0-GPB7)
    # Total: 8 chips × 16 pins = 128 GPIO available (96 used for relays)
    
    # Hardware Architecture:
    # - 16 cameras with 16 relay modules (1 module per camera)
    # - Each module has 8 relays: 6 used (2 mics × 3 relays), 2 unused
    # - Each MCP23017 controls 2 relay modules (2 cameras)
    # - Pins 0-7: Camera N, Mic 1 (pins 0-2), Mic 2 (pins 3-5), unused (pins 6-7)
    # - Pins 8-15: Camera N+1, Mic 1 (pins 8-10), Mic 2 (pins 11-13), unused (pins 14-15)
    
    # MCP23017 I2C addresses (configurable via A0, A1, A2 pins)
    MCP_ADDRESSES = [
        0x20,  # Chip 0: CAM 1-2
        0x21,  # Chip 1: CAM 3-4
        0x22,  # Chip 2: CAM 5-6
        0x23,  # Chip 3: CAM 7-8
        0x24,  # Chip 4: CAM 9-10
        0x25,  # Chip 5: CAM 11-12
        0x26,  # Chip 6: CAM 13-14
        0x27,  # Chip 7: CAM 15-16
    ]
    
    # Camera configuration: 16 cameras, each with 2 microphones, each microphone has 3 relay control pins
    # Total: 96 relays controlled via I2C expanders (3 relays per microphone per camera)
    # Format: 'camera': {'mic': [(chip_index, pin_number), ...]}
    CAMERAS = {}
    
    # Build camera configuration dynamically
    # Each camera needs 6 relays (2 mics × 3 relays each) + 2 unused
    # Each camera occupies 8 consecutive pins on an MCP23017
    # 2 cameras per MCP23017 chip
    
    def __init__(self, root):
        global I2C_AVAILABLE
        
        self.root = root
        self.root.title("Control de Relés I2C - 16 Cámaras Sony (8 MCP23017)")
        self.root.geometry("1920x1080")
        self.root.resizable(True, True)
        
        # Configuration file paths
        self.config_file = os.path.expanduser("~/camera_names_config.json")
        self.states_file = os.path.expanduser("~/camera_states_config.json")
        
        # Build camera/pin mapping
        self._build_camera_mapping()
        
        # Load custom camera names
        self.camera_custom_names = self._load_camera_names()
        
        # Initialize I2C expanders
        self.mcp_chips = []
        self.detected_addresses = []
        if I2C_AVAILABLE:
            try:
                # Initialize I2C bus
                self.i2c = busio.I2C(board.SCL, board.SDA)
                
                # Scan for available MCP23017 chips
                while not self.i2c.try_lock():
                    pass
                devices = self.i2c.scan()
                self.i2c.unlock()
                
                print(f"I2C devices found: {[hex(d) for d in devices]}")
                
                # Initialize each detected MCP23017 chip
                for addr in self.MCP_ADDRESSES:
                    if addr in devices:
                        try:
                            chip = MCP23017(self.i2c, address=addr)
                            self.mcp_chips.append(chip)
                            self.detected_addresses.append(addr)
                            print(f"✓ Initialized MCP23017 at address 0x{addr:02X}")
                        except Exception as e:
                            print(f"✗ Failed to initialize MCP23017 at 0x{addr:02X}: {e}")
                    else:
                        self.mcp_chips.append(None)  # Keep index aligned
                        print(f"- No MCP23017 at address 0x{addr:02X}")
                
                if not self.detected_addresses:
                    print("No MCP23017 chips detected. Running in demo mode.")
                    I2C_AVAILABLE = False
                else:
                    print(f"Successfully initialized {len(self.detected_addresses)} MCP23017 chip(s)")
                    
            except Exception as e:
                print(f"Error initializing I2C: {e}")
                I2C_AVAILABLE = False
        
        # Store microphone states: {(camera_name, mike_name): current_attenuation_level}
        # Load saved states or initialize with default 60dB
        saved_states = self._load_microphone_states()
        self.mike_states = {}
        for cam_name, mikes in self.CAMERAS.items():
            for mike_name in mikes.keys():
                key = (cam_name, mike_name)
                # Use saved state if available, otherwise default to 60dB
                self.mike_states[key] = saved_states.get(key, '60dB')
        
        # Store UI elements: {(camera_name, mike_name): {'buttons': {level: Button}}}
        self.mike_ui = {}
        
        # Camera names list
        self.camera_names = list(self.CAMERAS.keys())
        
        # Store pin objects for I2C control
        self.pin_objects = {}
        
        # Initialize all relay pins
        if I2C_AVAILABLE and self.mcp_chips:
            self._initialize_all_relays()
        
        # Track if states were loaded from file
        self.states_loaded_from_file = len(saved_states) > 0
        
        self.create_widgets()
    
    def _build_camera_mapping(self):
        """Build the camera to I2C pin mapping dynamically
        
        Architecture:
        - Each camera uses 4 pins: 3 for attenuation (shared) + 1 selector
        - Odd cameras (1,3,5...): pins 0-2 (attenuation) + pin 3 (selector)
        - Even cameras (2,4,6...): pins 8-10 (attenuation) + pin 11 (selector)
        - Selector ON = Mic 1, Selector OFF = Mic 2
        - 2 cameras per MCP23017 chip
        """
        for cam_num in range(1, 17):  # 16 cameras
            cam_name = f'CAM {cam_num}'
            self.CAMERAS[cam_name] = {}
            
            # Determine which chip for this camera
            # Camera 1,2 → Chip 0; Camera 3,4 → Chip 1; etc.
            chip_index = (cam_num - 1) // 2
            
            # Determine if this is the first (pins 0-3) or second (pins 8-11) camera on the chip
            is_second_camera = (cam_num - 1) % 2 == 1
            base_pin = 8 if is_second_camera else 0
            
            # Both mics share the same attenuation pins (0-2 or 8-10)
            # The selector pin (3 or 11) determines which mic is active
            attenuation_pins = [
                (chip_index, base_pin + 0),
                (chip_index, base_pin + 1),
                (chip_index, base_pin + 2)
            ]
            selector_pin = (chip_index, base_pin + 3)
            
            # Store pins for both mics (same attenuation pins, different selector state)
            self.CAMERAS[cam_name]['Mic 1'] = {
                'attenuation': attenuation_pins,
                'selector': selector_pin,
                'selector_state': True  # ON for Mic 1
            }
            
            self.CAMERAS[cam_name]['Mic 2'] = {
                'attenuation': attenuation_pins,
                'selector': selector_pin,
                'selector_state': False  # OFF for Mic 2
            }
    
    def _load_camera_names(self):
        """Load custom camera names from configuration file"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # Initialize with default names
                return {f'CAM {i}': f'CAM {i}' for i in range(1, 17)}
        except Exception as e:
            print(f"Error loading camera names: {e}")
            return {f'CAM {i}': f'CAM {i}' for i in range(1, 17)}
    
    def _save_camera_names(self):
        """Save custom camera names to configuration file"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.camera_custom_names, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar nombres: {e}")
            return False
    
    def _load_microphone_states(self):
        """Load microphone attenuation states from configuration file"""
        try:
            if os.path.exists(self.states_file):
                with open(self.states_file, 'r', encoding='utf-8') as f:
                    saved_states = json.load(f)
                    # Convert string keys back to tuples
                    return {tuple(key.split('|')): value for key, value in saved_states.items()}
            else:
                # Return empty dict if no saved states
                return {}
        except Exception as e:
            print(f"Error loading microphone states: {e}")
            return {}
    
    def _save_microphone_states(self):
        """Save microphone attenuation states to configuration file"""
        try:
            # Convert tuple keys to strings for JSON serialization
            states_to_save = {f"{cam}|{mike}": level for (cam, mike), level in self.mike_states.items()}
            with open(self.states_file, 'w', encoding='utf-8') as f:
                json.dump(states_to_save, f, indent=2, ensure_ascii=False)
            print(f"✓ States saved to {self.states_file}")
            return True
        except Exception as e:
            print(f"✗ Error saving microphone states: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def get_camera_display_name(self, camera_key):
        """Get the display name for a camera (custom or default)"""
        return self.camera_custom_names.get(camera_key, camera_key)
    
    def edit_camera_name_inline(self, camera_key, label_widget):
        """Open dialog to edit camera name inline"""
        current_name = self.get_camera_display_name(camera_key)
        
        new_name = simpledialog.askstring(
            "Editar Nombre de Cámara",
            f"Ingrese el nuevo nombre para {camera_key}:",
            initialvalue=current_name,
            parent=self.root
        )
        
        if new_name and new_name.strip():
            self.camera_custom_names[camera_key] = new_name.strip()
            if self._save_camera_names():
                # Update the label widget directly
                label_widget.config(text=new_name.strip())
                messagebox.showinfo("Éxito", f"Nombre actualizado: {new_name.strip()}")
    
    def _initialize_all_relays(self):
        """Initialize all relay control pins via I2C and apply saved states"""
        initialized_count = 0
        initialized_pins = set()  # Track which pins we've already initialized
        
        try:
            # First pass: Initialize all pins as outputs and store pin objects
            for cam_name, mikes in self.CAMERAS.items():
                for mike_name, mike_config in mikes.items():
                    # Initialize attenuation pins
                    for chip_idx, pin_num in mike_config['attenuation']:
                        key = (chip_idx, pin_num)
                        if key not in initialized_pins:
                            if chip_idx < len(self.mcp_chips) and self.mcp_chips[chip_idx] is not None:
                                chip = self.mcp_chips[chip_idx]
                                pin = chip.get_pin(pin_num)
                                pin.direction = digitalio.Direction.OUTPUT
                                self.pin_objects[key] = pin
                                initialized_pins.add(key)
                                initialized_count += 1
                    
                    # Initialize selector pin
                    chip_idx, pin_num = mike_config['selector']
                    key = (chip_idx, pin_num)
                    if key not in initialized_pins:
                        if chip_idx < len(self.mcp_chips) and self.mcp_chips[chip_idx] is not None:
                            chip = self.mcp_chips[chip_idx]
                            pin = chip.get_pin(pin_num)
                            pin.direction = digitalio.Direction.OUTPUT
                            self.pin_objects[key] = pin
                            initialized_pins.add(key)
                            initialized_count += 1
            
            print(f"{initialized_count} relay pins initialized")
            
            # Second pass: Apply saved states to all microphones
            # Group by camera to handle selector switching properly
            self._restore_all_saved_states()
            
            print(f"Saved states restored for all microphones")
        except Exception as e:
            print(f"Error initializing relays: {e}")
            import traceback
            traceback.print_exc()
    
    def _restore_all_saved_states(self):
        """Restore saved states for all microphones, handling selector switching correctly"""
        if not I2C_AVAILABLE or not self.pin_objects:
            return
        
        # For each camera, we need to:
        # 1. Set selector ON, apply Mic 1 attenuation
        # 2. Set selector OFF, apply Mic 2 attenuation
        
        for cam_name in self.CAMERAS.keys():
            mic1_config = self.CAMERAS[cam_name]['Mic 1']
            mic2_config = self.CAMERAS[cam_name]['Mic 2']
            
            # Get saved levels
            mic1_level = self.mike_states.get((cam_name, 'Mic 1'), '60dB')
            mic2_level = self.mike_states.get((cam_name, 'Mic 2'), '60dB')
            
            selector_key = mic1_config['selector']
            
            try:
                # Step 1: Set selector ON (Mic 1) and apply Mic 1 attenuation
                if selector_key in self.pin_objects:
                    self.pin_objects[selector_key].value = True  # Selector ON = Mic 1
                self._apply_attenuation_pins(mic1_config['attenuation'], mic1_level)
                
                # Step 2: Set selector OFF (Mic 2) and apply Mic 2 attenuation
                if selector_key in self.pin_objects:
                    self.pin_objects[selector_key].value = False  # Selector OFF = Mic 2
                self._apply_attenuation_pins(mic2_config['attenuation'], mic2_level)
                
                print(f"{cam_name}: Mic 1={mic1_level}, Mic 2={mic2_level}")
            except Exception as e:
                print(f"Error restoring state for {cam_name}: {e}")
    
    def _apply_attenuation_pins(self, attenuation_pins, level):
        """Apply attenuation level to the specified pins"""
        # Normalize level format
        level_normalized = level.replace(' ', '')
        
        # Find matching preset
        preset_key = None
        for key in self.ATTENUATION_PRESETS.keys():
            if key.replace(' ', '') == level_normalized:
                preset_key = key
                break
        
        if preset_key is None:
            return False
        
        pin_states = self.ATTENUATION_PRESETS[preset_key]
        
        try:
            for (chip_idx, pin_num), state in zip(attenuation_pins, pin_states):
                key = (chip_idx, pin_num)
                if key in self.pin_objects:
                    self.pin_objects[key].value = state
            return True
        except Exception as e:
            print(f"Error applying attenuation: {e}")
            return False
    
    # Attenuation presets: each position defines the relay state (ON/OFF) for the 3 relays
    ATTENUATION_PRESETS = {
        '60 dB': [True, True, True],   # All relays ON
        '50 dB': [True, True, False],  # Relays 1,2 ON, 3 OFF
        '40 dB': [True, False, True],  # Relays 1,3 ON, 2 OFF
        '30 dB': [True, False, False], # Relay 1 ON, 2,3 OFF
        '20 dB': [False, True, True]   # Relays 2,3 ON, 1 OFF
    }
    
    def _apply_attenuation_hardware(self, camera_name, mike_name, level):
        """Apply attenuation level to hardware only (no UI update, no state save)
        
        This method sets the selector pin and then applies the attenuation.
        """
        if not I2C_AVAILABLE or not self.pin_objects:
            return True  # Return True in demo mode
        
        mike_config = self.CAMERAS[camera_name][mike_name]
        selector_key = mike_config['selector']
        selector_state = mike_config['selector_state']
        
        try:
            # Set selector pin to select this microphone
            if selector_key in self.pin_objects:
                self.pin_objects[selector_key].value = selector_state
            
            # Apply attenuation to the shared pins
            return self._apply_attenuation_pins(mike_config['attenuation'], level)
        except Exception as e:
            print(f"Error applying attenuation to hardware: {e}")
            return False
    
    def create_widgets(self):
        """Create the GUI widgets for 16 camera control - single page grid view"""
        
        # Configure root background
        self.root.configure(bg='#808080')
        
        # Top title frame
        title_frame = tk.Frame(self.root, bg='#808080', height=60)
        title_frame.pack(fill=tk.X, padx=20, pady=(10, 0))
        title_frame.pack_propagate(False)
        
        # Main title
        title_label = tk.Label(
            title_frame,
            text="Control de Ganancias - 16 Cámaras Sony",
            font=("Arial", 24, "bold"),
            bg='#808080',
            fg='white'
        )
        title_label.pack(expand=True)
        
        # Main content frame with scrollbar
        main_container = tk.Frame(self.root, bg='#808080')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Create canvas and scrollbar for scrolling
        canvas = tk.Canvas(main_container, bg='#808080', highlightthickness=0)
        scrollbar = tk.Scrollbar(main_container, orient="vertical", command=canvas.yview)
        self.content_frame = tk.Frame(canvas, bg='#808080')
        
        self.content_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.content_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bottom control buttons
        button_frame = tk.Frame(self.root, bg='#808080')
        button_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=20, pady=(0, 10))
        
        # Left side container for version and status
        left_status_container = tk.Frame(button_frame, bg='#808080')
        left_status_container.pack(side=tk.LEFT, padx=5)
        
        # Version date label (small, green, above status)
        version_label = tk.Label(
            left_status_container,
            text="v2026.02.05 - 2 Mics - 8 MCP23017",
            font=("Arial", 8),
            bg='#808080',
            fg='#00FF00'
        )
        version_label.pack(anchor='w')
        
        # Status indicator
        chip_count = len(self.detected_addresses) if I2C_AVAILABLE else 0
        relay_count = len(self.pin_objects) if I2C_AVAILABLE else 0
        if I2C_AVAILABLE:
            addr_list = ", ".join([f"0x{a:02X}" for a in self.detected_addresses])
            status_text = f"I2C OK - {chip_count} chip(s) [{addr_list}] - {relay_count} relés"
            status_color = "#00FF00" if chip_count > 0 else "#FFA500"
        else:
            status_text = "Modo DEMO - Sin hardware I2C"
            status_color = "#FFA500"
        
        status_label = tk.Label(
            left_status_container,
            text=status_text,
            font=("Arial", 10),
            bg='#808080',
            fg=status_color
        )
        status_label.pack(anchor='w')
        
        # Control buttons on the right
        quit_frame = tk.Frame(button_frame, relief=tk.RAISED, bd=3, bg='light grey')
        quit_frame.pack(side=tk.RIGHT, padx=5)
        quit_btn = tk.Label(
            quit_frame,
            text="Salir",
            font=("Arial", 11, "bold"),
            bg='light grey',
            fg='black',
            cursor='hand2',
            padx=15,
            pady=5
        )
        quit_btn.pack()
        quit_btn.bind('<Button-1>', lambda e: self.quit_application())
        quit_frame.bind('<Button-1>', lambda e: self.quit_application())
        quit_frame.config(cursor='hand2')
        
        # Save states button
        save_frame = tk.Frame(button_frame, relief=tk.RAISED, bd=3, bg='light grey')
        save_frame.pack(side=tk.RIGHT, padx=5)
        save_btn = tk.Label(
            save_frame,
            text="💾 Guardar Estados",
            font=("Arial", 11, "bold"),
            bg='light grey',
            fg='black',
            cursor='hand2',
            padx=15,
            pady=5
        )
        save_btn.pack()
        save_btn.bind('<Button-1>', lambda e: self.manual_save_states())
        save_frame.bind('<Button-1>', lambda e: self.manual_save_states())
        save_frame.config(cursor='hand2')
        
        # All buttons for applying levels to all cameras (reversed order for display)
        for level in reversed(['60dB', '50dB', '40dB', '30dB', '20dB']):
            all_frame = tk.Frame(button_frame, relief=tk.RAISED, bd=3, bg='light grey')
            all_frame.pack(side=tk.RIGHT, padx=2)
            all_btn = tk.Label(
                all_frame,
                text=f"All {level}",
                font=("Arial", 10, "bold"),
                bg='light grey',
                fg='black',
                cursor='hand2',
                padx=10,
                pady=5
            )
            all_btn.pack()
            
            def make_all_handler(lvl=level):
                def handler(e):
                    self.set_all_to_level(lvl)
                    return "break"
                return handler
            
            all_btn.bind('<Button-1>', make_all_handler())
            all_frame.bind('<Button-1>', make_all_handler())
            all_frame.config(cursor='hand2')
        
        # Display all 16 cameras in a grid
        self.display_all_cameras()
        
        # Show notification if states were loaded from previous session
        if self.states_loaded_from_file:
            num_restored = sum(1 for key in self.mike_states.keys() if self.mike_states[key] != '60dB' and 'Mic 1' in key)
            self.root.after(500, lambda: messagebox.showinfo(
                "Estados Recuperados",
                f"Se han cargado los estados guardados de la sesión anterior.\n\nNúmero de cámaras con estado personalizado: {num_restored}"
            ))
    
    def display_all_cameras(self):
        """Display all 16 cameras in 2 columns of 8 - Both Mic 1 and Mic 2"""
        # Clear existing content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Clear all UI references
        self.mike_ui.clear()
        
        # Create two column containers
        left_column = tk.Frame(self.content_frame, bg='#808080')
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        right_column = tk.Frame(self.content_frame, bg='#808080')
        right_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # Create controls for all 16 cameras
        for cam_num, camera_name in enumerate(self.camera_names, 1):
            # Determine which column to use (cameras 1-8 in left, 9-16 in right)
            parent_frame = left_column if cam_num <= 8 else right_column
            # Frame for this camera row
            cam_frame = tk.Frame(parent_frame, bg='#606060', relief=tk.RAISED, bd=2)
            cam_frame.pack(fill=tk.X, pady=3, padx=3)
            
            # Camera name label on the left (editable on double-click)
            display_name = self.get_camera_display_name(camera_name)
            name_label = tk.Label(
                cam_frame,
                text=f"{display_name}",
                font=("Arial", 11, "bold"),
                bg='#606060',
                fg='white',
                width=10,
                anchor='w',
                cursor='hand2'
            )
            name_label.pack(side=tk.LEFT, padx=(5, 3))
            
            # Bind double-click to edit camera name
            def make_edit_handler(cam=camera_name, lbl=name_label):
                def handler(e):
                    self.edit_camera_name_inline(cam, lbl)
                return handler
            name_label.bind('<Double-Button-1>', make_edit_handler())
            
            # Container for both microphones
            mics_container = tk.Frame(cam_frame, bg='#606060')
            mics_container.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=3, pady=3)
            
            # Show both Mic 1 and Mic 2 controls
            for mike_name in ['Mic 1', 'Mic 2']:
                # Microphone sub-frame
                mike_frame = tk.Frame(mics_container, bg='#505050', relief=tk.GROOVE, bd=1)
                mike_frame.pack(side=tk.LEFT, padx=2, pady=1)
                
                # Mic label
                mic_label = tk.Label(
                    mike_frame,
                    text=mike_name[-1],  # Just show "1" or "2"
                    font=("Arial", 9, "bold"),
                    bg='#505050',
                    fg='#CCCCCC',
                    width=2
                )
                mic_label.pack(side=tk.LEFT, padx=(3, 2))
                
                buttons = {}
                attenuation_levels = ['60dB', '50dB', '40dB', '30dB', '20dB']
                
                for level in attenuation_levels:
                    # Check if this is the current level
                    current_level = self.mike_states[(camera_name, mike_name)]
                    is_active = (level == current_level)
                    
                    # Create a frame to simulate a button with border
                    btn_frame = tk.Frame(
                        mike_frame,
                        relief=tk.RAISED,
                        bd=1,
                        bg='blue' if is_active else 'light grey'
                    )
                    btn_frame.pack(side=tk.LEFT, padx=1)
                    
                    # Use Label instead of Button for better color control
                    btn = tk.Label(
                        btn_frame,
                        text=level.replace('dB', ''),  # Show just number
                        font=("Arial", 9, "bold"),
                        width=3,
                        bg='blue' if is_active else 'light grey',
                        fg='white' if is_active else 'black',
                        cursor='hand2',
                        padx=2,
                        pady=2
                    )
                    btn.pack()
                    
                    # Bind click event to both frame and label
                    def make_click_handler(cam=camera_name, mike=mike_name, lvl=level):
                        def handler(e):
                            self.set_microphone_attenuation(cam, mike, lvl)
                            return "break"
                        return handler
                    
                    btn.bind('<Button-1>', make_click_handler())
                    btn_frame.bind('<Button-1>', make_click_handler())
                    btn_frame.config(cursor='hand2')
                    
                    buttons[level] = {'label': btn, 'frame': btn_frame}
                
                # Store UI references
                self.mike_ui[(camera_name, mike_name)] = {
                    'buttons': buttons
                }
    
    def set_microphone_attenuation(self, camera_name, mike_name, level, update_ui=True):
        """Set the attenuation level for a microphone by configuring its 3 relay control pins via I2C"""
        # Normalize level format
        level_normalized = level.replace(' ', '')
        
        # Apply to hardware using the helper method (but always continue to save state)
        hardware_success = self._apply_attenuation_hardware(camera_name, mike_name, level_normalized)
        
        if not hardware_success:
            print(f"Warning: Failed to apply {level_normalized} to hardware for {camera_name} {mike_name}, but state will be saved")
        
        # Always update state (even if hardware fails)
        self.mike_states[(camera_name, mike_name)] = level_normalized
        
        # Always save states to file
        self._save_microphone_states()
        
        # Update UI if requested AND the camera is currently visible
        if update_ui and (camera_name, mike_name) in self.mike_ui:
            self.update_microphone_ui(camera_name, mike_name)
            self.root.update_idletasks()
            self.root.update()
    
    def update_microphone_ui(self, camera_name, mike_name):
        """Update the UI elements for a microphone based on its current attenuation level"""
        key = (camera_name, mike_name)
        if key not in self.mike_ui:
            return
        
        current_level = self.mike_states[key]
        ui = self.mike_ui[key]
        
        # Update button colors - highlight the active level with blue
        for level, btn_dict in ui['buttons'].items():
            label = btn_dict['label']
            frame = btn_dict['frame']
            
            if level == current_level:
                label.config(bg='blue', fg='white')
                frame.config(bg='blue', relief=tk.SUNKEN)
            else:
                label.config(bg='light grey', fg='black')
                frame.config(bg='light grey', relief=tk.RAISED)
        
        # Force redraw
        for btn_dict in ui['buttons'].values():
            btn_dict['label'].update()
            btn_dict['frame'].update()
    
    def manual_save_states(self, event=None):
        """Manually save current microphone states (also happens automatically on each change)"""
        print(f"manual_save_states called - saving {len(self.mike_states)} states")
        print(f"Current states: {self.mike_states}")
        
        success = self._save_microphone_states()
        print(f"Save result: {success}")
        
        if success:
            messagebox.showinfo(
                "Éxito",
                f"Estados guardados correctamente.\n\nArchivo: {self.states_file}\n\nLos estados se cargarán automáticamente al reiniciar la aplicación."
            )
        else:
            messagebox.showerror(
                "Error",
                "No se pudieron guardar los estados."
            )
        return "break"
    
    def set_all_to_level(self, level):
        """Set all microphones (Mic 1 and Mic 2) to the specified attenuation level"""
        # Update state and I2C for all cameras, both microphones
        for camera_name in self.CAMERAS.keys():
            for mike_name in ['Mic 1', 'Mic 2']:
                self.set_microphone_attenuation(camera_name, mike_name, level, update_ui=False)
        
        # Now update UI for all visible cameras and both microphones
        for camera_name in self.camera_names:
            for mike_name in ['Mic 1', 'Mic 2']:
                if (camera_name, mike_name) in self.mike_ui:
                    self.update_microphone_ui(camera_name, mike_name)
        
        # Force GUI update
        self.root.update_idletasks()
        self.root.update()
        
        messagebox.showinfo("Aplicado", f"Todas las cámaras (Mic 1 y Mic 2) han sido configuradas a {level}")
    
    def quit_application(self):
        """Clean up and quit the application"""
        if messagebox.askokcancel("Salir", "¿Está seguro que desea salir?"):
            # Save states before exiting
            print("Saving states before exit...")
            if self._save_microphone_states():
                print("✓ States saved successfully before exit")
            else:
                print("✗ Failed to save states before exit")
            
            self.cleanup()
            self.root.destroy()
    
    def cleanup(self):
        """Clean up I2C resources and turn off all relays"""
        if I2C_AVAILABLE and self.pin_objects:
            try:
                # Turn off all relays before cleanup
                for pin_obj in self.pin_objects.values():
                    pin_obj.value = False
                print("I2C relay controller cleanup completed - all relays OFF")
            except Exception as e:
                print(f"Error during I2C cleanup: {e}")


def main():
    """Main entry point"""
    try:
        root = tk.Tk()
    except tk.TclError as e:
        print("\n" + "="*60)
        print("ERROR: No se puede iniciar la interfaz gráfica")
        print("="*60)
        print(f"\nDetalle: {e}\n")
        print("Este error ocurre porque no hay un servidor de display (X11) disponible.")
        print("\nSoluciones posibles:\n")
        print("1. Si está conectado por SSH:")
        print("   - Reconecte usando: ssh -X usuario@raspberry")
        print("   - O instale VNC para acceso gráfico remoto\n")
        print("2. Si está en la Raspberry Pi directamente:")
        print("   - Asegúrese de estar en el entorno gráfico (escritorio)")
        print("   - Ejecute 'startx' si está en consola de texto\n")
        print("3. Para ejecutar sin interfaz gráfica:")
        print("   - Este programa requiere GUI y no puede ejecutarse en modo headless")
        print("="*60 + "\n")
        sys.exit(1)
    
    app = I2CRelayControllerApp(root)
    
    # Handle window close event
    root.protocol("WM_DELETE_WINDOW", app.quit_application)
    
    # Start the GUI event loop
    root.mainloop()


if __name__ == "__main__":
    main()
