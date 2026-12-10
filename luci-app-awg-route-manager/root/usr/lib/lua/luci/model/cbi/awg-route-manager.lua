local sys = require "luci.sys"
local util = require "luci.util"

local m = Map("awg-route-manager", translate("Маршрутизация AmneziaWG"),
	translate("Весь трафик направляется через AmneziaWG. Выбранные категории RunetFreedom отправляются напрямую через WAN."))

local s = m:section(NamedSection, "main", "main", translate("Основные настройки"))
s.addremove = false

local enabled = s:option(Flag, "enabled", translate("Включить менеджер"))
enabled.default = "0"
enabled.rmempty = false

local iface = s:option(Value, "awg_interface", translate("Интерфейс AmneziaWG"))
iface.placeholder = "например, awg0"
iface.description = translate("Укажите точное имя уже созданного интерфейса. Пакет не создаёт VPN-подключение.")

local categories = m:section(TypedSection, "category", translate("Категории RunetFreedom"),
	translate("Включённые категории с маршрутом DIRECT будут исключены из VPN. Остальной трафик пойдёт через AmneziaWG."))
categories.addremove = true
categories.anonymous = false
categories.sortable = true

local kind = categories:option(ListValue, "kind", translate("Тип геоданных"))
kind:value("geosite", "geosite")
kind:value("geoip", "geoip")

local name = categories:option(Value, "name", translate("Категория"))
name.placeholder = "ru-blocked"

local active = categories:option(Flag, "enabled", translate("Включена"))
active.default = "1"

local route = categories:option(ListValue, "route", translate("Маршрут"))
route:value("direct", "DIRECT")
route:value("awg", "AmneziaWG")
route.default = "direct"

local actions = m:section(SimpleSection, translate("Управление"))
local apply = actions:option(Button, "_apply", translate("Применить маршрутизацию"))
apply.inputtitle = translate("Применить")
apply.inputstyle = "apply"
function apply.write(self, section)
	sys.call("/bin/sh /usr/sbin/awg-route-manager apply >/tmp/awg-route-manager-apply.log 2>&1")
end

local update = actions:option(Button, "_update", translate("Обновить геоданные"))
update.inputtitle = translate("Обновить")
update.inputstyle = "reload"
function update.write(self, section)
	sys.call("/bin/sh /usr/sbin/awg-route-manager update >/tmp/awg-route-manager-update.log 2>&1")
end

local status = actions:option(DummyValue, "_status", translate("Состояние"))
status.rawhtml = true
function status.cfgvalue(self, section)
	local output = sys.exec("/bin/sh /usr/sbin/awg-route-manager status 2>&1")
	return "<pre>" .. util.pcdata(output) .. "</pre>"
end

return m
