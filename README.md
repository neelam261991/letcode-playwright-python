# LetCode UI Test Automation Framework (Playwright + Python)

An end-to-end UI test automation framework built using **Playwright**, **Python**, and **Pytest** following the **Page Object Model (POM)** design pattern. This project automates **32 functional test cases** across 12 core web interaction modules on [LetCode Workspace](https://letcode.in/test).

---

## Tech Stack & Architecture
* **Language:** Python 3.x
* **Automation Tool:** Playwright (`playwright.sync_api`)
* **Test Runner & Assertions:** Pytest & Playwright `expect`
* **Design Pattern:** Page Object Model (POM) for clean separation of locators/page actions and test logic
* **Configuration:** `pytest.ini` (root path resolution) & `conftest.py` (browser context & SSL handling)

---

## Project Structure

```text
letcode-playwright-python/
├── pages/                  # Page Object classes with locators and reusable methods
│   ├── input_page.py
│   ├── button_page.py
│   ├── dropdown_page.py
│   ├── radio_page.py
│   ├── alert_page.py
│   ├── frame_page.py
│   ├── window_page.py
│   ├── elements_page.py
│   ├── table_page.py
│   ├── drag_drop_page.py
│   ├── slider_page.py
│   └── calendar_page.py
├── tests/                  # Pytest test suites mapped to each page module
│   ├── test_input.py
│   ├── test_button.py
│   ├── test_dropdown.py
│   ├── test_radio.py
│   ├── test_alert.py
│   ├── test_frame.py
│   ├── test_window.py
│   ├── test_elements.py
│   ├── test_table.py
│   ├── test_drag_drop.py
│   ├── test_slider.py
│   └── test_calendar.py
├── conftest.py             # Pytest fixtures & browser context configuration
├── pytest.ini              # Pytest root path configuration
└── README.md               # Project documentation
```

---

## Test Coverage (32 Automated Test Cases)

### Part 1: Basic UI Elements (14 Tests)
* **Input Fields (`test_input.py`):** Text entry, keyboard Tab navigation, value retrieval, clearing fields, disabled field verification, and read-only checks.
* **Buttons (`test_button.py`):** Navigation click, bounding box coordinates, CSS color verification, width/height assertions, and button hold/state validation.
* **Dropdowns (`test_dropdown.py`):** Single-select by visible text, multi-select options, iterating through all dropdown values, and selecting by value.
* **Radio & Checkboxes (`test_radio.py`):** Radio selection, mutually exclusive checks, default selected validation, disabled radio checks, and checkbox toggling.

### Part 2: Popups, Frames & Dynamic Elements (10 Tests)
* **Alerts (`test_alert.py`):** Handling browser `dialog` events—Simple alert accept, Confirm alert dismiss, Prompt alert text input, and Modern HTML modal popups.
* **Frames (`test_frame.py`):** Interacting with elements inside an outer `iframe` and nested inner `iframe` using `frame_locator`.
* **Windows / Tabs (`test_window.py`):** Capturing newly opened tabs with `expect_popup()`, validating child tab URLs, and managing multiple browser tabs.
* **Dynamic Elements (`test_elements.py`):** Searching live GitHub profiles and asserting dynamically loaded repository links.

### Part 3: Real-World & Advanced Scenarios (8 Tests)
* **Web Tables (`test_table.py`):** Parsing table price columns to verify calculated totals and locating specific rows to check attendance checkboxes.
* **Drag & Drop (`test_drag_drop.py`):** Dragging source elements onto target drop zones using `drag_to()`.
* **Slider (`test_slider.py`):** Adjusting range sliders via keyboard events and verifying dynamically fetched country lists.
* **Calendar (`test_calendar.py`):** Selecting and updating dates in HTML date inputs and asserting formatted values.

---

## How to Setup & Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd letcode-playwright-python
   ```

2. **Install dependencies and Playwright browsers:**
   ```bash
   pip install pytest playwright pytest-html
   playwright install chromium
   ```

3. **Run all 32 tests (Headless Mode):**
   ```bash
   pytest -v
   ```

4. **Run tests in Headed Mode (with visible browser):**
   ```bash
   pytest -v --headed
   ```

5. **Generate a standalone HTML Execution Report:**
   ```bash
   pytest --html=report.html --self-contained-html
   ```
