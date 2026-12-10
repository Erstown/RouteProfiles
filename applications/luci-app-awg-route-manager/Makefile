include $(TOPDIR)/rules.mk

LUCI_TITLE:=Менеджер маршрутизации AmneziaWG
LUCI_DEPENDS:=+luci-base +luci-compat +route-profiles +uclient-fetch +ca-bundle +coreutils-sha256sum
LUCI_PKGARCH:=all

PKG_VERSION:=0.1.0
PKG_RELEASE:=1
PKG_LICENSE:=GPL-2.0-or-later
PKG_MAINTAINER:=Erstown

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

include $(TOPDIR)/feeds/luci/luci.mk
