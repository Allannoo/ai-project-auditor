# AI Project Auditor

**Windows x64** · **Pro бесплатно / Free Pro** · CLI · MCP

[**Скачать / Download Windows x64**](https://github.com/Allannoo/ai-project-auditor/releases/download/v1.0.0-free-pro.1/auditor-free-pro-windows-x64.zip) · [SHA-256](https://github.com/Allannoo/ai-project-auditor/releases/download/v1.0.0-free-pro.1/auditor-free-pro-windows-x64.zip.sha256) · [v1.0.0-free-pro.1](https://github.com/Allannoo/ai-project-auditor/releases/tag/v1.0.0-free-pro.1) · [Установка / Setup](PRO.md) · [MCP](mcp.example.json) · [Что нового / Release notes](RELEASE.md)

Проверьте, достаточно ли подтверждений для выпуска приложения. Просмотрите замечания, привязанные к файлам, и отметьте критерии, по которым ещё нужны результаты проверок.

Check whether a project has enough evidence for release. Review findings linked to files and identify which criteria still need supporting results.

![AI Project Auditor · Отчёт по примеру / Example report](walkthrough/preview-ru.png)

[English screenshot](walkthrough/preview-en.png) · [Отчёт на русском](walkthrough/report-ru.html) · [English report](walkthrough/report-en.html) · [Файлы примера / Sample inputs](walkthrough/)

## Условия использования · Availability

**Сейчас инструмент бесплатен для использования.** В этом выпуске Pro включена без регистрации, подписки или ключа. Если появятся платные версии, этот выпуск сохранит доступ к Pro. Условия использования программы входят в архив.

**Currently free to use.** This release includes Pro without registration, a subscription or a key. Future paid versions will not disable Pro in this build. Usage terms are included in the archive.

## Первый отчёт · First report

Скачайте `auditor-free-pro-windows-x64.zip` в [Releases](https://github.com/Allannoo/ai-project-auditor/releases/tag/v1.0.0-free-pro.1), проверьте контрольную сумму и распакуйте в отдельную папку. Откройте в ней PowerShell. Команда использует файлы из комплекта. Для английского отчёта замените `ru` на `en`.

Get the Windows ZIP from Releases, verify its checksum and extract it to a new folder. Open PowerShell there. This command uses bundled inputs. Replace `ru` with `en` for English.

```powershell
.\auditor.cmd scan --root sample --pro --format html --output report.html --lang ru
```

Откройте `report.html` в браузере. Для повторного запуска укажите новое имя файла.

Open `report.html` in a browser. Use a new filename on each run.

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
