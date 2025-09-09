# E-bikes Course Setup Guide

This directory contains automated setup scripts for the Salesforce UI Test Automation course.

## Quick Start

1. **Run the complete setup**:
   ```bash
   python setup/complete_setup.py
   ```

2. **Verify installation**:
   ```bash
   python setup/verify_installation.py
   ```

## Individual Scripts

### `org_setup.py`
Sets up Salesforce org authentication and scratch org creation.

**Usage**:
```bash
python setup/org_setup.py
```

**Features**:
- Checks Salesforce CLI installation
- Validates Dev Hub configuration
- Creates scratch org or authenticates with developer org
- Configures org aliases

### `deploy_ebikes.py`
Deploys the E-bikes sample application to your org.

**Usage**:
```bash
python setup/deploy_ebikes.py [org-alias]
```

**Features**:
- Downloads E-bikes sample app from GitHub
- Deploys metadata using Salesforce CLI
- Imports sample data
- Assigns permission sets
- Provides configuration guidance

### `verify_installation.py`
Verifies that the E-bikes application is properly installed.

**Usage**:
```bash
python setup/verify_installation.py [org-alias]
```

**Features**:
- Tests org connectivity
- Verifies metadata deployment
- Checks sample data import
- Validates permission assignments
- Confirms app accessibility

### `complete_setup.py`
Master script that runs the entire setup process.

**Usage**:
```bash
python setup/complete_setup.py
```

**Features**:
- Interactive setup wizard
- Prerequisites checking
- Error handling and retry logic
- Progress tracking
- Final configuration guidance

## Prerequisites

- Python 3.8 or higher
- Git
- Salesforce CLI
- Internet connection
- Salesforce Developer Edition org or Dev Hub access

## Environment Configuration

Configuration files are stored in `framework/config/`:
- `environments.json` - Org and test settings
- `environment.py` - Configuration management classes

## Troubleshooting

### Common Issues

1. **Salesforce CLI not found**
   - Install from: https://developer.salesforce.com/tools/salesforcecli
   - Verify with: `sf version`

2. **Dev Hub not enabled**
   - Log into your Developer Edition org
   - Go to Setup → Dev Hub → Enable

3. **Permission errors**
   - Ensure you have System Administrator rights
   - Check that permission sets exist in the org

4. **Network issues**
   - Check internet connection
   - Verify firewall/proxy settings

### Manual Verification Steps

If automated verification fails, manually check:

1. **Org Access**: `sf org open`
2. **App Launcher**: Look for "E-Bikes" app
3. **Sample Data**: Navigate to Products tab, should see bike inventory
4. **Components**: Product Explorer page should load with filters

## Support

For course-related issues, refer to the main course documentation or contact your instructor.