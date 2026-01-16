# Amazon BDD Test Automation Framework

A comprehensive BDD test automation framework for testing Amazon.com e-commerce functionality using Python, Selenium WebDriver, and Behave.

## Project Structure

```
Automation Project/
├── config/
│   └── config.yaml
├── features/
│   ├── steps/
│   │   ├── cart_steps.py
│   │   ├── common_steps.py
│   │   ├── navigation_steps.py
│   │   ├── product_steps.py
│   │   ├── search_steps.py
│   │   └── sort_filter_steps.py
│   ├── environment.py
│   ├── cart.feature
│   ├── navigation.feature
│   ├── product_details.feature
│   ├── search.feature
│   └── sort_and_filter.feature
├── pages/
│   ├── base_page.py
│   ├── cart_page.py
│   ├── home_page.py
│   ├── product_detail_page.py
│   └── search_results_page.py
├── utils/
│   ├── config_manager.py
│   ├── driver_factory.py
│   ├── logger.py
│   └── wait_conditions.py
├── reports/
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.8+
- Chrome browser
- pip

### Installation

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

Run all tests:
```bash
behave
```

Run smoke tests only:
```bash
behave --tags=@smoke
```

Run specific feature:
```bash
behave features/search.feature
```

Run in headless mode:
```bash
HEADLESS=true behave
```

## Configuration

Edit `config/config.yaml` to customize browser, timeouts, and base URL.

---

## Known Test Failures

### Test Execution Summary
- **Passed:** 21 scenarios
- **Failed:** 20 scenarios
- **Total:** 41 scenarios

### Why Some Tests Fail

**These scenarios fail due to Amazon's bot detection and dynamic sponsored content, which would be handled differently in a real test environment with stable test data.**

#### 1. Bot Detection & CAPTCHA
Amazon implements sophisticated bot detection that can:
- Block automated browsers
- Present CAPTCHA challenges
- Throttle or redirect automated requests
- Change page structure for suspected bots

#### 2. Dynamic Sponsored Content
Amazon's search results include:
- Sponsored product listings with different DOM structures
- Dynamically injected advertisements
- Personalized content based on cookies/session
- A/B testing variations that change element locations

#### 3. Locator Instability
Amazon frequently updates their website:
- CSS class names are dynamically generated
- Element IDs change between sessions
- Page layouts vary by region/user segment
- New features are rolled out incrementally

#### 4. Timing Issues
E-commerce sites are highly dynamic:
- AJAX-loaded content may not be immediately available
- Lazy-loaded images and product data
- Infinite scroll implementations
- Real-time inventory/price updates

### Scenarios Most Affected

| Category | Common Failure Reasons |
|----------|----------------------|
| Search | Bot detection blocking search box interaction |
| Sort/Filter | Sponsored products disrupting sort order validation |
| Cart | Dynamic cart elements and AJAX updates |
| Navigation | Menu structure changes and A/B testing |
| Product Details | Variant selectors with dynamic IDs |

### Recommended Solutions for Production

1. **Use Test Accounts**: Work with Amazon's API or test accounts
2. **Mock Services**: Use API mocking for consistent responses
3. **Allowlist Testing**: Request IP allowlisting for test environments
4. **Visual Testing**: Use visual comparison instead of DOM assertions
5. **API Testing**: Supplement UI tests with direct API testing

---

## Technology Stack

- Python 3.x
- Selenium WebDriver
- Behave (BDD framework)
- Page Object Model
- webdriver-manager

## License

This project is for educational and testing purposes only.
