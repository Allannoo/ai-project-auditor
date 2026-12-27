# AI Project Auditor

**Windows 10/11 x64** · **Pro бесплатно / Free Pro** · GUI · CLI · MCP

[**Установщик / Installer**](https://github.com/Allannoo/ai-project-auditor/releases/download/v1.0.0-free-pro.2/auditor-free-pro-windows-x64-setup.exe) · [SHA-256](https://github.com/Allannoo/ai-project-auditor/releases/download/v1.0.0-free-pro.2/auditor-free-pro-windows-x64-setup.exe.sha256) · [**Portable ZIP**](https://github.com/Allannoo/ai-project-auditor/releases/download/v1.0.0-free-pro.2/auditor-free-pro-windows-x64.zip) · [SHA-256](https://github.com/Allannoo/ai-project-auditor/releases/download/v1.0.0-free-pro.2/auditor-free-pro-windows-x64.zip.sha256)

[v1.0.0-free-pro.2](https://github.com/Allannoo/ai-project-auditor/releases/tag/v1.0.0-free-pro.2) · [Установка / Setup](PRO.md) · [MCP](mcp.example.json) · [Что нового / Release notes](RELEASE.md)

Проверьте, достаточно ли подтверждений для выпуска приложения. Просмотрите замечания, привязанные к файлам, и отметьте критерии, по которым ещё нужны результаты проверок.

Check whether a project has enough evidence for release. Review findings linked to files and identify which criteria still need supporting results.

![AI Project Auditor · Отчёт по примеру / Example report](walkthrough/preview-ru.png)

[English screenshot](walkthrough/preview-en.png) · [Отчёт на русском](walkthrough/report-ru.html) · [English report](walkthrough/report-en.html) · [Файлы примера / Sample inputs](walkthrough/)

## Условия использования · Availability

**Сейчас инструмент бесплатен для использования.** В этом выпуске Pro включена без регистрации, подписки или ключа. Если появятся платные версии, этот выпуск сохранит доступ к Pro. Условия использования приведены в `LICENSE.txt`.

**Currently free to use.** This release includes Pro without registration, a subscription or a key. Future paid versions will not disable Pro in this build. See `LICENSE.txt` for usage terms.

## Первые шаги · Quick start

1. Сверьте SHA-256 и запустите установщик или распакуйте ZIP в новую папку. Нужен .NET Framework 4.7.2 или новее. Python включён.
2. Откройте `AI Project Auditor` через меню «Пуск» или запустите `Start.exe`. При необходимости программа предложит установить Microsoft Visual C++ x64 с вашего согласия.
3. Для первого отчёта откройте PowerShell в папке программы и выполните команду ниже. Она использует файлы из комплекта.

1. Check SHA-256 and run the installer or extract the ZIP to a fresh folder. Requires .NET Framework 4.7.2 or later. Python is bundled.
2. Use the Start menu shortcut or run `Start.exe`. If Microsoft Visual C++ x64 is needed, the launcher asks before installing it.
3. For a first report, open PowerShell in the application folder. Run the command below with `--lang en` for English. It uses bundled inputs.

```powershell
.\auditor.cmd scan --root sample --pro --format html --output report.html --lang ru
```

Откройте `report.html` в браузере. Для повторного запуска укажите новое имя файла.

Open `report.html` in a browser. Use a new filename on each run.

### Для агентов · For agents

`.\Start.exe --check` выводит JSON локально. При обычном запуске окна программа проверяет GitHub не чаще раза в сутки. Установка обновлений остаётся за вами. Для отключения проверки выполните `.\Update.exe --disable`. CLI и MCP работают без автоматической проверки.

`.\Start.exe --check` returns local JSON. The desktop launcher checks GitHub at most once a day. You choose whether to install updates. Run `.\Update.exe --disable` to opt out. CLI and MCP skip automatic checks.

## Разбор примера · Walkthrough

В расчёте доставки не реализован международный тариф. Есть тесты промежуточной суммы, но нет результатов проверки всего приложения. В отчёте видно, какие критерии остались без подтверждения. Итоговое решение принимает владелец.

The sample shop lacks international delivery rates. It has subtotal tests but no evidence of an end-to-end run. Review the unchecked criteria. Release approval remains a human decision.

Для воспроизведения скачайте [папку примера](walkthrough/). Откройте в ней PowerShell и замените путь к программе на свой. Полные HTML-отчёты можно скачать и открыть локально.

To reproduce the screenshots, download [the sample files](walkthrough/) and open PowerShell in that folder. Adjust the tool path for your installation. Download the HTML files to view the interactive reports locally.

```powershell
& 'C:\Tools\auditor\auditor.cmd' scan --root shop --pro --format html --output review.html --lang en
```

## Обратная связь · Feedback

[Сообщить о проблеме / Open an issue](https://github.com/Allannoo/ai-project-auditor/issues). Укажите версию программы, версию Windows и шаги для воспроизведения. Прикладывайте только синтетические данные. Не отправляйте токены, исходный код закрытых проектов или реальные отчёты.

Include the app version, Windows version and reproduction steps. Use synthetic data only. Keep credentials, private code and production reports out of issues.
