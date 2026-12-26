"""Generate two independent HTML pages. Python 3.9+, no packages or network."""
import json
from html import escape
from pathlib import Path
from icons import icon as i

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
repo = cfg["repository"]
version = cfg["version"]
tag = cfg["tag"].format(version=version)
installer = cfg["installer"].format(version=version)
release = f"{repo}/releases/tag/{tag}"
blob = f"{repo}/blob/{cfg['branch']}/"
origin = cfg["siteUrl"].rstrip("/")
logo = "assets/branding/WinMim-256.png"

def save(file, content):
    path = OUT / file
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = (line.rstrip() for line in content.strip().splitlines())
    path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))

def page(ru):
    def t(en, rus):
        return rus if ru else en
    lang = t('en','ru')
    suffix = t('', '.ru')
    base = t('./', '../')
    images = base + 'assets/images/'
    def doc(name):
        return f'{blob}{name}{suffix}.md'
    def row(url, name):
        return f'<a class="row" href="{escape(url)}">{name}{i("up")}</a>'
    def label(name):
        return f'<span class="kicker">{name}</span>'
    def arrow(key):
        return f'<button type="button" class="arrow {key}" aria-label="{prev if key=="prev" else nxt}" data-step="{-1 if key=="prev" else 1}">{i(key)}</button>'
    prev = t('Previous screenshot','Предыдущий снимок')
    nxt = t('Next screenshot','Следующий снимок')
    zoom = t('Enlarge screenshot','Увеличить снимок')
    themes = t('Themes','Темы')
    download = t('Download','Скачать')
    docs = t('Documentation','Документация')
    community = t('Community','Сообщество')
    title = t("WinMim — Windows XP and Windows 7 themes for Windows 10","WinMim — темы Windows XP и Windows 7 для Windows 10")
    desc = t('Bring the look and feel of Windows XP Luna and Windows 7 Aero to Windows 10 x64. Explore screenshots, download WinMim Preview and learn how to restore your desktop.', 'Верните облик Windows XP Luna и Windows 7 Aero в Windows 10 x64. Посмотрите снимки экрана, скачайте WinMim Preview и узнайте, как восстановить рабочий стол.')
    brand = f'<a class="brand" href="#top"><img width="38" height="38" alt="" src="{base+logo}">WinMim</a>'
    tabs = ''.join(f'<a href="#{key}">{text}</a>' for key,text in [('themes',themes),('download',download),('documentation',docs),('community',community)])
    language = f'<div class="language">{i("world")}<span aria-current="page">{lang.upper()}</span><span class="slash">/</span><a lang="{t("ru","en")}" hreflang="{t("ru","en")}" href="{t("./ru/","../")}" aria-label="{t("Русский","English")}">{t("RU","EN")}</a></div>'
    if ru:
        language = f'<div class="language">{i("world")}<a lang="en" hreflang="en" href="../" aria-label="English">EN</a><span class="slash">/</span><span aria-current="page">RU</span></div>'
    screens = [
        ('desktop',t('Desktop','Рабочий стол'),t('Desktop with the Bliss wallpaper and blue taskbar','Рабочий стол с обоями «Безмятежность» и синей панелью задач')),
        ('start-menu',t('Start menu','Меню «Пуск»'),t('Start menu open over the desktop','Открытое меню «Пуск» на рабочем столе')),
        ('explorer',t('Explorer','Проводник'),t('Drives in File Explorer','Список дисков в Проводнике')),
        ('themes-switch',t('Luna colors','Цвета Luna'),t('Blue, Olive Green and Silver in Personalization','Синяя, оливковая и серебристая схемы в окне персонализации')),
        ('control-panel',t('Control Panel','Панель управления'),t('Control Panel in category view','Панель управления в режиме категорий')),
        ('desktop',t('Desktop','Рабочий стол'),t('Desktop with the Windows 7 wallpaper and Aero taskbar','Рабочий стол с обоями Windows 7 и панелью задач Aero')),
    ]
    screens.extend(screens[1:3])
    gallery = ''
    for key,os,style,ids in [('xp','Windows XP','Luna',range(5)),('win7','Windows 7','Aero',range(5,8))]:
        thumbs = ''
        for idx in ids:
            slug,short,alt = screens[idx]
            name = f'{key}-{slug}'
            caption = f'{os} {style} · {short}'
            build = '0.3.4' if idx>=5 else '0.2.5' if idx==4 else ''
            if build:
                caption += f' · WinMim {build}'
            thumbs += f"""
            <a class="shot" id="{name}" href="{images}{name}.webp" data-caption="{caption}" aria-label="{caption}">
              <img src="{images}{name}-sm.webp" alt="{os} {style} — {alt}" width="300" height="225">
              <span>{short}</span>
            </a>"""
        gallery += f"""
        <div class="collection {key}">
          <h3><a href="#{key}-desktop" data-choose="{key}">{os} <span>{style}</span><span class="swatches" aria-hidden="true"><b></b><b></b><b></b></span></a></h3>
          <div class="strip">{thumbs}</div>
        </div>"""
    steps = [
        (t("Prepare a way back","Подготовьтесь к откату"),t("Test the preview in a virtual machine or create a Windows restore point before applying a theme.", "Испытайте предварительную версию на виртуальной машине или создайте точку восстановления Windows до применения темы.")),
        (t("Run the installer","Запустите установщик"),t("Open the x64 Setup.exe from the release. It installs .NET 10 Desktop Runtime if needed. Your desktop stays as it is.", "Запустите файл x64 Setup.exe со страницы релиза. При необходимости он установит .NET 10 Desktop Runtime. Вид рабочего стола пока не изменится.")),
        (t("Choose your theme","Выберите тему"),t("Open WinMim Preview from Start. Choose Windows XP or Windows 7 and click <strong>Apply</strong>. Confirm the Windows prompt to install the components and download the theme pack.", "В меню «Пуск» откройте WinMim Preview. Выберите Windows XP или Windows 7 и нажмите <strong>«Применить»</strong>. Подтвердите запрос Windows для установки компонентов и загрузки ресурсов темы."))
    ]
    step_html = ''.join(f'<li><h3>{head}</h3><p>{body}</p></li>' for head,body in steps)
    links = ''.join(row(doc(path),name) for path,name in [
        ('README',t('Installation and usage','Установка и использование')),
        ('docs/XP-IMPLEMENTATION',t('Inside Windows XP mode','Как устроен режим Windows XP')),
        ('docs/SEVEN-IMPLEMENTATION',t('Inside Windows 7 mode','Как устроен режим Windows 7')),
        ('docs/RECOVERY-AND-TROUBLESHOOTING',t('Recovery and troubleshooting','Восстановление и решение проблем')),
        ('docs/DEVELOPMENT',t('Build from source','Сборка из исходного кода'))])
    socials = [('Discord',cfg['discord']),('Telegram',cfg['telegram']),('GitHub',repo),('YouTube',cfg['youtube']),('TikTok',cfg['tiktok']),(t('Support on Boosty','Поддержать на Boosty'),cfg['donate'])]
    social_html = ''.join(row(url,name) for name,url in socials if url)
    meta = ''
    if origin:
        url = origin + t('/', '/ru/')
        meta = f"""<link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{origin}/">
  <link rel="alternate" hreflang="ru" href="{origin}/ru/">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{origin}/assets/images/xp-desktop.webp">
  <meta property="og:image:type" content="image/webp">
  <meta property="og:image:width" content="1024">
  <meta property="og:image:height" content="768">
  <meta property="og:image:alt" content="{t('Windows XP Luna desktop in WinMim','Рабочий стол Windows XP Luna в WinMim')}">"""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#f9fafb">
  <meta name="referrer" content="no-referrer">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="WinMim">
  <meta property="og:locale" content="{t('en_US','ru_RU')}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  {meta}
  {'' if origin else f'<link rel="alternate" hreflang="{t("ru","en")}" href="{t("./ru/","../")}">'}
  <link rel="icon" type="image/png" href="{base+logo}">
  <link rel="stylesheet" href="{base}assets/site.css">
  <script defer src="{base}assets/site.js"></script>
