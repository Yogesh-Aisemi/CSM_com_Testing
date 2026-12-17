from pytest import (Page, expect)
def test_csm_page(page : Page):
    page.goto("https://www.chipsafetymanager.tech")
    page.get_by_role("link", name="Login").click()
    expect(page).to_have_url("https://www.chipsafetymanager.tech/login/")
    expect(page).to_have_title("Login | CSM")

def test_csm_Login(page : Page):
    page.goto("https://www.chipsafetymanager.tech/login/")
    page.get_by_placeholder("name@aisemi.tech or username").fill("nandini.t@aisemi.tech")
    page.locator("#loginPassword").fill("Nandini@12")
    page.get_by_role("button", name = "Login").click()
    expect(page).to_have_url("https://www.chipsafetymanager.tech/dashboard/")

def test_csm_unAuthAccess(page : Page):
    page.goto("https://www.chipsafetymanager.tech/dashboard")
    expect(page).to_have_url("https://www.chipsafetymanager.tech/login/")

def test_csm_Logout(page : Page):
    page.goto("https://www.chipsafetymanager.tech/login/")
    page.get_by_placeholder("name@aisemi.tech or username").fill("nandini.t@aisemi.tech")
    page.locator("#loginPassword").fill("Nandini@12")
    page.get_by_role("button", name = "Login").click()
    expect(page).to_have_url("https://www.chipsafetymanager.tech/dashboard/")
    page.get_by_role("button", name = "Profile menu").click()
    page.get_by_role("link", name = "logout").click()
    expect(page).to_have_url("https://www.chipsafetymanager.tech/login/")
