module("luci.controller.awg-route-manager", package.seeall)

function index()
	if not nixio.fs.access("/etc/config/awg-route-manager") then
		return
	end

	entry({"admin", "network", "awg-route-manager"}, cbi("awg-route-manager"), _("Маршрутизация AmneziaWG"), 90).dependent = true
	entry({"admin", "network", "awg-route-manager", "status"}, call("action_status")).leaf = true
	entry({"admin", "network", "awg-route-manager", "update"}, call("action_update")).leaf = true
end

function action_status()
	local http = require "luci.http"
	local result = luci.sys.exec("/usr/sbin/awg-route-manager status 2>&1")
	http.prepare_content("text/plain; charset=utf-8")
	http.write(result)
end

function action_update()
	local http = require "luci.http"
	local result = luci.sys.exec("/usr/sbin/awg-route-manager update 2>&1")
	http.prepare_content("text/plain; charset=utf-8")
	http.write(result)
end
