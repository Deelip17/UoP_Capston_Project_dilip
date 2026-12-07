"""The tolerant plan reader and the readable schema errors (FR-12, FR-14, NFR-10).

A small model often gets the form of a plan wrong, not its content: a locator written as
``"id=add-backpack"``, ``data-qa`` as a strategy kind, hyphens in names, a blank target on an
``open`` step, a reply wrapped in a code fence. ``normalise_plan`` repairs those; the strict
schema, the page catalogue and the static validator still decide.
"""

from __future__ import annotations

import json

import pytest

from aitaf.core.errors import LlmValidationError
from aitaf.core.masking import validate_llm_json
from aitaf.scriptgen.plan import PlanSchema, normalise_plan

LOOSE = {
    "page": "shop",
    "locators": [
        {
            "name": "Add-Backpack",
            "primary": "id=add-backpack",
            "fallbacks": [
                {"kind": "css", "value": "button.btn-add"},
                {"kind": "data-qa", "value": "//button[@data-qa='add-bp']"},
                "text=Add Backpack to cart",
            ],
        }
    ],
    "steps": [
        {"action": "open", "target": "", "value": "/products"},
        {"action": "click", "target": "Add-Backpack"},
    ],
}


@pytest.mark.blackbox
def test_loose_plans_become_valid_plans_with_the_same_meaning() -> None:
    plan = validate_llm_json(json.dumps(LOOSE), PlanSchema, prepare=normalise_plan)
    locator = plan.locators[0]
    assert locator.name == "add_backpack"
    assert (locator.primary.kind, locator.primary.value) == ("id", "add-backpack")
    assert [(f.kind, f.value) for f in locator.fallbacks] == [
        ("css", "button.btn-add"),
        ("xpath", "//button[@data-qa='add-bp']"),
        ("text", "Add Backpack to cart"),
    ]
    assert plan.steps[0].target is None and plan.steps[1].target == "add_backpack"


@pytest.mark.blackbox
def test_the_same_plan_without_the_reader_is_rejected_with_the_failing_fields() -> None:
    with pytest.raises(LlmValidationError) as raised:
        validate_llm_json(json.dumps(LOOSE), PlanSchema)
    message = str(raised.value)
    assert "6 errors" in message and "locators.0.name" in message and "and 2 more" in message
    assert "Add-Backpack" not in message  # the model's own text is not echoed back


@pytest.mark.whitebox
def test_a_valid_plan_is_unchanged_and_wrong_content_is_still_rejected() -> None:
    strict = {
        "page": "shop",
        "locators": [{"name": "go", "primary": {"kind": "id", "value": "go"}, "fallbacks": []}],
        "steps": [{"action": "click", "target": "go"}],
    }
    assert normalise_plan(strict) == strict
    missing_target = {**strict, "steps": [{"action": "assert_text", "value": "x"}]}
    with pytest.raises(LlmValidationError, match="needs a target"):
        validate_llm_json(json.dumps(missing_target), PlanSchema, prepare=normalise_plan)


@pytest.mark.whitebox
def test_a_code_fence_is_accepted_only_when_asked_for() -> None:
    fenced = "```json\n" + json.dumps({"a": 1}) + "\n```"
    from pydantic import BaseModel

    class Small(BaseModel):
        a: int

    assert validate_llm_json(fenced, Small, strip_fences=True).a == 1
    with pytest.raises(LlmValidationError, match="not valid JSON"):
        validate_llm_json(fenced, Small)


@pytest.mark.blackbox
def test_extra_step_arguments_are_not_written_into_the_script() -> None:
    """D-012: a click with a value or an open with a target gave scripts that raised a TypeError."""
    from test_scriptgen import make_case  # type: ignore[import-not-found]

    from aitaf.scriptgen import templates

    plan = PlanSchema.model_validate(
        {
            "page": "shop",
            "locators": [{"name": "go", "primary": {"kind": "id", "value": "go"}, "fallbacks": []}],
            "steps": [
                {"action": "open", "target": "go", "value": "/"},
                {"action": "click", "target": "go", "value": "ignored"},
                {"action": "assert_visible", "target": "go", "value": "ignored"},
                {"action": "type", "target": "go", "value": "text"},
            ],
        }
    )
    source = templates.render_test("playwright", make_case(), plan, "t", "m", "sg-v3")
    assert "screen.open('/')" in source
    assert "screen.click('go')" in source and "screen.assert_visible('go')" in source
    assert "screen.type('go', 'text')" in source and "ignored" not in source