</head>
<body id="top">
<a class="skip" href="#main">{t("Skip to content","К содержанию")}</a>
<header><div class="wrap bar">
  {brand}
  <nav aria-label="{t("Main navigation","Навигация")}" id="nav">{tabs}</nav>
  {language}
  <button class="menu" type="button" aria-expanded="false" aria-controls="nav" aria-label="{t("Menu","Меню")}">{i("menu")}{i("close")}</button>
</div></header>
<main id="main">
<div class="wrap">
  <div class="hero">
    <div class="intro">
      <a class="version" href="{release}">WinMim {version} Preview {i("up")}</a>
      <h1>{t('Bring the past<br>back to <em>Windows.</em>', 'Верните прежний<br>облик <em>Windows.</em>')}</h1>
      <p>{t("WinMim brings the look and feel of Windows XP and Windows 7 to your Windows 10 desktop.", "С WinMim меню «Пуск», панель задач и Проводник в Windows 10 выглядят и работают как в Windows XP или Windows 7.")}</p>
      <div class="actions">
        <a class="btn primary" href="{release}">{i("download")}{t('Download Preview','Скачать Preview')}</a>
        <a class="btn" href="{repo}">{i("github")}{t('View source','Исходный код')}</a>
      </div>
      <div class="compat">{i("screen")}Windows 10 x64 <span>·</span> {t('Builds','Сборки')} 19041–19045</div>
    </div>
    <div class="stage" id="viewer" role="group" aria-label="{t("Screenshot viewer","Просмотр снимков")}">
      {arrow('prev')}
      <div class="monitor">
        <div class="case">
          <a class="display" href="{images}xp-desktop.webp" aria-label="{zoom}">
            <img id="screen" width="1024" height="768" fetchpriority="high" src="{images}xp-desktop.webp" alt="Windows XP Luna — {screens[0][2]}">
            <span class="expand">{i('expand')}</span>
          </a>
          <div aria-hidden="true" class="trim"><span></span><b>WinMim</b><div><s></s><s></s><s></s><u></u></div></div>
        </div>
        <div class="neck"></div><div class="foot"></div>
      </div>
      {arrow('next')}
      <span class="sr" role="status" id="status"></span>
    </div>
  </div>
  <section id="themes" aria-label="{themes}"><h2 class="sr">{themes}</h2>{gallery}</section>
  <dialog aria-labelledby="caption">
    <div class="tools"><span id="caption"></span><button aria-label="{t("Close","Закрыть")}" class="close">{i("close")}</button></div>
    <div class="large">{arrow('prev')}<img alt="">{arrow('next')}</div>
  </dialog>
  <section class="section about">
    <div>
      {label(t("How it works","Как это работает"))}
      <h2>{t('The same Explorer,<br>a different era.', 'Тот же Проводник,<br>другая эпоха.')}</h2>
      <p>{t("Open a folder in Luna and you’re still using Windows Explorer. WinMim reuses original Windows code where it survives, then adjusts or extends native components. It doesn’t emulate an older operating system.", "Откройте папку в Luna — перед вами по-прежнему Проводник Windows. WinMim использует сохранившийся код Windows, меняет оформление и дополняет функции системных компонентов. Это не эмулятор старой ОС.")}</p>
      <p>{t("WinMim records changes in a transaction journal so Restore can roll them back.", "WinMim записывает изменения в журнал транзакций. При восстановлении программа использует эти записи для отката.")}</p>
    </div>
    <div class="profiles">
      <h3>Windows XP <span>Luna</span></h3>
      <p>{t("Switch between Blue, Olive Green and Silver in Display Properties. The taskbar, Start menu and window frames change together.", "В свойствах экрана выберите синюю, оливковую или серебристую схему. Панель задач, меню «Пуск» и рамки окон сменят цвет вместе.")}</p>
      <h3>Windows 7 <span>Aero</span></h3>
      <p>{t("Bring back glass on the Start menu and taskbar, along with window previews and Jump Lists. Transparency depends on graphics support.", "Верните эффект стекла в меню «Пуск» и на панели задач, миниатюры окон и списки переходов. Для прозрачности нужна поддержка графического ускорения.")}</p>
      <dl>
        <div><dt>Windows 95 / Classic</dt><dd>{t("Experimental","Экспериментально")}</dd></div>
        <div><dt>Windows 8 / 8.1</dt><dd>{t("Planned","В планах")}</dd></div>
      </dl>
    </div>
  </section>
