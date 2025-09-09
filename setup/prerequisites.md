# Prerequisites for Salesforce E-bikes UI Automation Course

Before running the automated setup scripts, you need to complete these one-time prerequisites.

## 1. Create Salesforce Developer Edition Org

### Step 1: Sign Up for Developer Edition
1. Go to https://developer.salesforce.com/signup
2. Fill out the registration form:
   - **Name**: Your full name
   - **Email**: Use a valid email address
   - **Company**: Can use "Personal" or your actual company name
   - **Country/Region**: Select your location
   - **Role**: Choose "Developer" or "Student"
3. Check "I have read and agree to the Master Subscription Agreement"
4. Click "Sign me up"

### Step 2: Verify Your Email
1. Check your email for verification message from Salesforce
2. Click the verification link in the email
3. Set your password when prompted (use a strong password)
4. Complete any additional setup steps

### Step 3: Enable Dev Hub (Required for Course)
1. Log into your new Developer Edition org
2. Click the gear icon (⚙️) in the top right → **Setup**
3. In the Quick Find box, search for "**Dev Hub**"
4. Click "**Dev Hub**" in the search results
5. Toggle "**Enable Dev Hub**" to **ON**
6. Click "**Save**"

> ⚠️ **Important**: Dev Hub is required to create scratch orgs for the course. Without it, the automated setup will fail.

## 2. Install System Requirements

### Python 3.8 or Higher
**Check if installed**:
```bash
python3 --version
```

**Install if needed**:
- **macOS**: `brew install python3` or download from python.org
- **Windows**: Download from python.org
- **Linux**: `sudo apt install python3` (Ubuntu/Debian)

### Git
**Check if installed**:
```bash
git --version
```

**Install if needed**:
- **macOS**: `brew install git` or download from git-scm.com
- **Windows**: Download from git-scm.com
- **Linux**: `sudo apt install git` (Ubuntu/Debian)

### Salesforce CLI
**Check if installed**:
```bash
sf version
```

**Install if needed**:
1. Go to https://developer.salesforce.com/tools/salesforcecli
2. Download the installer for your operating system
3. Follow the installation instructions
4. Restart your terminal/command prompt

## 3. Authenticate Salesforce CLI with Dev Hub

After installing Salesforce CLI and enabling Dev Hub:

```bash
# Connect your CLI to the Dev Hub org
sf org login web --set-default-dev-hub
```

This will:
- Open your browser to Salesforce login
- Log in with your Developer Edition org credentials
- Authorize the CLI to access your org
- Set it as the default Dev Hub for creating scratch orgs

## 4. Verify Prerequisites

Run these commands to verify everything is properly installed:

```bash
# Check Python
python3 --version

# Check Git
git --version

# Check Salesforce CLI
sf version

# Check Dev Hub authentication
sf org list --json
```

The last command should show your Developer Edition org with `"isDevHub": true`.

## 5. Download Course Materials

```bash
# Clone or download the course repository
git clone <your-course-repo-url>
cd saleforce-ebikes-automation

# Install Python dependencies
pip3 install -r setup/requirements.txt
```

## Troubleshooting

### Common Issues

**1. "sf command not found"**
- Restart your terminal after installing Salesforce CLI
- Check that CLI is in your system PATH

**2. "Dev Hub not enabled"**
- Make sure you're in the right org (Developer Edition)
- You need System Administrator permissions
- Try logging out and back into Setup

**3. "Authentication failed"**
- Clear browser cache and try again
- Use incognito/private browsing mode
- Check that popup blockers aren't interfering

**4. Python/Git not found**
- Verify installation completed successfully
- Restart terminal to refresh PATH
- Use full paths if needed (`/usr/bin/python3`)

### Need Help?

- **Salesforce CLI**: https://developer.salesforce.com/docs/atlas.en-us.sfdx_setup.meta/sfdx_setup/
- **Developer Org**: https://trailhead.salesforce.com/content/learn/modules/trailhead_playground_management
- **Dev Hub**: https://developer.salesforce.com/docs/atlas.en-us.sfdx_dev.meta/sfdx_dev/sfdx_setup_enable_devhub.htm

## Ready to Start?

Once all prerequisites are complete, run:
```bash
python setup/complete_setup.py
```

This will automatically set up your scratch org and deploy the E-bikes application for the course.

---

**Time Required**: 15-20 minutes for first-time setup  
**One-time Only**: These steps only need to be done once per machine/account