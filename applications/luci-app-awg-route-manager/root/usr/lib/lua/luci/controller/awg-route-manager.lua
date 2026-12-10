module("luci.controller.awg-route-manager", package.seeall)

function index()
	if not nixio.fs.access("/etc/config/awg-route-manager") then
		return
	end

	entry({"admin", "network", "awg-route-manager"}, cbi("awg-route-manager"), _("Маршрутизация AmneziaWG"), 90).dependent = true
end
