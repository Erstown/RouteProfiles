#!/usr/bin/env python3
import json, re, ast
from pathlib import Path

root = Path("upstream/route-profiles")
makefile = root / "Makefile"
s = makefile.read_text()
s = s.replace("PKG_VERSION:=2.4.0", "PKG_VERSION:=2.4.1")
s = s.replace("PKG_RELEASE:=1", "PKG_RELEASE:=2")
s = s.replace("TITLE:=Route Profiles (TOML profile routing)", "TITLE:=Профили маршрутизации (TOML)")
s = s.replace(
    "DEPENDS:=+libuci +nftables +dnsmasq-full +rpcd-mod-file +luci-base +ca-bundle",
    "DEPENDS:=+libuci +nftables +dnsmasq-full +rpcd-mod-file +luci-base +ca-bundle +uclient-fetch"
)
s = s.replace(
    "PREBUILT_GEOEXTRACT:=$(CURDIR)/prebuilt/route-profiles-geoextract",
    "PREBUILT_GEOEXTRACT:=$(CURDIR)/prebuilt/route-profiles-geoextract"
)
s = s.replace("Manage OpenWrt routing policy with TOML profiles (default DIRECT).", "Управление маршрутизацией OpenWrt с помощью TOML-профилей (по умолчанию DIRECT).")
makefile.write_text(s)

