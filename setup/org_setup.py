#!/usr/bin/env python3
"""
Salesforce Org Setup Script for E-bikes Test Automation Course
Automates the creation and configuration of Salesforce developer orgs.
"""

import subprocess
import sys
import json
import os
from pathlib import Path
from typing import Dict, Optional, Tuple


class SalesforceOrgSetup:
    def __init__(self):
        self.org_alias = "ebikes-course"
        self.dev_hub_alias = "DevHub"
        
    def check_salesforce_cli(self) -> bool:
        """Check if Salesforce CLI is installed and accessible."""
        try:
            result = subprocess.run(['sf', 'version'], capture_output=True, text=True, check=True)
            print(f"✅ Salesforce CLI found: {result.stdout.strip()}")
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("❌ Salesforce CLI not found. Please install from: https://developer.salesforce.com/tools/salesforcecli")
            return False
    
    def check_dev_hub_auth(self) -> bool:
        """Check if Dev Hub is authenticated and enabled."""
        try:
            result = subprocess.run(['sf', 'org', 'list', '--json'], capture_output=True, text=True, check=True)
            orgs = json.loads(result.stdout)
            
            for org in orgs.get('result', {}).get('nonScratchOrgs', []):
                if org.get('isDevHub', False):
                    print(f"✅ Dev Hub found: {org.get('username')}")
                    return True
            
            print("❌ No Dev Hub found. You need to enable Dev Hub in your org.")
            print("📋 Instructions:")
            print("   1. Log into your Developer Edition org")
            print("   2. Go to Setup → Dev Hub")
            print("   3. Enable Dev Hub")
            print("   4. Run: sf org login web --set-default-dev-hub")
            return False
            
        except (subprocess.CalledProcessError, json.JSONDecodeError) as e:
            print(f"❌ Error checking Dev Hub: {e}")
            return False
    
    def create_scratch_org(self, duration_days: int = 30) -> bool:
        """Create a scratch org for the course."""
        try:
            print(f"🚀 Creating scratch org '{self.org_alias}'...")
            
            # Create scratch org definition
            scratch_def = {
                "orgName": "E-bikes Test Automation Course",
                "edition": "Developer",
                "features": ["Communities", "Sites"],
                "settings": {
                    "lightningExperienceSettings": {
                        "enableS1DesktopEnabled": True
                    },
                    "mobileSettings": {
                        "enableS1EncryptedStoragePref2": False
                    }
                }
            }
            
            # Write scratch org definition
            scratch_def_path = Path("config/project-scratch-def.json")
            scratch_def_path.parent.mkdir(exist_ok=True)
            
            with open(scratch_def_path, 'w') as f:
                json.dump(scratch_def, f, indent=2)
            
            # Create scratch org
            cmd = [
                'sf', 'org', 'create', 'scratch',
                '--definition-file', str(scratch_def_path),
                '--alias', self.org_alias,
                '--duration-days', str(duration_days),
                '--set-default'
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            print(f"✅ Scratch org created successfully!")
            print(f"🔗 Org URL: {self._get_org_url()}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to create scratch org: {e.stderr}")
            return False
    
    def setup_developer_org(self) -> bool:
        """Authenticate with an existing developer org."""
        try:
            print("🔐 Setting up authentication with developer org...")
            print("📋 You'll be redirected to login. Please log in and authorize the CLI.")
            
            cmd = ['sf', 'org', 'login', 'web', '--alias', self.org_alias, '--set-default']
            subprocess.run(cmd, check=True)
            
            print(f"✅ Successfully authenticated with org '{self.org_alias}'")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to authenticate: {e}")
            return False
    
    def _get_org_url(self) -> Optional[str]:
        """Get the org URL for the configured alias."""
        try:
            result = subprocess.run(
                ['sf', 'org', 'display', '--target-org', self.org_alias, '--json'],
                capture_output=True, text=True, check=True
            )
            org_info = json.loads(result.stdout)
            return org_info.get('result', {}).get('instanceUrl')
        except:
            return None
    
    def run_setup(self, use_scratch_org: bool = True) -> bool:
        """Run the complete org setup process."""
        print("🎯 Starting Salesforce Org Setup for E-bikes Course")
        print("=" * 50)
        
        # Check prerequisites
        if not self.check_salesforce_cli():
            return False
        
        if use_scratch_org:
            if not self.check_dev_hub_auth():
                return False
            return self.create_scratch_org()
        else:
            return self.setup_developer_org()


def main():
    """Main entry point for org setup."""
    setup = SalesforceOrgSetup()
    
    print("Welcome to the Salesforce E-bikes Course Setup!")
    print("\nChoose your setup option:")
    print("1. Create new scratch org (recommended)")
    print("2. Use existing developer org")
    
    while True:
        choice = input("\nEnter your choice (1 or 2): ").strip()
        if choice in ['1', '2']:
            break
        print("Please enter 1 or 2")
    
    use_scratch = choice == '1'
    success = setup.run_setup(use_scratch_org=use_scratch)
    
    if success:
        print("\n🎉 Org setup completed successfully!")
        print(f"📝 Next step: Run the e-bikes deployment script")
        return 0
    else:
        print("\n❌ Org setup failed. Please check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())