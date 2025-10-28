#!/usr/bin/env python3
"""
Verify deployment was successful
Author: David Crosby (Bing) - bing@bing-bong.co.uk
"""

import os
import sys
import json
import argparse
import requests
from typing import Dict, List


def get_jamf_token(url: str) -> str:
    """Get Jamf Pro API token from environment."""
    token = os.environ.get('JAMF_TOKEN')
    if not token:
        raise ValueError("JAMF_TOKEN environment variable not set")
    return token


def verify_package_exists(url: str, token: str, package_name: str) -> bool:
    """Check if a package exists in Jamf Pro."""
    headers = {
        'Authorization': f'Bearer {token}',
        'Accept': 'application/json'
    }
    
    try:
        response = requests.get(
            f"{url}/JSSResource/packages/name/{package_name}",
            headers=headers
        )
        return response.status_code == 200
    except Exception:
        return False


def verify_deployment(environment: str, version: str):
    """Verify deployment was successful."""
    print(f"🔍 Verifying {environment} deployment...")
    print(f"📦 Version: {version}")
    
    jamf_url = os.environ.get('JAMF_URL')
    
    if not jamf_url:
        print("❌ JAMF_URL environment variable not set")
        sys.exit(1)
    
    try:
        token = get_jamf_token(jamf_url)
        
        # Load deployment report if it exists
        report_path = 'deployment-report.json'
        if not os.path.exists(report_path):
            print("⚠️  No deployment report found")
            return
        
        with open(report_path, 'r') as f:
            report = json.load(f)
        
        packages = report.get('packages', [])
        
        if not packages:
            print("⚠️  No packages in deployment report")
            return
        
        print(f"\n📊 Verifying {len(packages)} package(s)...")
        
        verified_count = 0
        failed_packages = []
        
        for package in packages:
            package_name = package.get('name')
            if not package_name:
                continue
            
            exists = verify_package_exists(jamf_url, token, package_name)
            
            if exists:
                print(f"  ✅ {package_name}")
                verified_count += 1
            else:
                print(f"  ❌ {package_name}")
                failed_packages.append(package_name)
        
        print(f"\n{'='*60}")
        print("Verification Summary")
        print(f"{'='*60}")
        print(f"Environment: {environment}")
        print(f"Version: {version}")
        print(f"Verified: {verified_count}/{len(packages)}")
        
        if failed_packages:
            print(f"\n❌ Failed packages:")
            for pkg in failed_packages:
                print(f"  - {pkg}")
            sys.exit(1)
        else:
            print("\n✅ All packages verified successfully!")
        
    except Exception as e:
        print(f"❌ Verification failed: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Verify deployment to Jamf Pro'
    )
    parser.add_argument(
        '--environment',
        required=True,
        choices=['sandbox', 'staging', 'production'],
        help='Deployment environment'
    )
    parser.add_argument(
        '--version',
        required=True,
        help='Deployment version'
    )
    
    args = parser.parse_args()
    
    verify_deployment(args.environment, args.version)


if __name__ == '__main__':
    main()
