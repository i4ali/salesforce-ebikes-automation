#!/usr/bin/env python3
"""
E-bikes Sample Application Deployment Script
Automates the deployment of Salesforce E-bikes sample app for testing course.
"""

import subprocess
import sys
import json
import os
import tempfile
import shutil
from pathlib import Path
from typing import Dict, Optional


class EbikesDeployment:
    def __init__(self, org_alias: str = "ebikes-course"):
        self.org_alias = org_alias
        self.repo_url = "https://github.com/trailheadapps/ebikes-lwc.git"
        self.temp_dir = None
        self.ebikes_path = None
        
    def clone_ebikes_repo(self) -> bool:
        """Clone the e-bikes sample application repository."""
        try:
            print("📥 Downloading E-bikes sample application...")
            self.temp_dir = tempfile.mkdtemp(prefix="ebikes_")
            self.ebikes_path = Path(self.temp_dir) / "ebikes-lwc"
            
            cmd = ['git', 'clone', self.repo_url, str(self.ebikes_path)]
            subprocess.run(cmd, check=True, capture_output=True)
            
            print(f"✅ E-bikes app downloaded to: {self.ebikes_path}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to clone repository: {e}")
            return False
    
    def deploy_metadata(self) -> bool:
        """Deploy the e-bikes application metadata."""
        try:
            print("🚀 Deploying E-bikes application...")
            
            # Change to the ebikes directory
            original_dir = os.getcwd()
            os.chdir(self.ebikes_path)
            
            try:
                # Deploy the source
                cmd = [
                    'sf', 'project', 'deploy', 'start',
                    '--source-dir', 'force-app',
                    '--target-org', self.org_alias,
                    '--wait', '10'
                ]
                
                result = subprocess.run(cmd, capture_output=True, text=True, check=True)
                print("✅ Metadata deployed successfully!")
                return True
                
            finally:
                os.chdir(original_dir)
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Deployment failed: {e.stderr}")
            return False
    
    def import_sample_data(self) -> bool:
        """Import sample data for the e-bikes application."""
        try:
            print("📊 Importing sample data...")
            
            original_dir = os.getcwd()
            os.chdir(self.ebikes_path)
            
            try:
                # Import data using the sample data plan
                cmd = [
                    'sf', 'data', 'import', 'tree',
                    '--plan', 'data/sample-data-plan.json',
                    '--target-org', self.org_alias
                ]
                
                result = subprocess.run(cmd, capture_output=True, text=True, check=True)
                print("✅ Sample data imported successfully!")
                return True
                
            finally:
                os.chdir(original_dir)
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Data import failed: {e.stderr}")
            return False
    
    def assign_permission_sets(self) -> bool:
        """Assign required permission sets to the default user."""
        try:
            print("👤 Assigning permission sets...")
            
            # Get current user info
            user_result = subprocess.run(
                ['sf', 'org', 'display', 'user', '--target-org', self.org_alias, '--json'],
                capture_output=True, text=True, check=True
            )
            user_info = json.loads(user_result.stdout)
            username = user_info['result']['username']
            
            # Assign ebikes permission set
            cmd = [
                'sf', 'org', 'assign', 'permset',
                '--name', 'ebikes',
                '--on-behalf-of', username,
                '--target-org', self.org_alias
            ]
            
            subprocess.run(cmd, capture_output=True, text=True, check=True)
            print("✅ Permission sets assigned successfully!")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Permission set assignment failed: {e.stderr}")
            return False
    
    def configure_experience_cloud(self) -> bool:
        """Configure Experience Cloud settings for the e-bikes site."""
        try:
            print("🌐 Configuring Experience Cloud...")
            
            # This typically requires manual steps, but we can provide guidance
            print("📋 Manual steps required:")
            print("   1. Go to Setup → All Sites")
            print("   2. Find the E-bikes site and click 'Publish'")
            print("   3. Configure site permissions if needed")
            
            # We could add automated checks here if the Salesforce API supports it
            return True
            
        except Exception as e:
            print(f"⚠️  Experience Cloud configuration needs manual setup: {e}")
            return True  # Non-critical for basic testing
    
    def configure_themes(self) -> bool:
        """Configure Lightning themes for optimal e-bikes experience."""
        try:
            print("🎨 Configuring Lightning themes...")
            
            # This is typically done through Setup → Themes and Branding
            print("📋 Manual theme configuration:")
            print("   1. Go to Setup → Themes and Branding")
            print("   2. Activate 'Lightning Lite' theme")
            print("   3. Apply to user profiles as needed")
            
            return True
            
        except Exception as e:
            print(f"⚠️  Theme configuration needs manual setup: {e}")
            return True  # Non-critical for testing
    
    def cleanup_temp_files(self):
        """Clean up temporary files."""
        if self.temp_dir and os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
            print("🧹 Cleaned up temporary files")
    
    def get_org_info(self) -> Optional[Dict]:
        """Get information about the configured org."""
        try:
            result = subprocess.run(
                ['sf', 'org', 'display', '--target-org', self.org_alias, '--json'],
                capture_output=True, text=True, check=True
            )
            return json.loads(result.stdout)['result']
        except:
            return None
    
    def deploy_ebikes_app(self) -> bool:
        """Complete e-bikes application deployment process."""
        print("🎯 Starting E-bikes Application Deployment")
        print("=" * 50)
        
        try:
            # Step 1: Clone repository
            if not self.clone_ebikes_repo():
                return False
            
            # Step 2: Deploy metadata
            if not self.deploy_metadata():
                return False
            
            # Step 3: Import sample data
            if not self.import_sample_data():
                return False
            
            # Step 4: Assign permission sets
            if not self.assign_permission_sets():
                return False
            
            # Step 5: Configure Experience Cloud (guidance)
            self.configure_experience_cloud()
            
            # Step 6: Configure themes (guidance)
            self.configure_themes()
            
            print("\n🎉 E-bikes application deployment completed!")
            
            # Display org information
            org_info = self.get_org_info()
            if org_info:
                print(f"\n📋 Org Details:")
                print(f"   Username: {org_info.get('username')}")
                print(f"   Org ID: {org_info.get('id')}")
                print(f"   Instance URL: {org_info.get('instanceUrl')}")
            
            return True
            
        except Exception as e:
            print(f"❌ Deployment failed: {e}")
            return False
        
        finally:
            self.cleanup_temp_files()


def main():
    """Main entry point for e-bikes deployment."""
    if len(sys.argv) > 1:
        org_alias = sys.argv[1]
    else:
        org_alias = "ebikes-course"
    
    deployment = EbikesDeployment(org_alias)
    success = deployment.deploy_ebikes_app()
    
    if success:
        print(f"\n✅ E-bikes app ready for testing on org: {org_alias}")
        print("📝 Next: Run the verification script to confirm everything works")
        return 0
    else:
        print(f"\n❌ Deployment failed for org: {org_alias}")
        return 1


if __name__ == "__main__":
    sys.exit(main())