[app]

# (str) Title of your application
title = Flappy Bird

# (str) Package name
package.name = flappybird

# (str) Package domain (needed for android/ios packaging)
package.domain = org.example

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,json,ogg,wav

# (list) List of inclusions using pattern matching
#source.include_patterns = assets/*,images/*.png

# (list) Source files to exclude (let empty to not exclude anything)
#source.exclude_exts = spec

# (list) List of directory to exclude (let empty to not exclude anything)
#source.exclude_dirs = tests, bin, venv

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,images/*/*.jpg

# (str) Application versioning (method 1)
version = 1.0

# (list) Application requirements
# NOTE: pygame-ce usually builds much more reliably with p4a than classic pygame
requirements = python3,pygame

# (str) Presplash of the Application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the Application
#icon.filename = %(source.dir)s/data/icon.png

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 1

# (list) Permissions
android.permissions = 

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK / AAB will support.
android.minapi = 21

# (int) Android SDK version to use
android.sdk = 33

# (str) Android NDK version to use
android.ndk = 25b

# (int) Android NDK API to use. This is the minimum API your app will support, it should usually match android.minapi.
android.ndk_api = 21

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
#android.ndk_path =

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
#android.sdk_path =

# (str) ANT directory (if empty, it will be automatically downloaded.)
#android.ant_path =

# (bool) If True, then skip trying to update the Android sdk
# This can be useful to avoid excess Internet downloads or save time
# when an update is due and you just want to test/build your package
android.skip_update = False

# (bool) If True, then automatically accept SDK license
# agreements. This is intended for automation only. If set to False,
# the default, you will be shown the license when first running
# buildozer.
android.accept_sdk_license = True

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Full name including package path of the Java class that implements Android Activity
#android.activity_class_name = org.kivy.android.PythonActivity

# (str) Extra xml to write directly inside the <manifest> element of AndroidManifest.xml
#android.extra_manifest_xml = <uses-feature android:name="android.hardware.camera" android:required="false"/>

# (str) Extra xml to write directly inside the <manifest> <application> element of AndroidManifest.xml
#android.extra_manifest_application_xml = <meta-data android:name="android.max_aspect" android:value="2.1" />

# (list) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a, armeabi-v7a

# (bool) enables Android auto backup feature (Android API >=23)
android.allow_backup = True

# (str) Bootstrap to use
p4a.bootstrap = sdl2

# (int) port number to specify an explicit port for adb to auto-detect devices
#android.port = 0

# (str) Android logcat filters to use
#android.logcat_filters = *:S python:D

# (bool) Copy library instead of making a libpymodules.so
#android.copy_libs = 1

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
#android.arch = armeabi-v7a

# (str) The minimum NDK version to use
#android.minndk = 21

# (str) NDK version to use
#android.ndk_version = 25b

# (str) The android API version to use for building
#android.api = 33

# (str) The android build-tools version to use
# NOTE: Do not specify 38.0.0rc2! Leave it commented out or set to 33.0.0 so buildozer doesn't fail on aidl.
android.build_tools_version = 33.0.0

# (str) The Android SDK version to use
#android.sdk_version = 33

# (int) The number of parallel jobs to run
#p4a.jobs = 2

# (str) The p4a directory to use
#p4a.source_dir =

# (str) The Python for Android branch or tag to use
#p4a.branch = master

# (str) The Python for Android commit to use
#p4a.commit =

# (str) The Python for Android URL to use
#p4a.url = https://github.com/kivy/python-for-android.git

# (int) Target Android API, should be as high as possible.
# NOTE: Must match android.api above
#android.api = 33

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root
warn_on_root = 1
