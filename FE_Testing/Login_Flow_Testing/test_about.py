from playwright.sync_api import Page,expect

def test_check_url(page:Page):
    page.goto("https://chipsafetymanager.tech/about/")
    heading=page.get_by_role("heading",name="About")
    expect(heading).to_be_visible()

def test_project_url(page:Page):
    page.goto("https://chipsafetymanager.tech/")
    page.get_by_role("link",name="Projects").click()
    expect(page).to_have_url("https://chipsafetymanager.tech/login/")

def test_second_about_url(page:Page):
    page.goto("https://chipsafetymanager.tech/")
    page.get_by_role("link",name="About").last.click()
    expect(page).to_have_url('https://chipsafetymanager.tech/about/')

def test_second_help_url(page:Page):
    page.goto("https://chipsafetymanager.tech/")
    page.get_by_role("link",name="Help").nth(1).click()
    expect(page).to_have_url("https://chipsafetymanager.tech/help/")

def test_user_guide(page:Page):
    page.goto("https://chipsafetymanager.tech/")
    page.get_by_role("link",name="User Guide").click()
    expect(page).to_have_url("https://chipsafetymanager.tech/help/")