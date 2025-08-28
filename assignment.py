# A simple Python class to represent a smartphone.
# This class demonstrates attributes, methods, and a constructor.

class Smartphone:
    """
    Represents a smartphone with basic attributes and functionality.
    """
    
    # Class-level attribute (shared by all instances)
    is_mobile_device = True

    # The constructor method initializes the object's attributes.
    def __init__(self, brand, model, storage_gb, color):
        """
        Initializes a new Smartphone object.

        Args:
            brand (str): The brand of the smartphone (e.g., "Google", "Apple").
            model (str): The specific model (e.g., "Pixel 7 Pro", "iPhone 14").
            storage_gb (int): The storage capacity in gigabytes (e.g., 128, 256).
            color (str): The physical color of the device.
        """
        # Instance attributes (unique to each object)
        self.brand = brand
        self.model = model
        self.storage_gb = storage_gb
        self.color = color
        self.is_on = False  # Initial state is off
        self.battery_level = 100 # Initial battery level is 100%

    # A method to turn the phone on or off.
    def power_toggle(self):
        """Toggles the power state of the smartphone."""
        self.is_on = not self.is_on
        if self.is_on:
            print(f"The {self.brand} {self.model} is now ON.")
        else:
            print(f"The {self.brand} {self.model} is now OFF.")

    # A method to display information about the phone.
    def get_info(self):
        """Prints the specifications of the smartphone."""
        power_status = "on" if self.is_on else "off"
        print("--- Smartphone Info ---")
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Storage: {self.storage_gb} GB")
        print(f"Color: {self.color}")
        print(f"Current State: {power_status.upper()}")
        print(f"Battery: {self.battery_level}%")
        print("-----------------------")

    # A method to simulate charging the battery.
    def charge_battery(self, duration_minutes):
        """
        Simulates charging the battery.

        Args:
            duration_minutes (int): The duration of charging in minutes.
        """
        charge_rate_per_minute = 1.5 # 1.5% charge per minute
        charge_amount = duration_minutes * charge_rate_per_minute
        self.battery_level = min(100, self.battery_level + charge_amount)
        print(f"Charging for {duration_minutes} minutes...")
        print(f"Battery is now at {self.battery_level:.1f}%")

# --- Inheritance to demonstrate Polymorphism ---
# A subclass that inherits from the Smartphone class.
class CameraSmartphone(Smartphone):
    """
    Represents a smartphone with advanced camera features.
    This demonstrates inheritance and polymorphism.
    """
    def __init__(self, brand, model, storage_gb, color, camera_megapixels):
        """
        Initializes a CameraSmartphone object, calling the parent constructor.
        
        Args:
            brand (str): The brand of the smartphone.
            model (str): The specific model.
            storage_gb (int): The storage capacity.
            color (str): The color of the device.
            camera_megapixels (int): The megapixels of the primary camera.
        """
        # Call the constructor of the parent class (Smartphone)
        super().__init__(brand, model, storage_gb, color)
        self.camera_megapixels = camera_megapixels

    # Polymorphism: Overriding a method from the parent class.
    # We redefine the get_info method to include camera details.
    def get_info(self):
        """
        Prints the specifications of the camera smartphone, including camera details.
        This overrides the get_info method from the parent class.
        """
        super().get_info()  # Call the parent's get_info to print basic info
        print(f"Camera: {self.camera_megapixels} MP")
        print("-----------------------")

    # A new method unique to the CameraSmartphone subclass.
    def take_photo(self):
        """Simulates taking a photo."""
        if self.is_on:
            print(f"Taking a high-resolution photo with the {self.camera_megapixels}MP camera!")
        else:
            print(f"Cannot take a photo. The {self.brand} {self.model} is off.")

# --- Creating instances (objects) of the classes ---

print("Creating two instances of the Smartphone class...")
print("-------------------------------------------------")
# Create the first smartphone object
my_pixel = Smartphone("Google", "Pixel 7 Pro", 128, "Obsidian")

# Create the second smartphone object
my_iphone = Smartphone("Apple", "iPhone 14", 256, "Midnight")

# Call methods on the objects
my_pixel.get_info()
my_iphone.power_toggle()
my_iphone.get_info()
my_iphone.charge_battery(30) # Charge for 30 minutes
my_iphone.get_info()

print("\nCreating an instance of the CameraSmartphone subclass...")
print("---------------------------------------------------------")
# Create an instance of the subclass
my_camera_phone = CameraSmartphone("Samsung", "Galaxy S23 Ultra", 512, "Phantom Black", 200)

# Calling the overridden get_info method (polymorphism in action)
my_camera_phone.get_info()
my_camera_phone.take_photo() # Call the new method
my_camera_phone.power_toggle()
my_camera_phone.take_photo()