local sys = require "luci.sys"
local util = require "luci.util"

local m = Map("awg-route-manager", translate("Маршрутизация AmneziaWG"),
	translate("Настройка источника геоданных и будущих правил маршрутизации. В этой предварительной версии правила трафика ещё не применяются."))

local s = m:section(NamedSection, "main", "main", translate("Основные настройки"))
s.addremove = false

local enabled = s:option(Flag, "enabled", translate("Включить менеджер"))
enabled.default = "0"
enabled.rmempty = false
enabled.description = translate("Оставьте выключенным до завершения разработки движка маршрутизации.")

local iface = s:option(Value, "awg_interface", translate("Интерфейс AmneziaWG"))
iface.placeholder = "например, awg0"
iface.description = translate("Укажите точное имя существующего интерфейса. Пакет не создаёт VPN-подключение.")

local source = s:option(ListValue, "data_source", translate("Источник геоданных"))
source:value("runetfreedom", "RunetFreedom")
source.default = "runetfreedom"

local interval = s:option(ListValue, "update_interval", translate("Интервал обновления"))
interval:value("6", translate("Каждые 6 часов"))
interval:value("12", translate("Каждые 12 часов"))
interval:value("24", translate("Раз в сутки"))
interval.default = "6"

local geosite = s:option(Value, "geosite_url", translate("URL файла geosite.dat"))
geosite.rmempty = false

local geoip = s:option(Value, "geoip_url", translate("URL файла geoip.dat"))
geoip.rmempty = false

local categories = m:section(TypedSection, "category", translate("Категории геоданных"),
	translate("Пока сохраняются настройки категорий; применение маршрутов появится после реализации и проверки движка."))
categories.addremove = true
categories.anonymous = false
categories.sortable = true

local kind = categories:option(ListValue, "kind", translate("Тип списка"))
kind:value("geosite", "geosite")
kind:value("geoip", "geoip")

local name = categories:option(Value, "name", translate("Категория"))
name.placeholder = "ru-blocked"

local active = categories:option(Flag, "enabled", translate("Использовать"))
active.default = "1"

local route = categories:option(ListValue, "route", translate("Маршрут"))
route:value("direct", "DIRECT")
route:value("awg", "AmneziaWG")
route:value("block", translate("Блокировать"))
route.default = "direct"

local actions = m:section(SimpleSection, translate("Геофайлы"))
local update = actions:option(Button, "_update", translate("Обновить геофайлы RunetFreedom"))
update.inputtitle = translate("Загрузить и проверить")
update.inputstyle = "apply"
function update.write(self, section)
	sys.call("/bin/sh /usr/sbin/awg-route-manager update >/tmp/awg-route-manager-update.log 2>&1")
end

local status = actions:option(DummyValue, "_status", translate("Состояние файлов"))
status.rawhtml = true
function status.cfgvalue(self, section)
	local output = sys.exec("/bin/sh /usr/sbin/awg-route-manager status 2>&1")
	return "<pre>" .. util.pcdata(output) .. "</pre>"
end

return m
