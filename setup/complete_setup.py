#!/usr/bin/env python3
"""
Complete E-bikes Course Setup Script
Master script that orchestrates the entire setup process for students.
"""

import subprocess
import sys
import os
import time
from pathlib import Path
from org_setup import SalesforceOrgSetup
from deploy_ebikes import EbikesDeployment
from verify_installation import EbikesVerification


class CompleteSetup:
    def __init__(self):
        self.org_alias = "ebikes-course"
        self.setup_steps = [
            ("Prerequisites Check", self._check_prerequisites),
            ("Org Setup", self._setup_org),
            ("E-bikes Deployment", self._deploy_ebikes),
            ("Installation Verification", self._verify_installation),
            ("Final Configuration", self._final_configuration)
        ]
    
    def _print_header(self, title: str):
        """Print a formatted header."""
        print("\n" + "=" * 60)
        print(f"  {title}")
        print("=" * 60)
    
    def _print_step(self, step_num: int, total_steps: int, description: str):
        """Print step information."""
        print(f"\n🔄 Step {step_num}/{total_steps}: {description}")
        print("-" * 40)
    
    def _check_prerequisites(self) -> bool:
        """Check all prerequisites before starting setup."""
        print("Checking system requirements...")
        
        requirements = [
            ("Python 3.8+", self._check_python),
            ("Git", self._check_git),
            ("Salesforce CLI", self._check_sf_cli),
            ("Internet Connection", self._check_internet)
        ]
        
        all_good = True
        for name, check_func in requirements:
            if check_func():
                print(f"✅ {name}")
            else:
                print(f"❌ {name}")
                all_good = False
        
        return all_good
    
    def _check_python(self) -> bool:
        """Check Python version."""
        try:
            result = subprocess.run([sys.executable, '--version'], capture_output=True, text=True)
            version = result.stdout.strip()
            return "Python 3." in version and not version.endswith(("3.6", "3.7"))
        except:
            return False
    
    def _check_git(self) -> bool:
        """Check if Git is installed."""
        try:
            subprocess.run(['git', '--version'], capture_output=True, check=True)
            return True
        except:
            return False
    
    def _check_sf_cli(self) -> bool:
        """Check if Salesforce CLI is installed."""
        try:
            subprocess.run(['sf', 'version'], capture_output=True, check=True)
            return True
        except:
            return False
    
    def _check_internet(self) -> bool:
        """Check internet connectivity."""
        try:
            result = subprocess.run(['ping', '-c', '1', 'google.com'], capture_output=True, timeout=5)
            return result.returncode == 0
        except:
            return False
    
    def _setup_org(self) -> bool:
        """Set up the Salesforce org."""
        print("\nChoose your org setup:")
        print("1. Create new scratch org (recommended for course)")
        print("2. Use existing developer org")
        print("3. Use existing scratch org")
        
        while True:
            choice = input("\nEnter your choice (1, 2, or 3): ").strip()
            if choice in ['1', '2', '3']:
                break
            print("Please enter 1, 2, or 3")
        
        org_setup = SalesforceOrgSetup()
        
        if choice == '1':
            return org_setup.run_setup(use_scratch_org=True)
        elif choice == '2':
            return org_setup.run_setup(use_scratch_org=False)
        else:  # choice == '3'
            print("Please ensure your existing scratch org is set as default")
            print("Run: sf config set target-org YOUR_ORG_ALIAS")
            input("Press Enter when ready to continue...")
            return True
    
    def _deploy_ebikes(self) -> bool:
        """Deploy the e-bikes application."""
        deployment = EbikesDeployment(self.org_alias)
        return deployment.deploy_ebikes_app()
    
    def _verify_installation(self) -> bool:
        """Verify the installation."""
        verifier = EbikesVerification(self.org_alias)
        return verifier.run_verification()
    
    def _final_configuration(self) -> bool:
        """Perform final configuration steps."""
        print("🎨 Final configuration steps...")
        
        print("\n📋 Manual steps to complete:")
        print("1. Open your org and go to Setup → Themes and Branding")
        print("2. Activate the 'Lightning Lite' theme")
        print("3. Go to Setup → All Sites → E-bikes site → Publish")
        print("4. In App Launcher, select the 'E-Bikes' app")
        
        print("\n🎯 Your org is now ready for the E-bikes UI automation course!")
        
        # Get org URL for easy access
        try:
            result = subprocess.run(
                ['sf', 'org', 'open', '--url-only', '--target-org', self.org_alias],
                capture_output=True, text=True, check=True
            )
            org_url = result.stdout.strip()
            print(f"🔗 Org URL: {org_url}")
        except:
            print("💡 Run 'sf org open' to access your org")
        
        return True
    
    def run_complete_setup(self) -> bool:
        """Run the complete setup process."""
        self._print_header("🚀 SALESFORCE E-BIKES COURSE SETUP")
        print("Welcome to the automated setup for the Salesforce UI Test Automation course!")
        print("This script will:")
        print("• Set up your Salesforce development org")
        print("• Deploy the E-bikes sample application")
        print("• Import sample data")
        print("• Verify everything is working correctly")
        
        input("\nPress Enter to begin setup...")
        
        total_steps = len(self.setup_steps)
        overall_success = True
        
        for i, (step_name, step_func) in enumerate(self.setup_steps, 1):
            self._print_step(i, total_steps, step_name)
            
            try:
                success = step_func()
                if success:
                    print(f"✅ {step_name} completed successfully!")
                else:
                    print(f"❌ {step_name} failed!")
                    overall_success = False
                    
                    if i < total_steps:  # Not the last step
                        continue_choice = input(f"\nContinue with remaining steps? (y/n): ").lower()
                        if continue_choice != 'y':
                            break
                            
            except KeyboardInterrupt:
                print(f"\n⚠️  Setup interrupted by user")
                return False
            except Exception as e:
                print(f"❌ Unexpected error in {step_name}: {e}")
                overall_success = False
        
        # Final summary
        self._print_header("📋 SETUP SUMMARY")
        
        if overall_success:
            print("🎉 Setup completed successfully!")
            print("\n📚 You're ready to start the course!")
            print("📝 Next steps:")
            print("   1. Open your org and explore the E-bikes app")
            print("   2. Proceed to Module 2: Python Test Framework Setup")
            
        else:
            print("⚠️  Setup completed with some issues.")
            print("📝 Please review the errors above and:")
            print("   1. Fix any failed steps manually")
            print("   2. Re-run verification: python setup/verify_installation.py")
        
        return overall_success


def main():
    """Main entry point for complete setup."""
    setup = CompleteSetup()
    success = setup.run_complete_setup()
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())