</div>
<section id="download"><div class="wrap section">
  <div>
    {label(t("Download","Скачать"))}
    <h2>WinMim {version} <em>Preview</em></h2>
    <p>{t("WinMim 4.0 marks a change in our versioning scheme, not four skipped major releases. It continues the fourth development cycle (previously planned as 0.4.x) using Major.Minor.Build with a continuously increasing build number. Preview status remains unchanged.", "WinMim 4.0 отмечает переход на новую схему нумерации, а не пропуск четырёх крупных релизов. Это продолжение четвёртого цикла разработки (ранее 0.4.x) в формате Major.Minor.Build со сквозной нумерацией сборок. Статус Preview сохраняется.")}</p>
    <p>{t("Requires Windows 10 x64, builds 19041–19045, an internet connection and administrator approval. Windows 11 is not supported.", "Нужны Windows 10 x64 сборки 19041–19045, подключение к интернету и права администратора. Windows 11 не поддерживается.")}</p>
    <a class="btn primary" href="{release}">{i("download")}{t("Get Preview on GitHub","Скачать Preview на GitHub")}</a>
    <code>{installer}</code>
    <div class="related"><a href="{doc("CHANGELOG")}">{t("Release notes","Что изменилось")}</a><a href="{repo}/releases">{t("All releases","Все выпуски")}</a></div>
  </div>
  <div>
    <h2 class="small">{t("Quick start","Быстрый старт")}</h2>
    <ol>{step_html}</ol>
    <div class="restore">{i("restore")}<div><h3>{t("Restore your desktop","Вернуть рабочий стол")}</h3>
    <p>{t("Click <strong>Restore</strong> in WinMim. If you can’t open the app, use <strong>WinMim Restore Desktop</strong> from Start.", "Нажмите <strong>«Восстановить»</strong> в WinMim. Если программа не открывается, выберите <strong>«Восстановление рабочего стола WinMim»</strong> в меню «Пуск».")}</p></div></div>
  </div>
