include $(TOPDIR)/rules.mk

LUCI_TITLE:=Менеджер маршрутизации AmneziaWG
LUCI_DEPENDS:=+luci-base +luci-compat +uclient-fetch +ca-bundle +coreutils-sha256sum +nftables +dnsmasq-full +ip-full
LUCI_PKGARCH:=all
PKG_NAME:=luci-app-awg-route-manager
PKG_VERSION:=0.1.0
PKG_RELEASE:=1

include $(TOPDIR)/feeds/luci/luci.mk

# call BuildPackage - OpenWrt buildsystem entry point
