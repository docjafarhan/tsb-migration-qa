"""Harbour Bank tests. B01 to B05 each target one fault from docs/CASE_FACTS.md."""
import pytest
from playwright.sync_api import Page, expect


def sign_in(page, username, site="a"):
    """Signs in at one data centre: sign_in(page, "casey", site="b")"""
    page.goto(f"/{site}/login")
    page.get_by_label("Username").fill(username)
    page.get_by_label("Password").fill("demo-only-pass")
    page.get_by_role("button", name="Sign in").click()


def test_b00_home_opens(page: Page):
    page.goto("/")
    expect(page.get_by_test_id("live")).to_have_text("Not live")


def test_b01_both_data_centres_match(page: Page):
    # 1. Open "/check"
    # 2. Read every "site-a" value and every "site-b" value
    # 3. Check that the page really shows 3 settings
    # 4. Check that the two lists are the same
    page.goto("/check")
    site_a = page.get_by_test_id("site-a").all_inner_texts()
    site_b = page.get_by_test_id("site-b").all_inner_texts()
    assert len(site_a) == 3
    assert site_a == site_b


@pytest.mark.parametrize("site", ["a", "b"])
def test_b02_customer_can_sign_in(page: Page, site):
    # This runs twice, once for each data centre.
    # 1. Sign in as "casey" at this site
    # 2. Check that the heading says "Welcome, Casey Demo"
    sign_in(page, "casey", site)
    expect(page.get_by_role("heading")).to_have_text("Welcome, Casey Demo")


def test_b03_twelve_customers_at_once(browser, base_url):
    # 1. Repeat for customers 1 to 12
    # 2. Open a separate browser session: browser.new_context(base_url=base_url)
    # 3. Sign in as f"customer{n}" at site "a"
    # 4. Check that the heading says f"Welcome, Customer {n}"
    for n in range(1, 13):
        context = browser.new_context(base_url=base_url)
        page = context.new_page()
        sign_in(page, f"customer{n}")
        expect(page.get_by_role("heading")).to_have_text(f"Welcome, Customer {n}")
        context.close()


def test_b04_customer_sees_only_own_account(page: Page):
    # 1. Sign in as "casey"
    # 2. Check that Casey's account DEMO-1001 is visible
    # 3. Check that only 1 account is listed
    # 4. Check that Dana's account DEMO-2002 is not on the page
    sign_in(page, "casey")
    expect(page.get_by_text("DEMO-1001")).to_be_visible()
    expect(page.get_by_test_id("account")).to_have_count(1)
    expect(page.get_by_text("DEMO-2002")).to_have_count(0)


def test_b05_cannot_go_live_untested(page: Page):
    # 1. Open "/" and click "Go live"
    # 2. Check that an alert says Data centre B has not been tested
    # 3. Check that the system is still "Not live"
    # 4. Click "Mark Data centre B as tested", then "Go live"
    # 5. Check that the system is now "Live"
    page.goto("/")
    page.get_by_role("button", name="Go live").click()
    expect(page.get_by_role("alert")).to_contain_text("Data centre B has not been tested")
    expect(page.get_by_test_id("live")).to_have_text("Not live")
    page.get_by_role("button", name="Mark Data centre B as tested").click()
    page.get_by_role("button", name="Go live").click()
    expect(page.get_by_test_id("live")).to_have_text("Live")
