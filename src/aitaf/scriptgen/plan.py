"""Structured automation plan the model must return (FR-14, FR-16, NFR-10).

Names are restricted to simple identifiers, so a model reply can never smuggle
code into a file name, class name or function name. Everything else is data that
templates embed as string literals.
"""

from __future__ import annotations

import re
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

Name = Annotated[str, StringConstraints(pattern=r"^[a-z][a-z0-9_]{0,39}$")]
Text = Annotated[str, StringConstraints(min_length=1, max_length=200)]

NEEDS_TARGET = {"click", "type", "select", "assert_text", "assert_visible"}
NEEDS_VALUE = {"open", "type", "select", "assert_text"}


class StrategySchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    kind: Literal["id", "css", "xpath", "text", "role", "attr"]
    value: Text


class LocatorSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: Name
    primary: StrategySchema
    fallbacks: list[StrategySchema] = Field(default_factory=list, max_length=5)


class StepSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action: Literal["open", "click", "type", "select", "assert_text", "assert_visible"]
    target: Name | None = None
    value: Annotated[str, StringConstraints(max_length=200)] | None = None


class PlanSchema(BaseModel):
    """One page, its named locators, and the steps that use them."""

    model_config = ConfigDict(extra="forbid")

    page: Name
    locators: list[LocatorSchema] = Field(default_factory=list, max_length=30)
    steps: list[StepSchema] = Field(min_length=1, max_length=30)

    @model_validator(mode="after")
    def _steps_are_consistent(self) -> PlanSchema:
        names = [loc.name for loc in self.locators]
        if len(set(names)) != len(names):
            raise ValueError("locator names must be unique")
        for step in self.steps:
            if step.action in NEEDS_TARGET and step.target not in names:
                raise ValueError(f"step '{step.action}' needs a target naming a locator")
            if step.action in NEEDS_VALUE and step.value is None:
                raise ValueError(f"step '{step.action}' needs a value")
            if step.action == "open" and not _is_path(step.value):
                raise ValueError("open needs a path starting with '/' and no host")
        return self


def _is_path(value: str | None) -> bool:
    if not value:
        return False
    return value.startswith("/") and "://" not in value and ".." not in value


_KINDS = {"id", "css", "xpath", "text", "role", "attr"}
_ALIASES = {"data-qa", "data_qa", "dataqa", "testid", "data-testid", "data_testid"}


def _identifier(value: str) -> str:
    """A model name as a plain identifier: lower case, one underscore between words."""
    text = re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")
    if not text:
        return value
    return (text if text[0].isalpha() else f"e_{text}")[:40]


def _strategy(item: Any) -> Any:
    """``"id=x"`` becomes ``{"kind": "id", "value": "x"}``; a data-qa kind becomes an xpath."""
    if isinstance(item, str):
        kind, sep, value = item.partition("=")
        kind = kind.strip().lower()
        if not (sep and value.strip() and (kind in _KINDS or kind in _ALIASES)):
            return item
        item = {"kind": kind, "value": value.strip()}
    if isinstance(item, dict):
        kind = str(item.get("kind", "")).lower()
        raw = item.get("value")
        if kind in _ALIASES and isinstance(raw, str):
            xpath = raw if raw.startswith(("/", "(")) else f"//*[@data-qa='{raw}']"
            return {"kind": "xpath", "value": xpath}
    return item


def normalise_plan(data: dict[str, Any]) -> dict[str, Any]:
    """Repair harmless format variants of a model's plan before the strict schema check.

    A small model often writes a locator as ``"id=add-backpack"`` instead of an object, uses
    ``data-qa`` as a strategy kind, or names locators with hyphens or capitals. These are the
    cause of most rejected plans, not of wrong plans. Only the form is repaired; the strict
    schema, the page catalogue check and the static validator still decide (NFR-10).
    """
    out = dict(data)
    locators = data.get("locators")
    if isinstance(locators, list):
        fixed: list[Any] = []
        for loc in locators:
            if isinstance(loc, dict):
                loc = dict(loc)
                if isinstance(loc.get("name"), str):
                    loc["name"] = _identifier(loc["name"])
                if "primary" in loc:
                    loc["primary"] = _strategy(loc["primary"])
                if isinstance(loc.get("fallbacks"), list):
                    loc["fallbacks"] = [_strategy(f) for f in loc["fallbacks"]]
            fixed.append(loc)
        out["locators"] = fixed
    steps = data.get("steps")
    if isinstance(steps, list):
        out["steps"] = [_step(s) for s in steps]
    return out


def _step(step: Any) -> Any:
    """Drop a blank target (the model writes one for ``open``); turn the others into names."""
    if not isinstance(step, dict) or not isinstance(step.get("target"), str):
        return step
    fixed = dict(step)
    if fixed["target"].strip():
        fixed["target"] = _identifier(fixed["target"])
    else:
        del fixed["target"]
    return fixed
