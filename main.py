
MIN_BRIGHTNESS = 0
MAX_BRIGHTNESS = 100
MIN_TEMPERATURE = 0
MAX_TEMPERATURE = 40
MIN_ANGLE = 0
MAX_ANGLE = 360


# Device base class
class Device:
    #Base class for all devices in the home automation system.

    def __init__(self, iD, status, type_, location):
        self.iD = iD
        self.status = status
        self.type = type_
        self.location = location

    def toggleStatus(self):
       #Toggle the device between On and Off.
        self.status = "OFF" if self.status == "ON" else "ON"
        print(f"Device {self.iD} is now {self.status}.")

    def updateSettings(self, settings):
        #placeholder so every subclass(Light,Thermostat, Camer) doesn't override their own versions
        pass


# Light Class
class Light(Device):
    #light device.

    def __init__(self, ID, status, location, brightness):
        #calls the constructor of the parent class
        super().__init__(ID, status, "Light", location)
        self.brightness = brightness

    def adjustBrightness(self, level):
        #Set brightness to a value between 0 and 100.
        if MIN_BRIGHTNESS <= level <= MAX_BRIGHTNESS:
            self.brightness = level
            print(f"Brightness of device {self.iD} updated to {self.brightness}.")
        else:
            print(f"Invalid brightness. Please enter a value between {MIN_BRIGHTNESS} and {MAX_BRIGHTNESS}.")
    #This overrides the empty updateSettings from Device. acting like a dictionary
    def updateSettings(self, settings):
        if "brightness" in settings:
            self.adjustBrightness(settings["brightness"])


# Thermostat Class
class Thermostat(Device):
    #Represents a thermostat device.
    #Same pattern as Light, but stores temperature instead of brightness
    def __init__(self, ID, status, location, temperature):
        #calls the constructor of the parent class
        super().__init__(ID, status, "Thermostat", location)
        self.temperature = temperature

    def setTemperature(self, temp):
        #Set temperature between 0 and 40
        if MIN_TEMPERATURE <= temp <= MAX_TEMPERATURE:
            self.temperature = temp
            print(f"Temperature of device {self.iD} updated to {self.temperature}°C.")
        else:
            print(f"Invalid temperature. Please enter a value between {MIN_TEMPERATURE} and {MAX_TEMPERATURE}.")

    #This overrides the empty updateSettings from Device. acting like a dictionary
    def updateSettings(self, settings):
        if "temperature" in settings:
            self.setTemperature(settings["temperature"])


# Camera Class
class Camera(Device):
    # Security camera device
    # Same pattern as Light, but stores temperature instead of brightness
    def __init__(self, ID, status, location, angle):
        # calls the constructor of the parent class
        super().__init__(ID, status, "Camera", location)
        self.angle = angle

    def adjustAngle(self, newAngle):
        #Sets camera angle between 0 and 360
        if MIN_ANGLE <= newAngle <= MAX_ANGLE:
            self.angle = newAngle
            print(f"Angle of device {self.iD} updated to {self.angle}°.")
        else:
            print(f"Invalid angle. Please enter a value between {MIN_ANGLE} and {MAX_ANGLE}.")

    # This overrides the empty updateSettings from Device. acting like a dictionary
    def updateSettings(self, settings):
        if "angle" in settings:
            self.adjustAngle(settings["angle"])


# User Class-----
class User:
    useriD: object

    #Stores a users ID, name and access level (admin or user)
    def __init__(self, useriD, name, accessLevel):
        self.useriD= useriD
        self.name = name
        self.accessLevel = accessLevel

    def authenticate(self):
        #always returns True. In a real system this would check a password.
        return True

    def sendCommand(self, controller, deviceID, settings):
        #Send a command to control a device through the controller.
        controller.controlDevice(deviceID, settings, self.useriD)


#Scheduler Class----
class Scheduler:
    #scheduled tasks for devices
    #Starts with an empty task list. nextTaskID is a counter so each task gets a unique ID.
    def __init__(self):
        self.tasks = []
        self.nextTaskiD = 1  # Used to give each task a unique ID
    #Adds tasks
    def addTask(self, task):
        task["id"] = self.nextTaskiD
        self.tasks.append(task)
        print(f"Task {self.nextTaskiD} scheduled for device {task['device'].iD}.")
        self.nextTaskiD += 1

    def removeTask(self, taskID):
        #removes task
        originalCount = len(self.tasks)
        self.tasks = [t for t in self.tasks if t["id"] != taskID]

        if len(self.tasks) < originalCount:
            print(f"Task {taskID} removed.")
        else:
            print(f"Task {taskID} not found.")

    def executeTasks(self):
        #Execute all scheduled tasks.
        if not self.tasks:
            print("No tasks scheduled.")
            return

        for task in self.tasks:
            device = task["device"]
            settings = task["settings"]
            device.updateSettings(settings)
            print(f"Executed task {task['id']} for device {device.iD}.")