</div></section>
<div class="wrap section resources">
  <section id="documentation"><h2 class="small">{docs}</h2>{links}</section>
  <section id="community"><h2 class="small">{community}</h2>{social_html}
    {row(repo+'/issues',t('Report an issue','Сообщить об ошибке'))}
  </section>
</div>
</main>
<footer><div class="wrap">
  {brand}<div class="legal"><a href="{blob}LICENSE">GPL-3.0</a><a href="{blob}THIRD-PARTY-NOTICES.md">{t('Third-party notices','Сторонние компоненты')}</a></div>
  <p>{t('WinMim is an independent project and is not affiliated with Microsoft. Windows is a trademark of Microsoft Corporation.', 'WinMim — независимый проект, не связанный с Microsoft. Windows — товарный знак корпорации Microsoft.')}</p>
</div></footer>
</body></html>"""

save("index.html", page(False))
save("ru/index.html", page(True))
home = cfg["projectPath"]
save("404.html", f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>404 · WinMim</title>
<style>body{{margin:14vh 8vw;background:#f9fafb;color:#172135;font:1.15rem/1.6 'Segoe UI',sans-serif}}h1{{font-size:clamp(2rem,7vw,5rem);margin-bottom:0}}a{{color:#064fc6}}</style>
<main><h1>WinMim / 404</h1><p>Page not found. <a href="{home}">Back to WinMim</a></p>
<p lang="ru">Страница не найдена. <a href="{home}ru/">На главную WinMim</a></p></main></html>""")
if origin:
    save('sitemap.xml', f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>{origin}/</loc></url><url><loc>{origin}/ru/</loc></url>
</urlset>""")
