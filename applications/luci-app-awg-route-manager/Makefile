include $(TOPDIR)/rules.mk

PKG_NAME:=luci-app-awg-route-manager
PKG_VERSION:=0.1.0
PKG_RELEASE:=1
PKG_LICENSE:=GPL-2.0-or-later
PKG_MAINTAINER:=Erstown

PKGARCH:=all

include $(INCLUDE_DIR)/package.mk

# This is a script/LuCI-only package; there is no upstream source tree to compile.
define Build/Compile
endef

define Package/luci-app-awg-route-manager
  SECTION:=luci
  CATEGORY:=LuCI
  SUBMENU:=3. Applications
  TITLE:=Менеджер маршрутизации AmneziaWG
  DEPENDS:=+luci-base +luci-compat +route-profiles +uclient-fetch +ca-bundle +coreutils-sha256sum
endef

define Package/luci-app-awg-route-manager/description
 Russian LuCI interface for routing traffic through an existing AmneziaWG interface
 using RouteProfiles geo databases and direct exceptions.
endef

define Package/luci-app-awg-route-manager/conffiles
/etc/config/awg-route-manager
endef

define Package/luci-app-awg-route-manager/postinst
#!/bin/sh
if [ -z "$${IPKG_INSTROOT}" ]; then
	chmod 755 /usr/sbin/awg-route-manager 2>/dev/null || true
	/etc/init.d/rpcd restart 2>/dev/null || true
	/etc/init.d/uhttpd restart 2>/dev/null || true
fi
exit 0
endef

define Package/luci-app-awg-route-manager/prerm
#!/bin/sh
if [ -z "$${IPKG_INSTROOT}" ]; then
	/etc/init.d/route-profiles disable 2>/dev/null || true
	/usr/bin/route-profiles teardown >/dev/null 2>&1 || true
	if [ -f /etc/crontabs/root ]; then
		grep -vF '/bin/sh /usr/sbin/awg-route-manager update' /etc/crontabs/root > /etc/crontabs/root.new 2>/dev/null || true
		mv /etc/crontabs/root.new /etc/crontabs/root
		/etc/init.d/cron restart 2>/dev/null || true
	fi
fi
exit 0
endef

define Package/luci-app-awg-route-manager/install
	$(INSTALL_DIR) $(1)/etc/config
	$(INSTALL_CONF) ./root/etc/config/awg-route-manager $(1)/etc/config/awg-route-manager
	$(INSTALL_DIR) $(1)/usr/sbin
	$(INSTALL_BIN) ./root/usr/sbin/awg-route-manager $(1)/usr/sbin/awg-route-manager
	$(INSTALL_DIR) $(1)/usr/lib/lua/luci/controller
	$(INSTALL_DATA) ./root/usr/lib/lua/luci/controller/awg-route-manager.lua $(1)/usr/lib/lua/luci/controller/awg-route-manager.lua
	$(INSTALL_DIR) $(1)/usr/lib/lua/luci/model/cbi
	$(INSTALL_DATA) ./root/usr/lib/lua/luci/model/cbi/awg-route-manager.lua $(1)/usr/lib/lua/luci/model/cbi/awg-route-manager.lua
endef

$(eval $(call BuildPackage,luci-app-awg-route-manager))
