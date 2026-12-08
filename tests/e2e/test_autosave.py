"""Plan F3: browser autosave (manuscript 4.3.1; Doc 7 S-01, §7). An edit is kept in local storage;
after a reload S-01 offers it, and a restored Project is the edited one, still unsaved. Discard asks
first and removes the draft."""

from __future__ import annotations

from collections.abc import Callable

from flows import create_project, step
from playwright.sync_api import Dialog, Page, expect

DRAFT = "localStorage.getItem('mgapp-draft')"


def _edit_and_reload(page: Page, base: str) -> None:
    create_project(page, base, {"nominal_voltage_kv": 0.4}, name="Autosave project")
    step(page, "Network")
    page.get_by_label("Bus id", exact=True).fill("B1")
    page.get_by_role("button", name="Add bus").click()
    page.wait_for_function(f"({DRAFT} ?? '').includes('\"B1\"')")
    page.on("dialog", lambda d: d.accept())  # the unsaved-changes guard on reload
    page.reload()
    page.goto(base + "/")


def test_f3_reload_offers_the_draft_and_restores_it_unsaved(
    server: Callable[[str], str], page: Page
) -> None:
    _edit_and_reload(page, server("default"))
    offer = page.get_by_role("region", name="Unsaved work")
    expect(offer).to_contain_text("Autosave project")
    offer.get_by_role("button", name="Restore unsaved work").click()
    expect(page.get_by_test_id("project-name")).to_contain_text("Autosave project")
    expect(page.get_by_test_id("project-name")).to_contain_text("*unsaved")
    step(page, "Network")
    expect(page.get_by_role("button", name="Inspect B1")).to_be_visible()


def test_f3_discard_asks_then_removes_the_draft(server: Callable[[str], str], page: Page) -> None:
    _edit_and_reload(page, server("default"))
    page.get_by_role("region", name="Unsaved work").get_by_role("button", name="Discard").click()
    page.get_by_role("dialog").get_by_role("button", name="Delete", exact=True).click()
    expect(page.get_by_role("region", name="Unsaved work")).to_have_count(0)
    assert page.evaluate(DRAFT) is None


def test_f3_example_is_not_autosaved_and_leaving_it_asks_first(
    server: Callable[[str], str], page: Page
) -> None:
    # Example mode is never autosaved (plan F3), so the unsaved-changes guard is what keeps it.
    page.goto(server("default") + "/")
    page.get_by_role("button", name="Open example D2-LR:").click()
    page.wait_for_url("**/workspace/")
    expect(page.get_by_test_id("project-name")).to_contain_text("*unsaved")
    assert page.evaluate(DRAFT) is None
    asked: list[str] = []

    def stay(d: Dialog) -> None:
        asked.append(d.type)
        d.dismiss()

    page.on("dialog", stay)
    page.close(run_before_unload=True)
    expect(page.get_by_test_id("project-name")).to_contain_text("Guided example D2-LR")
    assert asked == ["beforeunload"]
