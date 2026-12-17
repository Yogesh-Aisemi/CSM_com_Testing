from pytest import (Page, expect)

def test_add_project(page : Page):
    page.goto("https://chipsafetymanager.tech/login/")
    page.get_by_placeholder("name@aisemi.tech or username").fill("nandini.t@aisemi.tech")
    page.locator("#loginPassword").fill("Nandini@12")
    page.get_by_role("button", name = "Login").click()
    expect(page).to_have_title("Dashboard | CSM")
    page.get_by_text("+ Add Project").click()
    expect(page).to_have_url("https://chipsafetymanager.tech/projects/create/")


def test_csm_dash(page:Page):
    page.goto("https://chipsafetymanager.tech/login/")
    page.get_by_placeholder("name@aisemi.tech or username").fill("nandini.t@aisemi.tech")
    page.locator("#loginPassword").fill("Nandini@12")
    page.get_by_role("button", name = "Login").click()
    expect(page).to_have_title("Dashboard | CSM")
    page.get_by_text("+ Add Project").click()
    page.locator('[name = "project_name"]').fill("Project for Testing Purpose")
    page.get_by_placeholder("Enter Product name").fill("Testing Purpose")
    page.locator("#projectStartDate").fill("2026-11-10")
    page.locator("#projectEndDate").fill("2026-11-25")
    page.get_by_text("Create Project").click()
    expect(page).to_have_url("https://chipsafetymanager.tech/project-options/")
    expect(page.get_by_text("Project for Testing Purpose")).to_be_visible()

def test_csm_duplicate_projects(page:Page):
    page.goto("https://chipsafetymanager.tech/login/")
    page.get_by_placeholder("name@aisemi.tech or username").fill("nandini.t@aisemi.tech")
    page.locator("#loginPassword").fill("Nandini@12")
    page.get_by_role("button", name = "Login").click()
    expect(page).to_have_title("Dashboard | CSM")
    page.get_by_text("+ Add Project").click()
    page.locator('[name = "project_name"]').fill("Project for Testing Purpose")
    page.get_by_placeholder("Enter Product name").fill("Testing Purpose")
    page.locator("#projectStartDate").fill("2026-11-04")
    page.locator("#projectEndDate").fill("2026-11-10")
    page.get_by_text("Create Project").click()
    expect(page.get_by_text("Project name already exists."))

def test_csm_edit_project(page : Page):
    page.goto("https://chipsafetymanager.tech/login/")
    page.get_by_placeholder("name@aisemi.tech or username").fill("nandini.t@aisemi.tech")
    page.locator("#loginPassword").fill("Nandini@12")
    page.get_by_role("button", name = "Login").click()
    expect(page).to_have_title("Dashboard | CSM")
    page.get_by_text("Edit").nth(0).click()
    expect(page.get_by_text("Edit Project")).to_be_visible()
    page.locator('[name = "project_name"]').fill("projectForTestingPurpose")
    page.get_by_text("Update Project").click()

