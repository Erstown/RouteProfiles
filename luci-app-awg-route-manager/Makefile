include $(TOPDIR)/rules.mk

PKG_NAME:=luci-app-awg-route-manager
PKG_VERSION:=0.1.0
PKG_RELEASE:=1
PKG_LICENSE:=GPL-2.0-or-later
PKGARCH:=all

include $(INCLUDE_DIR)/package.mk

define Package/luci-app-awg-route-manager
  SECTION:=luci
  CATEGORY:=LuCI
  SUBMENU:=3. Applications
  TITLE:=Менеджер маршрутизации AmneziaWG
  DEPENDS:=+route-profiles
endef

define Package/luci-app-awg-route-manager/description
  Русский интерфейс управления маршрутами через AmneziaWG с категориями геоданных RunetFreedom.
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
