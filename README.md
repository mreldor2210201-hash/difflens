# DiffLens — Visual UI reviews for Claude

**See what changed. Review what matters.**

[Try the web demo](https://mreldor2210201-hash.github.io/difflens/demo.html) · [Download the Claude skill (ZIP)](./difflens.zip?raw=true) · [Русский](#на-русском) · [MIT license](./LICENSE)

Turn two screenshots into an interactive, offline before/after report. DiffLens helps frontend developers, designers and QA teams review redesigns and spot visual regressions without uploading screenshots to a separate comparison service.

## What you get

| Feature | Why it helps |
| --- | --- |
| Draggable before/after slider | Compare the same screen in two versions |
| Pixel difference map | Highlight changed pixels and adjust sensitivity |
| Changed-area percentage | Measure how much of the screen changed, not its quality |
| Portable HTML report | Open and share the result offline |
| Claude-guided visual review | Identify important differences and suggested checks |

No third-party runtime packages are needed for the Python generator.

## Get started in three steps

1. [Download difflens.zip](./difflens.zip?raw=true), upload it as a custom skill in Claude and enable it.
2. Attach two screenshots of the same dimensions — reference first, candidate second.
3. Ask:

> Compare these checkout screens with DiffLens. Create an offline slider, highlight changes, and flag the three most important visual differences.

For Claude Code, extract the ZIP and copy the skill folder containing SKILL.md into your project's .claude/skills/difflens/ directory. A Claude environment with Python/file execution is required to generate the HTML report.

## Try without Claude

[Download the sample report](./demo.html?raw=true), save it as demo.html, and open it in your browser. Or use the Python generator with Python 3.8+ and a modern browser:

```sh
python3 compare.py before.png after.png review.html
```

Choose a fresh output filename. Use matching dimensions, viewport, scroll position and zoom. Supported inputs: PNG and ordinary JPEG, up to 12 MP and 16,384 pixels per axis. PNG is recommended. Pixels count as changed when any RGB channel differs by more than the selected threshold (default 16); transparent areas are composited on white.

**Privacy:** The report embeds both original images and their metadata. Redact sensitive information before generating a report to share. Scope: visual differences don't prove functional failures or accessibility compliance.

## Quick check

Run `python3 check.py` with Pillow, Playwright and Chromium installed. Set CHROMIUM to the browser executable if needed.

## На русском

DiffLens сравнивает два скриншота интерфейса. В HTML-отчёте можно двигать границу между версиями и подсвечивать изменившиеся пиксели. Отчёт открывается без интернета.

1. [Скачай ZIP для Claude](./difflens.zip?raw=true), загрузи в Skills и включи навык.
2. Прикрепи два снимка одинакового размера в порядке «до» и «после».
3. Напиши: «Сравни экраны через DiffLens, создай HTML с ползунком и покажи три самых важных изменения».

Для генерации отчёта нужен доступ к выполнению Python. Перед публикацией отчёта скрой личные данные на снимках.

## Feedback & contributing

Try it on a UI change and [tell us what worked or what did not](https://github.com/mreldor2210201-hash/difflens/issues). For bugs, include your browser, image dimensions and expected result. Please use synthetic screenshots without private data.

If DiffLens saves you time, consider starring the repository — it helps others discover the project.