# Controller class
class Controller:
    #Central controller for managing devices and users

    def __init__(self):
        #Stores all devices and users
        self.devices = []
        self.users = []
        self.locations = set()  # Track unique device locations using a set

    def addDevice(self, device):
        #Adds the device to the list and records its location in the set.
        self.devices.append(device)
        self.locations.add(device.location)  # Store location in the set

    def removeDevice(self, deviceID):
        #Remove a device from the system by ID.
        originalCount = len(self.devices)
        self.devices = [d for d in self.devices if d.iD!= deviceID]

        if len(self.devices) < originalCount:
            print(f"Device {deviceID} removed.")
        else:
            print(f"Device {deviceID} not found.")

    def addUser(self, user):
        #Add user
        self.users.append(user)

    def findDevice(self, deviceID):
        #Find and return a device by its ID.
        for device in self.devices:
            if device.iD== deviceID:
                return device
        return None

    def findUser(self, userID):
        #Find and return a user by their ID.
        for user in self.users:
            if user.useriD== userID:
                return user
        return None

    def controlDevice(self, deviceID, settings, userID):
        #Control a device — only Admins are allowed.
        user = self.findUser(userID)

        # Check if user exists
        if not user:
            print(f"User {userID} not found.")
            return

        # Check if the user has Admin access
        if user.accessLevel != "Admin":
            print(f"Access denied. User {user.name} does not have Admin privileges.")
            return

        # Find and update the device
        device = self.findDevice(deviceID)
        if device:
            device.updateSettings(settings)
            print(f"User {user.name} (iD{userID}) updated device {deviceID}.")
        else:
            print(f"Device {deviceID} not found.")

    def getUserCommands(self):
        #Displays all users and thier acsess levels
        if not self.users:
            print("No users in the system.")
            return

        print("\n--- Users in System ---")
        for user in self.users:
            print(f"ID: {user.useriD} | Name: {user.name} | Access: {user.accessLevel}")


