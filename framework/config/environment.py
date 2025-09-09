"""
Environment configuration management for E-bikes test automation.
Handles different environments, credentials, and settings.
"""

import os
import json
from pathlib import Path
from typing import Dict, Optional
from dataclasses import dataclass


@dataclass
class OrgConfig:
    """Configuration for a Salesforce org."""
    alias: str
    username: Optional[str] = None
    instance_url: Optional[str] = None
    org_id: Optional[str] = None
    is_scratch: bool = False
    is_sandbox: bool = False


class EnvironmentManager:
    """Manages environment configurations for the course."""
    
    def __init__(self):
        self.config_dir = Path(__file__).parent
        self.config_file = self.config_dir / "environments.json"
        self._load_config()
    
    def _load_config(self):
        """Load environment configuration from file."""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                self._config = json.load(f)
        else:
            self._config = self._create_default_config()
            self._save_config()
    
    def _create_default_config(self) -> Dict:
        """Create default configuration."""
        return {
            "default_org": "ebikes-course",
            "orgs": {
                "ebikes-course": {
                    "alias": "ebikes-course",
                    "description": "Main course org for E-bikes testing",
                    "is_scratch": True
                }
            },
            "test_settings": {
                "implicit_wait": 10,
                "explicit_wait": 30,
                "screenshot_on_failure": True,
                "headless": False,
                "browser": "chrome"
            },
            "api_settings": {
                "api_version": "59.0",
                "timeout": 30
            }
        }
    
    def _save_config(self):
        """Save configuration to file."""
        self.config_dir.mkdir(exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self._config, f, indent=2)
    
    def get_org_config(self, org_alias: Optional[str] = None) -> Optional[OrgConfig]:
        """Get configuration for a specific org."""
        if org_alias is None:
            org_alias = self._config.get("default_org")
        
        org_data = self._config.get("orgs", {}).get(org_alias)
        if not org_data:
            return None
        
        return OrgConfig(
            alias=org_data["alias"],
            username=org_data.get("username"),
            instance_url=org_data.get("instance_url"),
            org_id=org_data.get("org_id"),
            is_scratch=org_data.get("is_scratch", False),
            is_sandbox=org_data.get("is_sandbox", False)
        )
    
    def update_org_info(self, org_alias: str, org_info: Dict):
        """Update org information from Salesforce CLI."""
        if "orgs" not in self._config:
            self._config["orgs"] = {}
        
        if org_alias not in self._config["orgs"]:
            self._config["orgs"][org_alias] = {"alias": org_alias}
        
        org_config = self._config["orgs"][org_alias]
        org_config.update({
            "username": org_info.get("username"),
            "instance_url": org_info.get("instanceUrl"),
            "org_id": org_info.get("id"),
            "last_updated": org_info.get("expirationDate")
        })
        
        self._save_config()
    
    def get_test_settings(self) -> Dict:
        """Get test automation settings."""
        return self._config.get("test_settings", {})
    
    def get_api_settings(self) -> Dict:
        """Get API settings."""
        return self._config.get("api_settings", {})
    
    def set_default_org(self, org_alias: str):
        """Set the default org for testing."""
        self._config["default_org"] = org_alias
        self._save_config()


class CourseSetup:
    """Main course setup orchestrator."""
    
    def __init__(self):
        self.env_manager = EnvironmentManager()
        self.org_alias = "ebikes-course"
    
    def welcome_message(self):
        """Display welcome message."""
        print("🎓 WELCOME TO SALESFORCE E-BIKES UI AUTOMATION COURSE")
        print("=" * 60)
        print("\nThis setup wizard will:")
        print("• ✅ Check your system requirements")
        print("• 🔧 Set up your Salesforce development environment") 
        print("• 📦 Deploy the E-bikes sample application")
        print("• 🔍 Verify everything is working correctly")
        print("• 📋 Provide you with org details and next steps")
        
        print("\n⏱️  Estimated time: 10-15 minutes")
        print("🌐 Internet connection required")
        
        input("\nPress Enter to start the setup...")
    
    def run_setup_step(self, step_name: str, step_func, *args, **kwargs) -> bool:
        """Run a setup step with error handling."""
        try:
            print(f"\n🔄 {step_name}...")
            success = step_func(*args, **kwargs)
            
            if success:
                print(f"✅ {step_name} completed!")
                return True
            else:
                print(f"❌ {step_name} failed!")
                return False
                
        except Exception as e:
            print(f"❌ {step_name} failed with error: {e}")
            return False
    
    def setup_course_environment(self) -> bool:
        """Run the complete course setup."""
        self.welcome_message()
        
        # Initialize components
        org_setup = SalesforceOrgSetup()
        ebikes_deployment = EbikesDeployment(self.org_alias)
        verifier = EbikesVerification(self.org_alias)
        
        # Setup steps
        steps = [
            ("Prerequisites Check", lambda: True),  # Prerequisites checked in main
            ("Org Authentication", org_setup.run_setup),
            ("E-bikes Deployment", ebikes_deployment.deploy_ebikes_app),
            ("Installation Verification", verifier.run_verification)
        ]
        
        success_count = 0
        total_steps = len(steps)
        
        for i, (step_name, step_func) in enumerate(steps, 1):
            print(f"\n📍 Step {i}/{total_steps}: {step_name}")
            print("-" * 40)
            
            if self.run_setup_step(step_name, step_func):
                success_count += 1
            else:
                retry = input(f"\nRetry {step_name}? (y/n): ").lower()
                if retry == 'y':
                    if self.run_setup_step(f"{step_name} (Retry)", step_func):
                        success_count += 1
        
        # Final results
        print("\n" + "=" * 60)
        print("📊 SETUP RESULTS")
        print("=" * 60)
        print(f"Completed: {success_count}/{total_steps} steps")
        
        if success_count == total_steps:
            print("🎉 SUCCESS! Your course environment is ready!")
            self._show_next_steps()
            return True
        else:
            print("⚠️  Setup incomplete. Please resolve issues and try again.")
            return False
    
    def _show_next_steps(self):
        """Show next steps for students."""
        print("\n📚 NEXT STEPS:")
        print("1. 🔗 Open your org: sf org open")
        print("2. 🚀 Explore the E-bikes app in the App Launcher")
        print("3. 📖 Proceed to Module 2: Python Test Framework Setup")
        print("4. 💾 Save your org details (they're in framework/config/environments.json)")
        
        # Save org info to environment
        try:
            result = subprocess.run(
                ['sf', 'org', 'display', '--target-org', self.org_alias, '--json'],
                capture_output=True, text=True, check=True
            )
            org_info = json.loads(result.stdout)['result']
            self.env_manager.update_org_info(self.org_alias, org_info)
            print(f"\n💾 Org details saved to: {self.env_manager.config_file}")
            
        except Exception as e:
            print(f"⚠️  Could not save org details: {e}")


def main():
    """Main entry point."""
    setup = CourseSetup()
    
    # Quick prerequisites check
    print("🔍 Checking prerequisites...")
    prereq_checker = CompleteSetup()
    if not prereq_checker._check_prerequisites():
        print("\n❌ Prerequisites not met. Please install missing requirements and try again.")
        return 1
    
    # Run main setup
    success = setup.setup_course_environment()
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())