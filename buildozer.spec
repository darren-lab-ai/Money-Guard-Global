
[app]

title = Money Guard
package.name = moneyguard
package.domain = org.moneyguard
source.dir = .
source.include_exts = py,png,jpg,kv,json
version = 0.1.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/assets/money_guard_icon.png
android.permissions = INTERNET
android.api = 35
android.build_tools_version = 35.0.0
android.sdk_path = /usr/local/lib/android/sdk
android.minapi = 21
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = True
p4a.branch = master
p4a.commit = 58d21141f17c889bf8585f5665921d72028f8831

[buildozer]

log_level = 2
warn_on_root = 1
