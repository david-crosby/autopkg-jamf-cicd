#!/usr/bin/env python3
"""
Deploy AutoPkg packages to Jamf Pro
Author: David Crosby (Bing) - bing@bing-bong.co.uk
"""

import argparse
import json
import os
import sys
import subprocess
from pathlib import Path
from typing import Dict, List, Optional
import requests
from datetime import datetime


class JamfDeployer:
    """Deploy AutoPkg packages to Jamf Pro."""
    
    def __init__(self, jamf_url: str, jamf_token: str, environment: str):
        self.jamf_url = jamf_url.rstrip('/')
        self.jamf_token = jamf_token
        self.environment = environment
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {jamf_token}',
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
        
    def run_autopkg(self, recipe_path: str) -> Dict:
        """Run AutoPkg recipe and return results."""
        print(f"🔧 Running AutoPkg recipe: {recipe_path}")
        
        try:
            result = subprocess.run(
                ['autopkg', 'run', recipe_path, '--report-plist', '/tmp/autopkg-report.plist'],
                capture_output=True,
                text=True,
                check=True
            )
            
            # Parse the report plist
            plist_result = subprocess.run(
                ['plutil', '-convert', 'json', '-o', '-', '/tmp/autopkg-report.plist'],
                capture_output=True,
                text=True,
                check=True
            )
            
            report = json.loads(plist_result.stdout)
            return report
            
        except subprocess.CalledProcessError as e:
            print(f"❌ AutoPkg failed: {e.stderr}")
            return {'failed': True, 'error': str(e)}
    
    def upload_package(self, package_path: str, package_name: str) -> bool:
        """Upload package to Jamf Pro."""
        print(f"📦 Uploading package: {package_name}")
        
        # Check if package already exists
        response = self.session.get(f'{self.jamf_url}/JSSResource/packages/name/{package_name}')
        
        if response.status_code == 200:
            print(f"ℹ️  Package already exists: {package_name}")
            # Update existing package
            package_id = response.json()['package']['id']
            return self._update_package(package_id, package_path)
        
        # Upload new package
        try:
            with open(package_path, 'rb') as f:
                files = {'file': (package_name, f)}
                response = self.session.post(
                    f'{self.jamf_url}/api/v1/packages',
                    files=files
                )
                response.raise_for_status()
                
            print(f"✅ Package uploaded successfully: {package_name}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to upload package: {e}")
            return False
    
    def _update_package(self, package_id: int, package_path: str) -> bool:
        """Update existing package in Jamf Pro."""
        try:
            with open(package_path, 'rb') as f:
                files = {'file': f}
                response = self.session.put(
                    f'{self.jamf_url}/api/v1/packages/{package_id}',
                    files=files
                )
                response.raise_for_status()
                
            print(f"✅ Package updated successfully")
            return True
            
        except Exception as e:
            print(f"❌ Failed to update package: {e}")
            return False
    
    def create_policy(self, package_name: str, package_version: str) -> bool:
        """Create or update Jamf Pro policy for package."""
        policy_name = f"Install {package_name}"
        print(f"📋 Creating/updating policy: {policy_name}")
        
        # Check if policy exists
        response = self.session.get(
            f'{self.jamf_url}/JSSResource/policies/name/{policy_name}'
        )
        
        policy_data = {
            'policy': {
                'general': {
                    'name': policy_name,
                    'enabled': True,
                    'category': {'name': 'Software Deployment'},
                    'frequency': 'Ongoing',
                    'trigger': 'EVENT',
                    'trigger_other': f'install_{package_name.lower()}'
                },
                'package_configuration': {
                    'packages': [{
                        'name': package_name,
                        'action': 'Install'
                    }]
                }
            }
        }
        
        try:
            if response.status_code == 200:
                # Update existing policy
                policy_id = response.json()['policy']['general']['id']
                response = self.session.put(
                    f'{self.jamf_url}/JSSResource/policies/id/{policy_id}',
                    json=policy_data
                )
            else:
                # Create new policy
                response = self.session.post(
                    f'{self.jamf_url}/JSSResource/policies/id/0',
                    json=policy_data
                )
            
            response.raise_for_status()
            print(f"✅ Policy created/updated successfully")
            return True
            
        except Exception as e:
            print(f"❌ Failed to create/update policy: {e}")
            return False
    
    def get_deployment_summary(self) -> Dict:
        """Get summary of current deployment status."""
        try:
            response = self.session.get(f'{self.jamf_url}/api/v1/packages')
            response.raise_for_status()
            packages = response.json()
            
            return {
                'environment': self.environment,
                'jamf_url': self.jamf_url,
                'total_packages': len(packages.get('results', [])),
                'timestamp': datetime.utcnow().isoformat()
            }
        except Exception as e:
            print(f"⚠️  Could not get deployment summary: {e}")
            return {}


