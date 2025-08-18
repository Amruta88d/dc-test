import logging
import pytest
import pytest_html

# ✅ Configure basic logging for the test run
def pytest_configure(config):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )

# ✅ This will be called only if pytest-html plugin is available
@pytest.hookimpl(tryfirst=True)
def pytest_html_results_summary(prefix, summary, postfix):
    from _pytest.config import Config

    prefix.extend([
        pytest_html.extras.html("<p style='color: green;'>Test run summary by QA team</p>")
    ])