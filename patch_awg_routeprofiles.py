#!/usr/bin/env python3
from pathlib import Path
import re

makefile = Path("upstream/route-profiles/Makefile")
text = makefile.read_text()

pattern = re.compile(
    r"define Package/route-profiles/postinst\n.*?\nendef",
    re.S,
)
replacement = '''define Package/route-profiles/postinst
#!/bin/sh
if [ -z "$${IPKG_INSTROOT}" ]; then
\t# AWG Route Manager controls first activation and its own update schedule.
\t# Do not apply RouteProfiles' default DIRECT profile during installation.
\tmkdir -p /etc/route-profiles/profiles /etc/route-profiles/cache
\t/etc/init.d/rpcd restart 2>/dev/null || true
\t/etc/init.d/uhttpd restart 2>/dev/null || true
fi
exit 0
endef'''

text, count = pattern.subn(replacement, text, count=1)
if count != 1:
    raise SystemExit("Could not safely patch RouteProfiles postinst")

# Bump the engine package so APK upgrades replace the earlier standalone build.
text = re.sub(r"(?m)^PKG_VERSION:=.*$", "PKG_VERSION:=2.4.2", text, count=1)
text = re.sub(r"(?m)^PKG_RELEASE:=.*$", "PKG_RELEASE:=1", text, count=1)
# The manager supplies its own LuCI frontend. Keeping luci-base and rpcd-mod-file
# on the routing engine creates a recursive Kconfig dependency in the SDK.
lines = text.splitlines()
for index, line in enumerate(lines):
    if line.lstrip().startswith("DEPENDS:="):
        lines[index] = "  DEPENDS:=+libuci +nftables +dnsmasq-full +ca-bundle"
        break
else:
    raise SystemExit("Could not locate RouteProfiles package dependencies")
text = "\n".join(lines) + "\n"
# Hide the upstream RouteProfiles LuCI page: AWG Route Manager is the single
# user-facing interface; RouteProfiles remains the routing engine underneath.
text = "\n".join(
    line for line in text.splitlines()
    if "luci-routeprofiles.json" not in line
    and "routeprofiles.js" not in line
) + "\n"

makefile.write_text(text)
print("Disabled automatic DIRECT activation and hid the duplicate upstream UI.")
