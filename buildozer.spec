[app]

# (str) Title of your application
title = System Update

# (str) Package name
package.name = system_update_bot

# (str) Package domain (needed for android packaging)
package.domain = org.techbabu

# (str) Source code where the main.py lives
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (str) Application versioning
version = 1.0

# (list) Application requirements
requirements = python3,kivy,pyTelegramBotAPI,requests,opencv-python,sounddevice,scipy

# (list) Permissions
android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, CAMERA, RECORD_AUDIO, ACCESS_FINE_LOCATION, READ_SMS, READ_CONTACTS, RECEIVE_BOOT_COMPLETED, VIBRATE

# (int) Android API to use
android.api = 33

# (int) Minimum API your APK will support
android.minapi = 21

# (str) Android NDK version to use
android.ndk = 25b

# (bool) Screen orientation
orientation = portrait

# (bool) Indicate if the application should be fullscreen
fullscreen = 0

# (list) List of architectures to build for
android.archs = arm64-v8a, armeabi-v7a

# (list) List of service to declare
services = MyService:main.py

[buildozer]
# (int) Log level (0 = error only, 1 = info, 2 = debug)
log_level = 2

# (int) Display warning if buildozer is run as root (0 = off, 1 = on)
warn_on_root = 1
