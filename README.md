# Interactive-Home-Automation-System

The Interactive Home Automation System is a Python-based command-line application that simulates a smart home environment. It allows users to add, manage, and control different smart devices such as lights, thermostats, and cameras.

This project is designed to demonstrate key Object-Oriented Programming (OOP) concepts including:

Inheritance

Encapsulation

Polymorphism

Abstraction

⚙️ Features
🔌 Device Management
Add and remove devices

Supported devices:

💡 Light – adjustable brightness (0–100)

🌡️ Thermostat – temperature control (0–40°C)

📷 Camera – adjustable viewing angle (0–360°)

👤 User System
Create users with roles:

Admin → full control over devices

User → limited access

Access control ensures only admins can modify device settings

🎛️ Device Control
Control devices through a central controller

Update device settings using a unified interface

⏱️ Task Scheduling
Schedule tasks for devices

Execute all scheduled tasks at once

Remove scheduled tasks

📍 Location Tracking
Track and display all device locations in the system

🧱 System Architecture
The system is built using the following classes:

Device (Base Class)

Parent class for all devices

Contains common attributes like ID, status, type, and location

Light, Thermostat, Camera (Subclasses)

Extend the Device class

Each implements its own settings logic

User

Stores user information and access level

Sends commands to the controller

Controller

Central system managing devices and users

Handles authentication and access control

Scheduler

Manages scheduled tasks for devices

Main

Handles user interaction via a menu-driven interface

▶️ How to Run
Make sure Python


keep it simple what with all the emojies i just want to copy and paste

Got you — here’s a clean, simple README with no extra stuff:

Interactive Home Automation System
Overview
This project is a Python-based command-line application that simulates a home automation system. It allows users to add and manage smart devices such as lights, thermostats, and cameras.

The system uses object-oriented programming concepts like inheritance, encapsulation, and polymorphism.

Features
Add and remove devices

Supported devices:

Light (brightness control)

Thermostat (temperature control)

Camera (angle control)

User management:

Admin users can control devices

Regular users have limited access

Control devices through a central controller

Schedule tasks for devices and execute them later

View all users and device locations

System Structure
Device (base class)

Light, Thermostat, Camera (subclasses)

User

Controller

Scheduler

Main

How to Run
Make sure Python is installed

Run the file:

python filename.py
Follow the menu options in the terminal

Notes
Only Admin users can control devices

Input values must stay within allowed ranges (e.g., brightness 0–100)
