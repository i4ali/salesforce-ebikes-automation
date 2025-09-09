#!/usr/bin/env python3
"""
E-bikes Installation Verification Script
Verifies that the Salesforce E-bikes application is properly installed and configured.
"""

import subprocess
import sys
import json
import time
from typing import Dict, List, Optional, Tuple


class EbikesVerification:
    def __init__(self, org_alias: str = "ebikes-course"):
        self.org_alias = org_alias
        self.required_objects = [
            'Product2',
            'Case', 
            'Order',
            'OrderItem'
        ]
        self.required_apps = ['E_Bikes']
        self.required_permission_sets = ['ebikes']
        
    def check_org_connectivity(self) -> bool:
        """Verify that we can connect to the org."""
        try:
            print("🔗 Checking org connectivity...")
            result = subprocess.run(
                ['sf', 'org', 'display', '--target-org', self.org_alias, '--json'],
                capture_output=True, text=True, check=True
            )
            org_info = json.loads(result.stdout)['result']
            
            print(f"✅ Connected to org: {org_info.get('username')}")
            print(f"   Instance URL: {org_info.get('instanceUrl')}")
            print(f"   Org ID: {org_info.get('id')}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Cannot connect to org '{self.org_alias}': {e.stderr}")
            return False
    
    def verify_metadata_deployment(self) -> bool:
        """Verify that e-bikes metadata was deployed successfully."""
        try:
            print("📦 Verifying metadata deployment...")
            
            # Check for Lightning Web Components
            cmd = [
                'sf', 'data', 'query',
                '--query', "SELECT DeveloperName FROM LightningComponentBundle WHERE DeveloperName LIKE 'product%'",
                '--target-org', self.org_alias,
                '--json'
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            data = json.loads(result.stdout)
            
            components = [record['DeveloperName'] for record in data['result']['records']]
            expected_components = ['productCard', 'productFilter', 'productTileList']
            
            found_components = [comp for comp in expected_components if comp in components]
            
            if len(found_components) >= 2:  # At least 2 key components
                print(f"✅ Lightning Web Components found: {', '.join(found_components)}")
                return True
            else:
                print(f"❌ Missing key Lightning Web Components. Found: {', '.join(components)}")
                return False
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Metadata verification failed: {e.stderr}")
            return False
    
    def verify_sample_data(self) -> bool:
        """Verify that sample data was imported successfully."""
        try:
            print("📊 Verifying sample data...")
            
            # Check for Product2 records
            cmd = [
                'sf', 'data', 'query',
                '--query', "SELECT COUNT() FROM Product2 WHERE Name LIKE '%bike%' OR Name LIKE '%Bike%'",
                '--target-org', self.org_alias,
                '--json'
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            data = json.loads(result.stdout)
            product_count = data['result']['records'][0]['expr0']
            
            if product_count > 0:
                print(f"✅ Found {product_count} bike products")
            else:
                print("❌ No bike products found")
                return False
            
            # Check for other essential data
            checks = [
                ("SELECT COUNT() FROM PricebookEntry WHERE Pricebook2.Name = 'Standard Price Book'", "price book entries"),
                ("SELECT COUNT() FROM User WHERE IsActive = true", "active users")
            ]
            
            for query, description in checks:
                cmd = ['sf', 'data', 'query', '--query', query, '--target-org', self.org_alias, '--json']
                result = subprocess.run(cmd, capture_output=True, text=True, check=True)
                data = json.loads(result.stdout)
                count = data['result']['records'][0]['expr0']
                print(f"✅ Found {count} {description}")
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Sample data verification failed: {e.stderr}")
            return False
    
    def verify_permission_sets(self) -> bool:
        """Verify that permission sets are assigned."""
        try:
            print("🔐 Verifying permission set assignments...")
            
            # Get current user
            user_result = subprocess.run(
                ['sf', 'org', 'display', 'user', '--target-org', self.org_alias, '--json'],
                capture_output=True, text=True, check=True
            )
            user_info = json.loads(user_result.stdout)
            user_id = user_info['result']['id']
            
            # Check permission set assignments
            cmd = [
                'sf', 'data', 'query',
                '--query', f"SELECT PermissionSet.Name FROM PermissionSetAssignment WHERE AssigneeId = '{user_id}'",
                '--target-org', self.org_alias,
                '--json'
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            data = json.loads(result.stdout)
            
            assigned_sets = [record['PermissionSet']['Name'] for record in data['result']['records']]
            
            if 'ebikes' in assigned_sets:
                print("✅ E-bikes permission set assigned")
                return True
            else:
                print(f"❌ E-bikes permission set not found. Assigned sets: {', '.join(assigned_sets)}")
                return False
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Permission set verification failed: {e.stderr}")
            return False
    
    def verify_app_access(self) -> bool:
        """Verify that the E-bikes app is accessible."""
        try:
            print("📱 Verifying app access...")
            
            # Check for the E-bikes app
            cmd = [
                'sf', 'data', 'query',
                '--query', "SELECT Name, Label FROM AppDefinition WHERE DeveloperName = 'E_Bikes'",
                '--target-org', self.org_alias,
                '--json'
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            data = json.loads(result.stdout)
            
            if data['result']['totalSize'] > 0:
                app_info = data['result']['records'][0]
                print(f"✅ E-bikes app found: {app_info['Label']}")
                return True
            else:
                print("❌ E-bikes app not found")
                return False
                
        except subprocess.CalledProcessError as e:
            print(f"❌ App verification failed: {e.stderr}")
            return False
    
    def get_org_url(self) -> Optional[str]:
        """Get the org login URL."""
        try:
            result = subprocess.run(
                ['sf', 'org', 'open', '--url-only', '--target-org', self.org_alias],
                capture_output=True, text=True, check=True
            )
            return result.stdout.strip()
        except:
            return None
    
    def run_verification(self) -> bool:
        """Run the complete verification process."""
        print("🔍 Starting E-bikes Installation Verification")
        print("=" * 50)
        
        verification_steps = [
            ("Org Connectivity", self.check_org_connectivity),
            ("Metadata Deployment", self.verify_metadata_deployment),
            ("Sample Data", self.verify_sample_data),
            ("Permission Sets", self.verify_permission_sets),
            ("App Access", self.verify_app_access)
        ]
        
        results = []
        
        for step_name, step_func in verification_steps:
            print(f"\n🔍 {step_name}...")
            success = step_func()
            results.append((step_name, success))
            
            if not success:
                print(f"⚠️  {step_name} verification failed")
        
        # Summary
        print("\n" + "=" * 50)
        print("📋 Verification Summary:")
        
        passed = 0
        for step_name, success in results:
            status = "✅ PASS" if success else "❌ FAIL"
            print(f"   {step_name}: {status}")
            if success:
                passed += 1
        
        print(f"\nPassed: {passed}/{len(results)} checks")
        
        if passed == len(results):
            print("\n🎉 All verifications passed! E-bikes app is ready for testing.")
            org_url = self.get_org_url()
            if org_url:
                print(f"🔗 Org URL: {org_url}")
            return True
        else:
            print(f"\n⚠️  {len(results) - passed} verification(s) failed. Please review and fix issues.")
            return False


def main():
    """Main entry point for verification."""
    if len(sys.argv) > 1:
        org_alias = sys.argv[1]
    else:
        org_alias = "ebikes-course"
    
    verifier = EbikesVerification(org_alias)
    success = verifier.run_verification()
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())