# Salesforce UI Test Automation Course Plan (Python Focus)

## Course Structure & Content

### Module 1: Salesforce UI Testing Fundamentals
- Salesforce Lightning vs Classic UI considerations
- Understanding Salesforce DOM structure and Shadow DOM
- Locator strategies specific to Salesforce applications
- Test environment setup and sandbox management
  - **Prerequisites**: `setup/prerequisites.md` (Developer Edition org, Dev Hub, CLI installation)
  - Automated org setup and e-bikes application installation SFDX/SF CLI
    - **Setup Scripts**: `setup/complete_setup.py` (master script)
    - **Org Creation**: `setup/org_setup.py` (scratch orgs, dev orgs)
    - **App Deployment**: `setup/deploy_ebikes.py` (metadata, data, permissions)
    - **Verification**: `setup/verify_installation.py` (end-to-end validation)

### Module 2: Python Test Framework Setup
- Python testing ecosystem (pytest, unittest)
- Selenium WebDriver setup for Salesforce
- Page Object Model implementation
- Configuration management (environments, credentials)
- Leveraging CumulusCI patterns and utilities

### Module 3: Building the E-bikes Test Framework (6-8 hours)
- Project structure following CumulusCI conventions
- Base page classes and common utilities
- Salesforce-specific automation challenges and solutions:
  - Handling dynamic IDs and Lightning components
  - Wait strategies for Salesforce page loads
  - Frame switching and modal handling
  - Authentication flows automation
  - Error handling and recovery patterns
- E-bikes application page objects (Product Explorer, Reseller Orders, Experience Cloud)
- Test data management and setup/teardown
- Advanced automation techniques integrated throughout:
  - Parallel test execution
  - Screenshot and video capture on failures
  - Integration with Salesforce APIs for test data cleanup
  - Performance monitoring during UI tests

## 10 E-bikes Test Scenarios (Based on Actual Salesforce App)

### Simple Test Cases
1. **User Login Validation** - Verify successful login to Lightning app
2. **Product Explorer Display** - Validate bike inventory loads in Product Explorer with filters
3. **Product Search & Filter** - Use product filters to find specific bike models

### Intermediate Test Cases
4. **Product Detail View** - Click on bike tile → verify specifications and similar products display
5. **Reseller Order Creation** - Navigate to orders → create new reseller order
6. **Add Products to Order** - Drag and drop bikes from Product Explorer into reseller order
7. **Order Item Management** - Edit quantities and prices in reseller order, remove items

### Advanced Test Cases
8. **Complete Order Workflow** - Create order → add multiple products → modify quantities → save order
9. **Customer Case Creation** - Create support case via Experience Cloud site → verify in Lightning app → API cleanup to delete case
10. **New Product Record Creation** - Create new bike product via Lightning app → verify in Product Explorer → API cleanup to delete product

## Project Structure
```
saleforce-ebikes-automation/
├── setup/                   # Automated setup scripts
│   ├── complete_setup.py    # Master setup script
│   ├── org_setup.py        # Org creation and auth
│   ├── deploy_ebikes.py    # E-bikes app deployment
│   ├── verify_installation.py # Installation verification
│   ├── requirements.txt    # Python dependencies
│   └── README.md           # Setup guide
├── tests/
│   ├── ui/
│   │   ├── pages/          # Page Objects (ProductExplorer, ResellerOrders, etc.)
│   │   ├── flows/          # End-to-end workflows
│   │   └── components/     # Lightning component classes
├── framework/
│   ├── core/               # Base classes, utilities
│   ├── data/               # Test data factories
│   ├── api/                # Salesforce API cleanup utilities
│   └── config/             # Environment configurations
│       ├── environments.json # Org and test settings
│       └── environment.py  # Configuration management
└── reports/                # Test execution reports
```

## Key Learning Outcomes
- Master Python-based Salesforce UI automation
- Implement robust Page Object Model patterns
- Handle Salesforce-specific challenges (dynamic IDs, Lightning components)
- Integrate UI tests with Salesforce APIs for data management
- Build maintainable test frameworks following CumulusCI best practices

## Course Deliverables
1. **Python-based Selenium framework** with CumulusCI patterns
2. **E-bikes application test suite** covering 10 progressive scenarios
3. **Reusable component library** for Salesforce UI elements
4. **API integration utilities** for test data cleanup
5. **Comprehensive setup and execution guides**