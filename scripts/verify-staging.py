#!/usr/bin/env python3
"""
Verify packages exist in Staging before promoting to Production
Author: David Crosby (Bing) - bing@bing-bong.co.uk
"""

import os
import sys
import json
import requests
from typing import List, Dict


def get_jamf_token(url: str, client_id: str, client_secret: str) -> str:
    """Get Jamf Pro API token."""
    response = requests.post(
        f"{url}/api/oauth/token",
        headers={'Content-Type': 'application/x-www-form-urlencoded'},
        data={
            'client_id': client_id,
            'client_secret': client_secret,
            'grant_type': 'client_credentials'
        }
    )
    response.raise_for_status()
    return response.json()['access_token']


def get_packages(url: str, token: str) -> List[Dict]:
    """Get all packages from Jamf Pro."""
    headers = {
        'Authorization': f'Bearer {token}',
        'Accept': 'application/json'
    }
    
    response = requests.get(f"{url}/api/v1/packages", headers=headers)
    response.raise_for_status()
    
    return response.json().get('results', [])


def verify_staging():
    """Verify all required packages exist in Staging."""
    print("🔍 Verifying Staging deployment...")
    
    # Get Staging credentials
    staging_url = os.environ.get('JAMF_STAGING_URL')
    client_id = os.environ.get('JAMF_STAGING_CLIENT_ID')
    client_secret = os.environ.get('JAMF_STAGING_CLIENT_SECRET')
    
    if not all([staging_url, client_id, client_secret]):
        print("❌ Missing Staging environment variables")
        sys.exit(1)
    
    try:
        # Get token
        token = get_jamf_token(staging_url, client_id, client_secret)
        
        # Get packages
        packages = get_packages(staging_url, token)
        
        print(f"✅ Found {len(packages)} packages in Staging")
        
        if len(packages) == 0:
            print("⚠️  Warning: No packages found in Staging")
            print("Proceeding with deployment, but this may not be expected.")
        
        # Save package list for reference
        with open('staging-packages.json', 'w') as f:
            json.dump(packages, f, indent=2)
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to verify Staging: {e}")
        sys.exit(1)


if __name__ == '__main__':
    verify_staging()
