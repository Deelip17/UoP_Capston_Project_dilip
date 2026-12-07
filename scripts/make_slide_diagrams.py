"""Draw the two presentation diagrams (component layers, healing ladder) as PNG files.

Run: ``python scripts/make_slide_diagrams.py``. Output: ``docs/architecture/diagrams/``.
The content follows ``docs/architecture/04_COMPONENT_ARCHITECTURE.md`` (layers, NFR-17) and
``src/aitaf/healing/README.md`` (the healing ladder).
"""

# ruff: noqa: E501  (HTML strings are kept readable, not wrapped)

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[1] / "docs" / "architecture" / "diagrams"
STYLE = """
body{margin:0;background:#fff;font-family:Segoe UI,Arial,sans-serif;color:#1b1b1b}
#d{width:1600px;padding:28px 36px;box-sizing:border-box}
h1{font-size:30px;margin:0 0 4px}
.sub{font-size:18px;color:#555;margin:0 0 18px}
.layer{border:2px solid #9bb7e0;border-radius:12px;padding:12px 16px;margin:10px 0;background:#f4f8fe}
.layer>b{display:block;font-size:17px;color:#2a5aa8;margin-bottom:8px;letter-spacing:.03em}
.row{display:flex;gap:12px;flex-wrap:nowrap}
.box{flex:1;border:2px solid #2a6fd6;border-radius:10px;background:#fff;padding:10px 8px;
text-align:center;font-size:20px;line-height:1.2}
.box small{display:block;font-size:15px;color:#555;margin-top:5px}
.core .box{border-color:#5b8a3c}
.core{background:#f3f9ee;border-color:#a9cc90}.core>b{color:#3f6d26}
.note{font-size:17px;color:#444;margin-top:6px}
.arrow{font-size:30px;align-self:center;color:#2a6fd6}
.step{flex:1;border:2px solid #2a6fd6;border-radius:10px;background:#fff;padding:10px;
text-align:center;font-size:19px;line-height:1.25}
.step small{display:block;font-size:15px;color:#555;margin-top:6px}
.stop{border-color:#b33;background:#fff4f4}
.ok{border-color:#3a7d2a;background:#f1faee}
.num{display:inline-block;background:#2a6fd6;color:#fff;border-radius:50%;width:28px;height:28px;
line-height:28px;font-weight:700;margin-right:6px}
"""

LAYERS = f"""<html><head><style>{STYLE}</style></head><body><div id="d">
<h1>AITAF component architecture</h1>
<p class="sub">Layers and dependencies: components depend only on the core layer; the command line, the pipeline and the dashboard wire them together</p>
<div class="layer"><b>INTERFACE</b><div class="row">
<div class="box">Command line <small>aitaf analyze, generate, review, script, execute, diagnose, report,
dashboard, approve-heal, run</small></div>
<div class="box">Static web pages <small>run report (HTML), dashboard (HTML and charts)</small></div></div></div>
<div class="layer"><b>ORCHESTRATION</b><div class="row">
<div class="box">Pipeline orchestrator <small>aitaf run: calls the same stages a person would type,
with the human approval gate</small></div></div></div>
<div class="layer"><b>COMPONENTS</b><div class="row">
<div class="box">1 Requirement Analyzer<small>analyzer</small></div>
<div class="box">2 Test Case Generator<small>generator</small></div>
<div class="box">3 Script Generator<small>scriptgen</small></div>
<div class="box">4 Execution Engine<small>execution</small></div>
<div class="box">5 Self-Healing Engine<small>healing</small></div>
<div class="box">6 Failure Analyzer<small>diagnosis</small></div>
<div class="box">7 Reporting Engine<small>reporting</small></div>
<div class="box">8 Dashboard<small>dashboard</small></div></div>
<div class="note">The Execution Engine and the Self-Healing Engine talk only through an interface
defined in core (LocatorHealer); components never import each other's internals. The Dashboard reads run data through the Reporting Engine.</div></div>
<div class="layer core"><b>CORE (shared services)</b><div class="row">
<div class="box">Models and errors<small>typed records</small></div>
<div class="box">Masking and validation<small>secrets, injection, schemas</small></div>
<div class="box">LLM gateway<small>mock or OpenAI, retry, cache, audit</small></div>
<div class="box">SQLite repository<small>all records and the audit log</small></div>
<div class="box">Interfaces<small>LocatorHealer</small></div>
<div class="box">Config and logging</div></div>
<div class="note">Only core/llm uses the OpenAI library; only core/storage uses SQLite; only the Execution
Engine uses the browser libraries. An automated import check enforces this on every push.</div></div>
</div></body></html>"""

LADDER = f"""<html><head><style>{STYLE}</style></head><body><div id="d">
<h1>How the Self-Healing Engine repairs a locator</h1>
<p class="sub">A ladder from cheapest to most expensive; the result is only ever a proposal</p>
<div class="row" style="margin:14px 0">
<div class="step"><span class="num">0</span>A test fails<small>element not found at run time;
the page at that moment is saved</small></div><div class="arrow">&#8594;</div>
<div class="step"><span class="num">1</span>Is it a locator failure?<small>assertion failures are real
defects and are left alone</small></div><div class="arrow">&#8594;</div>
<div class="step"><span class="num">2</span>Stored fallbacks<small>try the other saved locators
(id, class, test hook, text)</small></div><div class="arrow">&#8594;</div>
<div class="step"><span class="num">3</span>DOM similarity<small>compare tag, attributes, visible text
and neighbours with the original element; best match above a threshold</small></div><div class="arrow">&#8594;</div>
<div class="step"><span class="num">4</span>Model suggestion<small>off by default; sees a short masked
list of candidates</small></div></div>
<div class="row" style="margin:34px 0 14px">
<div class="step"><b>Validate every candidate</b><small>same role, similar text, same context, suits the action,
and the intent guard: not the opposite action (add or remove, open or close ...)</small></div>
<div class="arrow">&#8594;</div>
<div class="step stop"><b>Rejected</b><small>nothing is proposed; the step still fails
(example: Add Backpack must not become Remove Backpack)</small></div>
<div class="arrow" style="font-size:20px">or</div>
<div class="step ok"><b>Proposed</b><small>stored as a healing event: confidence, strategy,
approved = False</small></div><div class="arrow">&#8594;</div>
<div class="step ok"><b>A person approves</b><small>the stored locator moves to a new version; the old one
stays as a fallback; the script file is updated</small></div></div>
<div class="note">During a run only a temporary copy of the scripts is patched for a re-run; the original
scripts and stored locators change only after approval.</div>
</div></body></html>"""


def render(html: str, name: str) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / name
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=1.5)
        page.set_content(html)
        page.locator("#d").screenshot(path=str(target))
        browser.close()
    return target


def main() -> int:
    for html, name in ((LAYERS, "component_layers.png"), (LADDER, "healing_ladder.png")):
        print(render(html, name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
