from zipfile import Path
from pathlib import Path

import pytest

from playwright.sync_api import sync_playwright
import pytest_html
from config import url
@pytest.fixture(scope="session")

def page(request):
    p = sync_playwright().start()
    browser=p.chromium.launch(headless=False)
    context = browser.new_context(ignore_https_errors=True)
    page = context.new_page()

    page.goto(url)
    page.wait_for_load_state("load")
    
    
    yield page

    context.close()
    browser.close()
    p.stop()


# SCREENSHOT

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page:
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)

            file_name = screenshots_dir / f"{item.name}.png"

            page.screenshot(path=str(file_name))

            extra.append(pytest_html.extras.image(str(file_name)))

        report.extra = extra

# SCREEN RECORDING


# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_teardown(item, nextitem):
#     yield

#     # Attach video only for failed tests
#     if item.rep_call.failed:
#         try:
#             # test-results is Playwright's default video folder
#             results_dir = "videos"

#             for root, dirs, files in os.walk(results_dir):
#                 for file in files:
#                     if file.endswith(".webm"):
#                         video_path = os.path.join(root, file)

#                         allure.attach.file(
#                             video_path,
#                             name="Execution Video",
#                             attachment_type=allure.attachment_type.WEBM
#                         )

#         except Exception as e:
#             print(f"Video attachment failed: {e}")

# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     rep = outcome.get_result()

#     setattr(item, "rep_" + rep.when, rep)