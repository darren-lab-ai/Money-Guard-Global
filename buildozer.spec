
[app]
title = Money Guard
package.name = moneyguard
package.domain = org.moneyguard
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
source.exclude_dirs = bin,.git,.github
source.exclude_patterns = __pycache__,*.pyc
version = 1.0
requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.accept_sdk_license = True
android.api = 35
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a,armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1
