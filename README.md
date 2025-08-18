# Project Overviwew: 
- Description: This project consists of 4 test cases in "tests" folder to test the form: https://qa-practice.netlify.app/bugs-form
```
1. Test case: test_checkbox.py 
    This validates and verifies the click action for checkbox on the form

2. Test case: test_form_fields.py
    This test case validates the pass and fail of form submission for mandatory fields

3. Test case: test_form_navigation.py
    This test case validates the form navigation for user's "Submit" action

4. Test case: test_page_loading.py
    This test case verifies page loading for valid and invalid URL

Automated final report generated can be seen at: html_report/report.html
```

- Prerequisits:
  Node version 20 and above
  Python version 3.8 and above
  Insatll playwright

## Installation steps:

1. Clone the repo
```bash
git clone https://github.com/Amruta88d/dc-test.git
cd dc-test
```

2. Install Dependencies
```
pip3 install -r requirements.txt
```

3. Install playwright for chromium 
```
playwright install 
```

4. To run the test and generate html report
```
pytest tests --html=report.html
```

5. Open HTML report
```
open report.html
```