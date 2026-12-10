local m = Map("awg-route-manager", translate("Маршрутизация AmneziaWG"),
	translate("Настройка источника геоданных и будущих правил маршрутизации. В этой предварительной версии правила трафика ещё не применяются."))

local s = m:section(NamedSection, "main", "main", translate("Основные настройки"))
s.addremove = false

local enabled = s:option(Flag, "enabled", translate("Включить менеджер"))
enabled.default = "0"
enabled.rmempty = false
enabled.description = translate("Пока оставьте выключенным: движок маршрутизации ещё проходит разработку и проверку.")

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

local info = m:section(SimpleSection)
info.template = "cbi/simple"
function info.cfgsections()
	return { "info" }
end
function info.render(self, ...)
	luci.template.render("admin_network/awg-route-manager-status")
end

return m
