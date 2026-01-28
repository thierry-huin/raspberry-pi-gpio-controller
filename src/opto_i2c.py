#!/usr/bin/env python3
"""
Raspberry Pi I2C Relay Controller - 16 Camera Attenuation Control
Controls 96 relays via 6x MCP23017 I2C expanders for camera microphone attenuation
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
    
    # I2C Configuration: 6x MCP23017 chips
    # Each MCP23017 has 16 GPIO pins (GPA0-GPA7, GPB0-GPB7)
    # Total: 6 chips × 16 pins = 96 GPIO for 96 relays
    
    # MCP23017 I2C addresses (configurable via A0, A1, A2 pins)
    MCP_ADDRESSES = [
        0x20,  # Chip 0: A2=0, A1=0, A0=0 - CAM 1-2 (16 cams, 2 mics, 3 relays = 32 relays)
        0x21,  # Chip 1: A2=0, A1=0, A0=1 - CAM 3-5 (partial)
        0x22,  # Chip 2: A2=0, A1=1, A0=0 - CAM 5-8
        0x23,  # Chip 3: A2=0, A1=1, A0=1 - CAM 9-10
        0x24,  # Chip 4: A2=1, A1=0, A0=0 - CAM 11-13
        0x25,  # Chip 5: A2=1, A1=0, A0=1 - CAM 14-16
    ]
    
    # Camera configuration: 16 cameras, each with 2 microphones, each microphone has 3 relay control pins
    # Total: 96 relays controlled via I2C expanders (3 relays per microphone per camera)
    # Format: 'camera': {'mic': [(chip_index, pin_number), ...]}
    CAMERAS = {}
    
    # Build camera configuration dynamically
    # Each camera needs 6 relays (2 mics × 3 relays each)
    # Distribute across 6 MCP23017 chips (16 pins each)
    
    def __init__(self, root):
        global I2C_AVAILABLE
        
        self.root = root
        self.root.title("Control de Relés I2C - 16 Cámaras Sony")
        self.root.geometry("900x550")
        self.root.resizable(True, True)
        
        # Configuration file path
        self.config_file = os.path.expanduser("~/camera_names_config.json")
        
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
        self.mike_states = {}
        for cam_name, mikes in self.CAMERAS.items():
            for mike_name in mikes.keys():
                self.mike_states[(cam_name, mike_name)] = '60dB'
        
        # Store UI elements: {(camera_name, mike_name): {'buttons': {level: Button}}}
        self.mike_ui = {}
        
        # Current camera being displayed
        self.current_camera_index = 0
        self.camera_names = list(self.CAMERAS.keys())
        
        # Store pin objects for I2C control
        self.pin_objects = {}
        
        # Initialize all relay pins
        if I2C_AVAILABLE and self.mcp_chips:
            self._initialize_all_relays()
        
        self.create_widgets()
    
    def _build_camera_mapping(self):
        """Build the camera to I2C pin mapping dynamically"""
        pin_counter = 0  # Track absolute pin number (0-95)
        
        for cam_num in range(1, 17):  # 16 cameras
            cam_name = f'CAM {cam_num}'
            self.CAMERAS[cam_name] = {}
            
            for mic_num in range(1, 3):  # 2 microphones per camera
                mic_name = f'MIKE {mic_num}'
                pins = []
                
                for relay_num in range(3):  # 3 relays per microphone
                    chip_index = pin_counter // 16  # Which MCP23017 chip (0-5)
                    pin_in_chip = pin_counter % 16  # Which pin in that chip (0-15)
                    pins.append((chip_index, pin_in_chip))
                    pin_counter += 1
                
                self.CAMERAS[cam_name][mic_name] = pins
    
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
    
    def get_camera_display_name(self, camera_key):
        """Get the display name for a camera (custom or default)"""
        return self.camera_custom_names.get(camera_key, camera_key)
    
    def edit_camera_name(self):
        """Open dialog to edit current camera name"""
        camera_key = self.camera_names[self.current_camera_index]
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
                # Update display
                self.camera_title_label.config(text=new_name.strip())
                messagebox.showinfo("Éxito", f"Nombre actualizado: {new_name.strip()}")
    
    def _initialize_all_relays(self):
        """Initialize all relay control pins via I2C with 60dB state (all relays ON)"""
        initialized_count = 0
        try:
            for cam_name, mikes in self.CAMERAS.items():
                for mike_name, pins in mikes.items():
                    for chip_idx, pin_num in pins:
                        if chip_idx < len(self.mcp_chips) and self.mcp_chips[chip_idx] is not None:
                            # Get the pin object from MCP23017
                            chip = self.mcp_chips[chip_idx]
                            pin = chip.get_pin(pin_num)
                            pin.direction = digitalio.Direction.OUTPUT
                            pin.value = True  # Start with 60dB (all relays ON)
                            
                            # Store pin object for later use
                            key = (chip_idx, pin_num)
                            self.pin_objects[key] = pin
                            initialized_count += 1
            
            print(f"{initialized_count} relays initialized to 60dB state (HIGH)")
        except Exception as e:
            print(f"Error initializing relays: {e}")
    
    # Attenuation presets: each position defines the relay state (ON/OFF) for the 3 relays
    ATTENUATION_PRESETS = {
        '60 dB': [True, True, True],   # All relays ON
        '50 dB': [True, True, False],  # Relays 1,2 ON, 3 OFF
        '40 dB': [True, False, True],  # Relays 1,3 ON, 2 OFF
        '30 dB': [True, False, False], # Relay 1 ON, 2,3 OFF
        '20 dB': [False, True, True]   # Relays 2,3 ON, 1 OFF
    }
    
    def create_widgets(self):
        """Create the GUI widgets for 16 camera control"""
        
        # Configure root background
        self.root.configure(bg='#808080')
        
        # Top navigation frame
        nav_frame = tk.Frame(self.root, bg='#808080', height=80)
        nav_frame.pack(fill=tk.X, padx=20, pady=(10, 0))
        nav_frame.pack_propagate(False)
        
        # Camera navigation buttons
        prev_frame = tk.Frame(nav_frame, relief=tk.RAISED, bd=3, bg='light grey')
        prev_frame.pack(side=tk.LEFT, padx=5)
        prev_btn = tk.Label(
            prev_frame,
            text="◀ Anterior",
            font=("Arial", 12, "bold"),
            bg='light grey',
            fg='black',
            cursor='hand2',
            padx=10,
            pady=5
        )
        prev_btn.pack()
        prev_btn.bind('<Button-1>', lambda e: self.previous_camera())
        prev_frame.bind('<Button-1>', lambda e: self.previous_camera())
        prev_frame.config(cursor='hand2')
        
        # Camera title and counter in center
        title_container = tk.Frame(nav_frame, bg='#808080')
        title_container.pack(side=tk.LEFT, expand=True)
        
        self.camera_title_label = tk.Label(
            title_container,
            text="",
            font=("Arial", 32, "bold"),
            bg='#808080',
            fg='white'
        )
        self.camera_title_label.pack()
        
        self.camera_counter_label = tk.Label(
            title_container,
            text="",
            font=("Arial", 12),
            bg='#808080',
            fg='light grey'
        )
        self.camera_counter_label.pack()
        
        # Next button
        next_frame = tk.Frame(nav_frame, relief=tk.RAISED, bd=3, bg='light grey')
        next_frame.pack(side=tk.RIGHT, padx=5)
        next_btn = tk.Label(
            next_frame,
            text="Siguiente ▶",
            font=("Arial", 12, "bold"),
            bg='light grey',
            fg='black',
            cursor='hand2',
            padx=10,
            pady=5
        )
        next_btn.pack()
        next_btn.bind('<Button-1>', lambda e: self.next_camera())
        next_frame.bind('<Button-1>', lambda e: self.next_camera())
        next_frame.config(cursor='hand2')
        
        # Main content frame
        self.content_frame = tk.Frame(self.root, bg='#808080')
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Bottom control buttons
        button_frame = tk.Frame(self.root, bg='#808080')
        button_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=20, pady=(0, 10))
        
        # Status indicator on the left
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
            button_frame,
            text=status_text,
            font=("Arial", 10),
            bg='#808080',
            fg=status_color
        )
        status_label.pack(side=tk.LEFT, padx=5)
        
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
        
        # Edit camera name button
        edit_frame = tk.Frame(button_frame, relief=tk.RAISED, bd=3, bg='light grey')
        edit_frame.pack(side=tk.RIGHT, padx=5)
        edit_btn = tk.Label(
            edit_frame,
            text="✏️ Editar Nombre",
            font=("Arial", 11, "bold"),
            bg='light grey',
            fg='black',
            cursor='hand2',
            padx=15,
            pady=5
        )
        edit_btn.pack()
        edit_btn.bind('<Button-1>', lambda e: self.edit_camera_name())
        edit_frame.bind('<Button-1>', lambda e: self.edit_camera_name())
        edit_frame.config(cursor='hand2')
        
        reset_frame = tk.Frame(button_frame, relief=tk.RAISED, bd=3, bg='light grey')
        reset_frame.pack(side=tk.RIGHT, padx=5)
        reset_btn = tk.Label(
            reset_frame,
            text="Reset (60 dB)",
            font=("Arial", 11, "bold"),
            bg='light grey',
            fg='black',
            cursor='hand2',
            padx=15,
            pady=5
        )
        reset_btn.pack()
        reset_btn.bind('<Button-1>', lambda e: self.reset_all())
        reset_frame.bind('<Button-1>', lambda e: self.reset_all())
        reset_frame.config(cursor='hand2')
        
        # Display the first camera
        self.display_current_camera()
    
    def previous_camera(self):
        """Navigate to the previous camera"""
        self.current_camera_index = (self.current_camera_index - 1) % len(self.camera_names)
        self.display_current_camera()
    
    def next_camera(self):
        """Navigate to the next camera"""
        self.current_camera_index = (self.current_camera_index + 1) % len(self.camera_names)
        self.display_current_camera()
    
    def display_current_camera(self):
        """Display the current camera's controls"""
        # Clear existing content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        camera_name = self.camera_names[self.current_camera_index]
        
        # Clear UI references for this camera
        for mike_name in self.CAMERAS[camera_name].keys():
            key = (camera_name, mike_name)
            if key in self.mike_ui:
                del self.mike_ui[key]
        
        # Update title and counter
        display_name = self.get_camera_display_name(camera_name)
        self.camera_title_label.config(text=display_name)
        self.camera_counter_label.config(
            text=f"Cámara {self.current_camera_index + 1} de {len(self.camera_names)}"
        )
        
        # Create microphone controls for current camera
        mike_names = list(self.CAMERAS[camera_name].keys())
        
        for i, mike_name in enumerate(mike_names):
            # Frame for this microphone row
            mike_frame = tk.Frame(self.content_frame, bg='#808080')
            mike_frame.pack(fill=tk.X, pady=15)
            
            # Microphone label on the left
            label = tk.Label(
                mike_frame,
                text=mike_name,
                font=("Arial", 24, "bold"),
                bg='#808080',
                fg='black',
                width=10,
                anchor='w'
            )
            label.pack(side=tk.LEFT, padx=(0, 20))
            
            # Button container
            button_container = tk.Frame(mike_frame, bg='#808080')
            button_container.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            # Create attenuation buttons
            buttons = {}
            attenuation_levels = ['60dB', '50dB', '40dB', '30dB', '20dB']
            
            for level in attenuation_levels:
                # Check if this is the current level
                current_level = self.mike_states[(camera_name, mike_name)]
                is_active = (level == current_level)
                
                # Create a frame to simulate a button with border
                btn_frame = tk.Frame(
                    button_container,
                    relief=tk.RAISED,
                    bd=3,
                    bg='cyan' if is_active else 'light grey'
                )
                btn_frame.pack(side=tk.LEFT, padx=8)
                
                # Use Label instead of Button for better color control on macOS
                btn = tk.Label(
                    btn_frame,
                    text=level,
                    font=("Arial", 24, "bold"),
                    width=6,
                    height=2,
                    bg='cyan' if is_active else 'light grey',
                    fg='black',
                    cursor='hand2'
                )
                btn.pack(fill=tk.BOTH, expand=True)
                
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
        
        # Force UI update for all microphones after all buttons are created
        self.root.update_idletasks()
        for mike_name in mike_names:
            self.update_microphone_ui(camera_name, mike_name)
    
    def set_microphone_attenuation(self, camera_name, mike_name, level, update_ui=True):
        """Set the attenuation level for a microphone by configuring its 3 relay control pins via I2C"""
        # Normalize level format
        level_normalized = level.replace(' ', '')
        
        # Find matching preset
        preset_key = None
        for key in self.ATTENUATION_PRESETS.keys():
            if key.replace(' ', '') == level_normalized:
                preset_key = key
                break
        
        if preset_key is None:
            return
        
        pins = self.CAMERAS[camera_name][mike_name]
        pin_states = self.ATTENUATION_PRESETS[preset_key]
        
        # Set relay control pins via I2C expanders
        if I2C_AVAILABLE and self.mcp_chips:
            try:
                for (chip_idx, pin_num), state in zip(pins, pin_states):
                    key = (chip_idx, pin_num)
                    if key in self.pin_objects:
                        self.pin_objects[key].value = state
            except Exception as e:
                messagebox.showerror("Error", f"Error al controlar relés I2C de {camera_name} {mike_name}: {e}")
                return
        
        # Always update state
        self.mike_states[(camera_name, mike_name)] = level_normalized
        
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
        
        # Update button colors - highlight the active level with cyan
        for level, btn_dict in ui['buttons'].items():
            label = btn_dict['label']
            frame = btn_dict['frame']
            
            if level == current_level:
                label.config(bg='cyan', fg='black')
                frame.config(bg='cyan', relief=tk.SUNKEN)
            else:
                label.config(bg='light grey', fg='black')
                frame.config(bg='light grey', relief=tk.RAISED)
        
        # Force redraw
        for btn_dict in ui['buttons'].values():
            btn_dict['label'].update()
            btn_dict['frame'].update()
    
    def reset_all(self):
        """Reset all microphones to 60 dB attenuation (all relays ON)"""
        # Update state and I2C for all cameras
        for camera_name, mikes in self.CAMERAS.items():
            for mike_name in mikes.keys():
                self.set_microphone_attenuation(camera_name, mike_name, '60dB', update_ui=False)
        
        # Now update UI for the currently visible camera
        current_camera = self.camera_names[self.current_camera_index]
        for mike_name in self.CAMERAS[current_camera].keys():
            if (current_camera, mike_name) in self.mike_ui:
                self.update_microphone_ui(current_camera, mike_name)
        
        # Force GUI update
        self.root.update_idletasks()
        self.root.update()
        
        messagebox.showinfo("Reset", "Todos los 96 relés han sido configurados a 60 dB (relés activados)")
    
    def quit_application(self):
        """Clean up and quit the application"""
        if messagebox.askokcancel("Salir", "¿Está seguro que desea salir?"):
            self.cleanup()
            self.root.destroy()
    
    def cleanup(self):
        """Clean up I2C resources and turn off all relays"""
        if I2C_AVAILABLE and self.pin_objects:
            try:
                # Turn off all relays before cleanup
                for pin_obj in self.pin_objects.values():
                    pin_obj.value = False
                print("I2C relay controller cleanup completed - all 96 relays OFF")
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
