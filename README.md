# WinMim Website

**[Visit the website](https://bu11t0n.github.io/WinMim-Website/)** · **[Открыть на русском](https://bu11t0n.github.io/WinMim-Website/ru/)**

The official English and Russian website for [WinMim](https://github.com/Bu11t0N/WinMim), a project that brings the look and feel of Windows XP Luna and Windows 7 Aero to Windows 10 x64.

[Download WinMim](https://github.com/Bu11t0N/WinMim/releases) · [Application documentation](https://github.com/Bu11t0N/WinMim#readme) · [Report an application issue](https://github.com/Bu11t0N/WinMim/issues) · [Discord](https://discord.gg/9Mk74fDccz) · [Telegram](https://t.me/WinMimProject)

This repository contains the website only. For the installer, application source and release notes, use the [WinMim repository](https://github.com/Bu11t0N/WinMim).

## Preview locally

Run `python preview.py` from the repository root with Python 3.9 or newer. Open [English](http://127.0.0.1:8379/WinMim-Website/) or [Русский](http://127.0.0.1:8379/WinMim-Website/ru/). The server binds to loopback and simulates the Pages project path and custom 404 page. Press Ctrl+C to stop.

## Update the site

- Check [Releases](https://github.com/Bu11t0N/WinMim/releases), including pre-releases. In [config.json](config.json), set `version` without the leading v and verify the tag and installer patterns. The download link points to the specific checked release because the latest stable endpoint omits previews.
- Edit the two languages together in [src/build.py](src/build.py). Review compatibility, setup and recovery whenever the application changes. Optional community links stay hidden while empty.
- Run `python -B src/build.py` to regenerate the two home pages, 404 page and sitemap. Commit the generated files alongside their inputs.
- Edit [site.css](docs/assets/site.css) and [site.js](docs/assets/site.js) directly. Replace `docs/assets/branding/WinMim-256.png` in place to update the header, footer and favicon.
- Test both languages on desktop and mobile. Check the release tag, gallery controls, keyboard navigation, `ru/#win7-desktop` and a missing nested page.

## Hosting

GitHub Pages serves **main → /docs**. The prebuilt site uses relative asset paths and a standalone 404 page. No packages, browser API keys, analytics or third-party scripts are required. If the site moves, update `siteUrl` and `projectPath` together before regenerating.

## Credits

See [sources and attribution](SOURCES.md) for the original screenshots, branding and component notices. The application is licensed under [GPL-3.0](https://github.com/Bu11t0N/WinMim/blob/main/LICENSE). Third-party assets retain their respective rights. WinMim is independent of Microsoft.