# Main Class----
class Main:
    """Main class for running the home automation system."""

    def __init__(self):
        self.controller = Controller()
        self.scheduler = Scheduler()
        self.deviceiD= 1
        self.useriD= 1

    def get_int_input(self, prompt):
        #Safely get an integer from the user.
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                print("Invalid input. Please enter a whole number.")

    def get_float_input(self, prompt):
        #Safely get a float from the user
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Invalid input. Please enter a number.")

    def run(self):
        #Main loop for the program.
        print("Welcome to the Home Automation System!")

        while True:
            print("\n--- Main Menu ---")
            print("1. Add device")
            print("2. Add user")
            print("3. Control device (Admin only)")
            print("4. Schedule task")
            print("5. Remove task")
            print("6. Run all scheduled tasks")
            print("7. Find device")
            print("8. Find user")
            print("9. Show all users")
            print("10. Show all locations")
            print("11. Exit")

            choice = input("\nChoose an option: ").strip()

            # Add Device ---
            if choice == "1":
                print("\nSelect device type:")
                print("1. Light")
                print("2. Thermostat")
                print("3. Camera")

                deviceChoice = input("Choose (1-3): ").strip()

                if deviceChoice not in ["1", "2", "3"]:
                    print("Invalid choice.")
                    continue

                location = input("Enter location: ").strip()

                if deviceChoice == "1":
                    brightness = self.get_int_input(f"Enter brightness ({MIN_BRIGHTNESS}-{MAX_BRIGHTNESS}): ")
                    device = Light(self.deviceiD, "OFF", location, brightness)
                    print(f"Light device created with brightness {brightness} in the {location}.")

                elif deviceChoice == "2":
                    temp = self.get_float_input(f"Enter temperature ({MIN_TEMPERATURE}-{MAX_TEMPERATURE}°C): ")
                    device = Thermostat(self.deviceiD, "OFF", location, temp)
                    print(f"Thermostat device created with temperature {temp}°C in the {location}.")

                elif deviceChoice == "3":
                    angle = self.get_int_input(f"Enter angle ({MIN_ANGLE}-{MAX_ANGLE}°): ")
                    device = Camera(self.deviceiD, "OFF", location, angle)
                    print(f"Camera device created with angle {angle}° in the {location}.")

                self.controller.addDevice(device)
                print(f"Device assigned ID: {self.deviceiD}")
                self.deviceiD += 1

            # Add user
            elif choice == "2":
                name = input("Enter name: ").strip()

                print("Select access level:")
                print("1. Admin")
                print("2. User")
                accessChoice = input("Choose (1-2): ").strip()

                if accessChoice == "1":
                    access = "Admin"
                elif accessChoice == "2":
                    access = "User"
                else:
                    print("Invalid choice.")
                    continue

                user = User(self.useriD, name, access)
                self.controller.addUser(user)
                print(f"User {name} with {access} access level created successfully. ID: {self.useriD}")
                self.useriD += 1

            # Control Device
            elif choice == "3":
                useriD= self.get_int_input("Enter your User ID: ")

                print("\nAvailable Devices:")
                if not self.controller.devices:
                    print("No devices in the system.")
                    continue

                for d in self.controller.devices:
                    print(f"  ID: {d.iD} | Type: {d.type} | Location: {d.location} | Status: {d.status}")

                deviceiD = self.get_int_input("Enter Device ID to control: ")

                print("What setting do you want to change?")
                print("  brightness / temperature / angle")
                key = input("Setting: ").strip().lower()

                value = self.get_int_input("Enter new value: ")

                user = self.controller.findUser(useriD)
                if user:
                    user.sendCommand(self.controller, deviceiD, {key: value})
                else:
                    print(f"User {useriD} not found.")

            # Schedule Task
            elif choice == "4":
                if not self.controller.devices:
                    print("No devices available to schedule.")
                    continue

                print("\nAvailable Devices:")
                for d in self.controller.devices:
                    print(f"  ID: {d.iD} | Type: {d.type} | Location: {d.location}")

                deviceiD= self.get_int_input("Enter Device ID: ")
                key = input("Setting (brightness/temperature/angle): ").strip().lower()
                value = self.get_int_input("Enter value: ")

                device = self.controller.findDevice(deviceiD)
                if device:
                    task = {"device": device, "settings": {key: value}}
                    self.scheduler.addTask(task)
                else:
                    print(f"Device {deviceiD} not found.")

            # Remove Task
            elif choice == "5":
                if not self.scheduler.tasks:
                    print("No tasks scheduled.")
                    continue

                print("\nScheduled Tasks:")
                for task in self.scheduler.tasks:
                    print(f"  Task ID: {task['id']} | Device: {task['device'].iD} | Settings: {task['settings']}")

                taskiD = self.get_int_input("Enter Task ID to remove: ")
                self.scheduler.removeTask(taskiD)

            # Run Scheduled Tasks
            elif choice == "6":
                self.scheduler.executeTasks()

            # Find Device
            elif choice == "7":
                deviceiD= self.get_int_input("Enter Device ID: ")
                device = self.controller.findDevice(deviceiD)

                if device:
                    print(f"\nDevice Found:")
                    print(f"  ID: {device.iD} | Type: {device.type} | Location: {device.location} | Status: {device.status}")

                    # Show extra info based on device type
                    if isinstance(device, Light):
                        print(f"  Brightness: {device.brightness}")
                    elif isinstance(device, Thermostat):
                        print(f"  Temperature: {device.temperature}°C")
                    elif isinstance(device, Camera):
                        print(f"  Angle: {device.angle}°")
                else:
                    print(f"Device {deviceiD} not found.")

            # Find User
            elif choice == "8":
                useriD = self.get_int_input("Enter User ID: ")
                user = self.controller.findUser(useriD)

                if user:
                    print(f"\nUser Found:")
                    print(f"  ID: {user.useriD} | Name: {user.name} | Access: {user.accessLevel}")
                else:
                    print(f"User {useriD} not found.")

            # Show All Users
            elif choice == "9":
                self.controller.getUserCommands()

            # Show All Locations
            elif choice == "10":
                if self.controller.locations:
                    print("\nLocations with devices:")
                    for loc in self.controller.locations:
                        print(f"  - {loc}")
                else:
                    print("No devices added yet.")

            # Exit
            elif choice == "11":
                print("Goodbye!")
                break

            else:
                print("Invalid option. Please choose a number from the menu.")


# ===== Run Program =====
if __name__ == "__main__":
    app = Main()
    app.run()