def main():
    parser = argparse.ArgumentParser(
        description='Deploy AutoPkg packages to Jamf Pro'
    )
    parser.add_argument(
        '--environment',
        required=True,
        choices=['sandbox', 'staging', 'production'],
        help='Deployment environment'
    )
    parser.add_argument(
        '--recipes',
        required=True,
        nargs='+',
        help='AutoPkg recipe files to process'
    )
    parser.add_argument(
        '--changed-only',
        type=bool,
        default=False,
        help='Only process changed recipes'
    )
    parser.add_argument(
        '--dry-run',
        type=bool,
        default=False,
        help='Perform a dry run without making changes'
    )
    parser.add_argument(
        '--version',
        help='Version tag for this deployment'
    )
    
    args = parser.parse_args()
    
    # Get environment variables
    jamf_url = os.environ.get('JAMF_URL')
    jamf_token = os.environ.get('JAMF_TOKEN')
    
    if not jamf_url or not jamf_token:
        print("❌ Error: JAMF_URL and JAMF_TOKEN environment variables required")
        sys.exit(1)
    
    print(f"🚀 Starting deployment to {args.environment}")
    print(f"📍 Jamf Pro URL: {jamf_url}")
    
    if args.dry_run:
        print("🔍 DRY RUN MODE - No changes will be made")
    
    deployer = JamfDeployer(jamf_url, jamf_token, args.environment)
    
    deployment_report = {
        'environment': args.environment,
        'version': args.version,
        'timestamp': datetime.utcnow().isoformat(),
        'packages': []
    }
    
    # Process each recipe
    for recipe in args.recipes:
        recipe_path = Path(recipe)
        if not recipe_path.exists():
            print(f"⚠️  Recipe not found: {recipe}")
            continue
        
        print(f"\n{'='*60}")
        print(f"Processing: {recipe_path.name}")
        print(f"{'='*60}")
        
        # Run AutoPkg
        autopkg_result = deployer.run_autopkg(str(recipe_path))
        
        if autopkg_result.get('failed'):
            print(f"❌ AutoPkg failed for {recipe_path.name}")
            deployment_report['packages'].append({
                'recipe': recipe_path.name,
                'success': False,
                'error': autopkg_result.get('error')
            })
            continue
        
        # Extract package info from AutoPkg results
        # This will vary based on your recipe structure
        # Adjust as needed for your recipes
        summary = autopkg_result.get('summary_results', {})
        
        package_info = {
            'recipe': recipe_path.name,
            'name': summary.get('pkg_name', recipe_path.stem),
            'version': summary.get('version', 'unknown'),
            'success': True
        }
        
        if not args.dry_run:
            # Upload package if AutoPkg produced one
            pkg_path = summary.get('pkg_path')
            if pkg_path:
                success = deployer.upload_package(
                    pkg_path,
                    package_info['name']
                )
                package_info['uploaded'] = success
                
                # Create/update policy
                if success:
                    deployer.create_policy(
                        package_info['name'],
                        package_info['version']
                    )
        
        deployment_report['packages'].append(package_info)
        print(f"✅ Completed: {recipe_path.name}")
    
    # Add deployment summary
    deployment_report['summary'] = deployer.get_deployment_summary()
    
    # Write deployment report
    report_path = Path('deployment-report.json')
    with open(report_path, 'w') as f:
        json.dump(deployment_report, f, indent=2)
    
    print(f"\n{'='*60}")
    print("📊 Deployment Summary")
    print(f"{'='*60}")
    print(f"Environment: {args.environment}")
    print(f"Total recipes processed: {len(deployment_report['packages'])}")
    
    successful = sum(1 for p in deployment_report['packages'] if p['success'])
    print(f"Successful: {successful}")
    print(f"Failed: {len(deployment_report['packages']) - successful}")
    
    if args.dry_run:
        print("\n🔍 This was a dry run - no changes were made")
    else:
        print(f"\n✅ Deployment complete to {args.environment}")
    
    print(f"\n📄 Report saved to: {report_path}")
    
    # Exit with error if any packages failed
    if successful < len(deployment_report['packages']):
        sys.exit(1)


if __name__ == '__main__':
    main()