translations = {
"Command failed":"Не удалось выполнить команду",
"No profiles found.":"Профили не найдены.",
"Active":"Активен","Name":"Название","Actions":"Действия",
"Edit profile":"Изменение профиля","Edit":"Изменить","Apply":"Применить","Show":"Показать","Delete":"Удалить",
"Applying profile ":"Применение профиля ","Applied profile ":"Профиль применён: ",
"Request timed out — refreshing status":"Время ожидания истекло — обновляем состояние",
"Deleted profile ":"Профиль удалён: ",
"Starting domain/GeoIP refresh in background...":"Запуск обновления доменных списков и GeoIP в фоне…",
"Background refresh started":"Фоновое обновление запущено",
"Log: /tmp/route-profiles-update.log\nUse Refresh Status later to see IP counts.":"Журнал: /tmp/route-profiles-update.log\nПозже нажмите «Обновить состояние», чтобы увидеть количество IP-адресов.",
"Domain/GeoIP refresh started in background":"Обновление доменных списков и GeoIP запущено в фоне",
"Paste a TOML profile first":"Сначала вставьте TOML-профиль",
"Importing profile...":"Импорт профиля…","Profile imported":"Профиль импортирован",
"block id (e.g. ai, warp)":"идентификатор блока (например, ai, warp)",
"Enabled":"Включено","device (optional → route.device)":"интерфейс (необязательно → route.device)",
"one domain per line":"по одному домену на строку",
"one list URL/path per line (optional prefix: geosite:, srs:, …)":"по одному URL/пути списка на строку (необязательный префикс: geosite:, srs:, …)",
"Selective block #":"Выборочный блок №","Remove":"Удалить",
"Label":"Метка","Used as [selective.<label>] when multiple blocks exist":"Используется как [selective.<label>], если блоков несколько",
"Device":"Интерфейс","Domains":"Домены","Lists":"Списки",
"Fetched via this block's tunnel if WAN cannot reach the host. Domain DNS also goes out that tunnel. IPs/CIDRs go to a static set; domains use dnsmasq.":"Загрузка через туннель этого блока, если WAN не может связаться с сервером. DNS-запросы доменов также идут через этот туннель. IP/CIDR помещаются в статический набор, домены обрабатываются dnsmasq.",
"profile id (e.g. brr)":"идентификатор профиля (например, brr)",
"interface (VPN / custom)":"интерфейс (VPN / пользовательский)",
"e.g. awg_brr, wan":"например, awg_brr, wan",
"optional (direct only / override)":"необязательно (только direct / переопределение)",
"WAN (recommended)":"WAN (рекомендуется)","Current route (nested)":"Текущий маршрут (вложенный)",
"Listed domains only":"Только указанные домены","All DNS through tunnel":"Весь DNS через туннель","WAN (no tunnel bind)":"WAN (без привязки к туннелю)",
"e.g. awg_brr (empty → route.device / first selective)":"например, awg_brr (пусто → route.device / первый выборочный блок)",
"one resolver IP per line (empty → 8.8.8.8 and 1.1.1.1)":"по одному IP DNS-сервера на строку (пусто → 8.8.8.8 и 1.1.1.1)",
"prefix-list URL":"URL списка IP-префиксов","one list URL/path per line":"по одному URL/пути списка на строку",
"Apply after save":"Применить после сохранения",
"Add selective block":"Добавить выборочный блок",
"Identity":"Основные параметры","Profile ID":"ID профиля",
"Built-in / existing id (save overwrites this file)":"Встроенный / существующий ID (сохранение перезапишет этот файл)",
"Cannot be “direct”. Leave blank to derive from name.":"Не может быть «direct». Оставьте пустым, чтобы сформировать ID из названия.",
"Description":"Описание","Default route":"Маршрут по умолчанию","Type":"Тип",
"OpenWrt interface or kernel device (awg_brr, wan, …)":"Интерфейс OpenWrt или сетевое устройство ядра (awg_brr, wan, …)",
"Gateway":"Шлюз","Usually empty; auto from WAN DHCP when type=direct":"Обычно не заполняется; при type=direct определяется автоматически через DHCP WAN",
"Tunnel endpoints":"Маршрут до VPN-сервера",
"WAN prevents accidental nesting; current deliberately uses the previous default route":"WAN предотвращает случайное вложение туннелей; current намеренно использует предыдущий маршрут по умолчанию",
"Via":"Через",
"TSPU forges NXDOMAIN on WAN UDP to 8.8.8.8/1.1.1.1. All DNS ignores resolv.conf and sends every query out the tunnel.":"ТСПУ подменяет ответы на UDP-запросы WAN к 8.8.8.8/1.1.1.1. Режим «Весь DNS» игнорирует resolv.conf и отправляет все запросы через туннель.",
"Required for All DNS when the default route is WAN.":"Обязательно для режима «Весь DNS», если маршрут по умолчанию — WAN.",
"Servers":"DNS-серверы","Selective domain routing":"Выборочная маршрутизация доменов",
" enabled blocks. Each can target a different device.":" активных блоков. Каждый блок может использовать отдельный интерфейс.",
"GeoIP WAN bypass":"Исключения GeoIP через WAN","Source URL":"URL источника",
"Raw TOML. Switching back to Form re-parses this text.":"Исходный TOML. При возврате к форме текст будет разобран повторно.",
"Form":"Форма","Raw TOML":"TOML-код","Could not parse TOML: ":"Не удалось разобрать TOML: ",
"Profile is empty":"Профиль пуст","route.device is required when type=interface":"Для type=interface необходимо указать route.device",
" enabled selective blocks":" активных выборочных блоков",
" needs a device (or set route.type=interface with route.device)":" требует интерфейс (или задайте route.type=interface и route.device)",
"Edit profile: ":"Изменение профиля: ","Loading ":"Загрузка ",
"Built-in direct cannot be overwritten — pick a new profile id to save a copy.":"Встроенный профиль direct нельзя перезаписать — укажите новый ID, чтобы сохранить копию.",
"Save":"Сохранить","Cancel":"Отмена",
"Set a profile id (not “direct”)":"Укажите ID профиля (не «direct»)",
"Saving ":"Сохранение ","Saved profile ":"Профиль сохранён: ",
"Loading...":"Загрузка…","Loading profiles...":"Загрузка профилей…",
"Paste a .toml profile here...":"Вставьте сюда TOML-профиль…",
"profile id (optional, e.g. brr)":"ID профиля (необязательно, например brr)",
"Update Domain/GeoIP Sets":"Обновить доменные списки и GeoIP",
"Route Profiles":"Профили маршрутизации",
"Route traffic using TOML profiles. The default profile is DIRECT (WAN). ":"Маршрутизируйте трафик с помощью TOML-профилей. По умолчанию используется DIRECT (WAN). ",
"Upload or apply another profile (for example BRR) to switch the router policy. ":"Загрузите или примените другой профиль (например, BRR), чтобы изменить правила маршрутизатора. ",
"Use Edit to change a profile with the form UI.":"Нажмите «Изменить», чтобы настроить профиль в форме.",
"Status":"Состояние","Refresh Status":"Обновить состояние","Profiles":"Профили",
"Apply a profile to change the default route and optional selective/GeoIP rules. ":"Примените профиль, чтобы изменить маршрут по умолчанию и дополнительные правила доменов/GeoIP. ",
"Edit opens a dialog to change the TOML via form or raw text. ":"Кнопка «Изменить» открывает редактор TOML в виде формы или текста. ",
"Built-in direct cannot be deleted or overwritten.":"Встроенный профиль direct нельзя удалить или перезаписать.",
"Upload Profile":"Импорт профиля",
"Paste a TOML profile, optionally set an id, then import. ":"Вставьте TOML-профиль, при необходимости укажите ID и импортируйте его. ",
"Check Apply after import to switch immediately.":"Отметьте «Применить после импорта», чтобы сразу переключить маршрутизацию.",
"Profile id: ":"ID профиля: "," Apply after import":" Применить после импорта",
"Import Profile":"Импортировать профиль","Output":"Вывод",
"Checking whether the profile was applied...":"Проверяем, был ли применён профиль…",
'Delete profile "':'Удалить профиль «','"?':'»?'
}
js = root / "files/www/luci-static/resources/view/network/routeprofiles.js"
source = js.read_text()
pattern = re.compile(r'("(?:\\.|[^"\\\r\n])*"|\'(?:\\.|[^\'\\\r\n])*\')')
def translate(m):
    token = m.group(0)
    try:
        value = ast.literal_eval(token)
    except Exception:
        return token
    if value not in translations:
        return token
    replacement = translations[value]
    return json.dumps(replacement, ensure_ascii=False) if token[0] == '"' else "'" + replacement.replace("\\", "\\\\").replace("'", "\\'") + "'"
js.write_text(pattern.sub(translate, source))

menu = root / "files/usr/share/luci/menu.d/luci-routeprofiles.json"
data = json.loads(menu.read_text())
data["admin/network/routeprofiles"]["title"] = "Профили маршрутизации"
menu.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")

acl = root / "files/usr/share/rpcd/acl.d/luci-routeprofiles.json"
data = json.loads(acl.read_text())
data["luci-routeprofiles"]["description"] = "Доступ к командам управления профилями маршрутизации"
acl.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")

print("Russian LuCI strings and OpenWrt 25.12 dependencies patched.")

# Build trigger: OpenWrt 25.12.6 APK workflow.
