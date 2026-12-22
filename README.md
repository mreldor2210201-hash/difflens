# DiffLens

[**Download the Claude skill**](./difflens.zip?raw=true) · [Русский](#на-русском) · [MIT](./LICENSE)

**Give Claude two screenshots. Get a draggable before/after review you can open offline.**

Review a redesign, compare a mockup with a shipped screen, or find a subtle spacing regression. Switch from the slider to a pink change map and tune the threshold to filter out small color shifts.

[Try the sample](demo.html) · Download the HTML and open it locally.

## Try it with Claude

Download [difflens.zip](./difflens.zip?raw=true) above. Keep it zipped for Claude. Upload the ZIP as a custom skill and enable it. For Claude Code, unzip the download and copy the contents of the difflens folder to `.claude/skills/difflens/` in your project.

Attach two screenshots and ask:

> Compare these checkout screens with DiffLens. The first is the reference. Give me an offline slider and flag anything that could make checkout harder.

> Сравни два скриншота в DiffLens. Покажи, что изменилось, и объясни, что стоит исправить первым.

## Run without Claude

From the skill folder, with Python 3.8+ and a modern browser:

```sh
python3 compare.py before.png after.png review.html
```

Use a fresh output filename. The generator needs no third-party packages. The browser computes the percentage of pixels where at least one RGB channel differs by more than the threshold (default 16 out of 255). Transparent areas are composited on white.

Use matching dimensions, scroll positions and zoom. PNG and ordinary JPEG captures up to 12 MP and 16,384 px per axis are supported. Prefer PNG. Different fonts, timestamps and compression can all light up the map. Read the percentage as area changed, not severity.

**Privacy** · The generated report contains both original images, including their metadata. Redact sensitive content before generating a report for other people.

## Quick check

Run `python3 check.py` from this folder with Pillow, Playwright and Chromium installed. Set CHROMIUM to your browser executable if needed.


## На русском

DiffLens сравнивает два скриншота. В HTML-отчёте можно двигать границу между версиями и подсвечивать изменившиеся пиксели. Отчёт открывается без интернета.

1. [Скачай ZIP для Claude](./difflens.zip?raw=true) и загрузи его в раздел Skills. Включи навык.
2. Прикрепи два снимка одинакового размера в порядке «до» и «после».
3. Напиши «Сравни экраны через DiffLens, создай HTML с ползунком и покажи три самых важных изменения».

Для создания отчёта нужен доступ к выполнению Python. В отчёт входят оба исходных снимка. Перед отправкой другим людям скрой личные данные на скриншотах.

## Contributing

Found a comparison that looks wrong? Open an issue with your browser, image sizes and expected result. Use synthetic screenshots without personal data.
