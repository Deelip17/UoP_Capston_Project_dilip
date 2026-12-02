"""Page flow in script generation: clicks that open pages, the step-order check (D-011).

Defect D-011: generated scripts looked up the buttons of the product list after clicking the
cart link, so 33 of 54 mock scripts failed with "element not found". The catalogue now knows
where a click leads, the prompt says so (sg-v3), and ``check_plan(flow=True)`` rejects a
step that uses an element of a page the browser has left.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from test_scriptgen import (
    BASE_URL,
    HOSTS,
    CapturingProvider,
    make_case,
)
from test_scriptgen import (
    repo as _repo_fixture,
)

from aitaf.core.llm import LlmGateway, LlmRequest
from aitaf.core.storage import InMemoryRepository
from aitaf.scriptgen import PageCatalogue, ScriptGenerator
from aitaf.scriptgen.mock_responder import mock_script_responder
from aitaf.scriptgen.plan import PlanSchema
from aitaf.scriptgen.prompts import (
    PROMPT_VERSION_CATALOGUE,
    PROMPT_VERSION_FLOW,
    build_prompt,
)

repo = _repo_fixture  # the shared in-memory repository fixture
SHOP = Path(__file__).resolve().parents[3] / "data" / "dom" / "shop"

LOCATORS = [
    ("username", "username"),
    ("password", "password"),
    ("login_button", "login-button"),
    ("cart_link", "cart-link"),
    ("add_backpack", "add-backpack"),
    ("remove_backpack", "remove-backpack"),
]


def plan(*steps: tuple[str, str]) -> PlanSchema:
    """A plan on the shop: ("open", "/"), ("click", "cart_link") and so on."""
    return PlanSchema.model_validate(
        {
            "page": "shop",
            "locators": [
                {"name": n, "primary": {"kind": "id", "value": v}, "fallbacks": []}
                for n, v in LOCATORS
            ],
            "steps": [
                {"action": a, "value": t}
                if a == "open"
                else {"action": a, "target": t, "value": "x"}
                for a, t in steps
            ],
        }
    )


LOGIN = (("open", "/"), ("type", "username"), ("type", "password"), ("click", "login_button"))


@pytest.mark.blackbox
def test_links_and_get_forms_open_pages_and_post_forms_are_unknown() -> None:
    catalogue = PageCatalogue.from_snapshots(SHOP)
    by_name = {e.name: e for e in catalogue.elements()}
    assert catalogue.destination(by_name["cart_link"]) == "cart"
    assert catalogue.destination(by_name["checkout_button"]) == "checkout"  # GET form
    assert catalogue.destination(by_name["login_button"]) is None  # POST: unknown
    assert catalogue.destination(by_name["add_backpack"]) is None
    assert catalogue.has_navigation


@pytest.mark.blackbox
def test_the_d011_plan_is_rejected_and_the_corrected_plan_is_accepted() -> None:
    catalogue = PageCatalogue.from_snapshots(SHOP)
    wrong = plan(*LOGIN, ("click", "cart_link"), ("click", "add_backpack"))
    assert catalogue.check_plan(wrong) == []  # sg-v2 could not see the problem
    problems = catalogue.check_plan(wrong, flow=True)
    assert len(problems) == 1
    assert "'add_backpack'" in problems[0] and "page 'cart'" in problems[0]
    right = plan(
        *LOGIN,
        ("click", "add_backpack"),
        ("click", "cart_link"),
        ("assert_visible", "remove_backpack"),
    )
    assert catalogue.check_plan(right, flow=True) == []


@pytest.mark.whitebox
def test_an_unknown_destination_accepts_the_next_page_and_open_resets_the_page() -> None:
    catalogue = PageCatalogue.from_snapshots(SHOP)
    after_login = plan(*LOGIN, ("click", "cart_link"), ("assert_visible", "remove_backpack"))
    assert catalogue.check_plan(after_login, flow=True) == []  # login POST: page unknown
    reopened = plan(
        *LOGIN, ("click", "cart_link"), ("open", "/products"), ("click", "add_backpack")
    )
    assert (
        catalogue.check_plan(reopened, flow=True) == []
    )  # a new open puts the browser on products


@pytest.mark.whitebox
def test_a_catalogue_without_links_has_no_navigation(tmp_path: Path) -> None:
    (tmp_path / "one.html").write_text('<button id="a">go</button>', encoding="utf-8")
    catalogue = PageCatalogue.from_snapshots(tmp_path)
    assert not catalogue.has_navigation
    assert "goes_to" not in catalogue.render_block(flow=True)


@pytest.mark.blackbox
def test_the_flow_prompt_names_the_destination_and_forbids_leaving_a_page() -> None:
    catalogue = PageCatalogue.from_snapshots(SHOP)
    old = build_prompt("Title: x", catalogue.render_block())
    new = build_prompt("Title: x", catalogue.render_block(flow=True), flow=True)
    assert "goes_to=cart" in new and "goes_to=cart" not in old
    assert "Never use an element" in new and "Never use an element" not in old
    assert "may use any element of the" in old and "may use any element of the" not in new


@pytest.mark.blackbox
def test_the_mock_plan_for_the_cart_requirement_is_now_a_valid_flow() -> None:
    catalogue = PageCatalogue.from_snapshots(SHOP)
    case = make_case(
        steps=["Add a product to the cart when the customer selects its add button"],
    )
    record = f"Title: {case.title}\nSteps: {'; '.join(case.steps)}\nExpected: product in the cart"
    prompt = build_prompt(record, catalogue.render_block(flow=True), flow=True)
    answer = mock_script_responder(
        LlmRequest(component="script_generator", prompt_version=PROMPT_VERSION_FLOW, prompt=prompt)
    )
    parsed = PlanSchema.model_validate(json.loads(answer))
    assert catalogue.check_plan(parsed, flow=True) == []
    targets = [s.target for s in parsed.steps if s.target]
    assert targets.index("add_backpack") < targets.index("cart_link")


def reply(*steps: tuple[str, str]) -> str:
    locators = [
        {
            "name": n,
            "primary": {"kind": "id", "value": v},
            "fallbacks": [{"kind": "css", "value": "x"}],
        }
        for n, v in LOCATORS
    ]
    body = {
        "page": "shop",
        "locators": locators,
        "steps": [
            {"action": a, "value": t} if a == "open" else {"action": a, "target": t, "value": "x"}
            for a, t in steps
        ],
    }
    return json.dumps(body)


WRONG = reply(*LOGIN, ("click", "cart_link"), ("click", "add_backpack"))
RIGHT = reply(
    *LOGIN, ("click", "add_backpack"), ("click", "cart_link"), ("assert_visible", "remove_backpack")
)


@pytest.mark.blackbox
def test_a_wrong_page_order_is_re_asked_with_the_reason_and_then_accepted(
    repo: InMemoryRepository, tmp_path: Path
) -> None:
    provider = CapturingProvider(replies=[WRONG, RIGHT])
    generator = ScriptGenerator(
        LlmGateway(provider, repo, call_cap=10),
        repo,
        framework="playwright",
        base_url=BASE_URL,
        allowed_hosts=HOSTS,
        output_dir=tmp_path / "out",
        catalogue=PageCatalogue.from_snapshots(SHOP),
    )
    result = generator.generate([make_case()])
    assert len(provider.prompts) == 2 and "the browser is on page 'cart'" in provider.prompts[1]
    assert not result.rejected and result.scripts[0].prompt_version == PROMPT_VERSION_FLOW


@pytest.mark.whitebox
def test_page_flow_can_be_switched_off_to_reproduce_sg_v2(repo, tmp_path: Path) -> None:
    generator = ScriptGenerator(
        LlmGateway(CapturingProvider(replies=[WRONG]), repo, call_cap=10),
        repo,
        framework="playwright",
        base_url=BASE_URL,
        allowed_hosts=HOSTS,
        output_dir=tmp_path / "out",
        catalogue=PageCatalogue.from_snapshots(SHOP),
        page_flow=False,
    )
    result = generator.generate([make_case()])
    assert not result.rejected  # the wrong order is not noticed, as in sg-v2
    assert result.scripts[0].prompt_version == PROMPT_VERSION_CATALOGUE


@pytest.mark.blackbox
def test_a_plan_that_never_opens_a_page_is_rejected() -> None:
    """The live model sometimes starts with a click or a type: the browser is still empty."""
    catalogue = PageCatalogue.from_snapshots(SHOP)
    no_open = plan(("type", "username"), ("click", "login_button"))
    assert catalogue.check_plan(no_open) == []  # sg-v2 could not see it
    problems = catalogue.check_plan(no_open, flow=True)
    assert problems and "must start with an open step" in problems[0]
    assert catalogue.check_plan(plan(*LOGIN), flow=True) == []
