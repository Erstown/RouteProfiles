local sys = require "luci.sys"
local util = require "luci.util"

local m = Map("awg-route-manager", translate("Маршрутизация AmneziaWG"),
	translate("Весь трафик направляется через AmneziaWG. Выбранные категории RunetFreedom отправляются напрямую через WAN."))

local s = m:section(NamedSection, "main", "main", translate("Основные настройки"))
s.addremove = false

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

local exceptions = m:section(TypedSection, "exception", translate("Собственные исключения DIRECT"),
	translate("Домены, IP-адреса и подсети, которые должны обходить VPN."))
exceptions.addremove = true
exceptions.anonymous = false
exceptions.sortable = true

local exception_kind = exceptions:option(ListValue, "kind", translate("Тип"))
exception_kind:value("domain", translate("Домен"))
exception_kind:value("ip", "IP / CIDR")

local exception_value = exceptions:option(Value, "value", translate("Значение"))
exception_value.placeholder = "example.com или 203.0.113.0/24"

local exception_enabled = exceptions:option(Flag, "enabled", translate("Включено"))
exception_enabled.default = "1"

local actions = m:section(SimpleSection, translate("Управление"))
local apply = actions:option(Button, "_apply", translate("Применить маршрутизацию"))
apply.inputtitle = translate("Применить")
apply.inputstyle = "apply"
function apply.write(self, section)
	sys.call("/bin/sh /usr/sbin/awg-route-manager apply >/tmp/awg-route-manager-apply.log 2>&1")
end

local update = actions:option(Button, "_update", translate("Обновить геоданные"))
update.inputtitle = translate("Обновить и применить")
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
