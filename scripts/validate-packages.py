#!/usr/bin/env python3
"""
Validate AutoPkg recipes and configurations
Author: David Crosby (Bing) - bing@bing-bong.co.uk
"""

import os
import sys
import yaml
import json
from pathlib import Path
from typing import List, Dict, Tuple


class RecipeValidator:
    """Validate AutoPkg recipes."""
    
    def __init__(self):
        self.errors = []
        self.warnings = []
        
    def validate_recipe_file(self, recipe_path: Path) -> bool:
        """Validate a single recipe file."""
        print(f"🔍 Validating: {recipe_path.name}")
        
        if not recipe_path.exists():
            self.errors.append(f"Recipe file not found: {recipe_path}")
            return False
        
        # Check file extension
        if recipe_path.suffix not in ['.recipe', '.yaml']:
            self.errors.append(f"Invalid recipe file extension: {recipe_path}")
            return False
        
        # Try to parse the recipe
        try:
            if recipe_path.suffix == '.yaml':
                with open(recipe_path, 'r') as f:
                    recipe_data = yaml.safe_load(f)
            else:
                # .recipe files are typically plist format
                import plistlib
                with open(recipe_path, 'rb') as f:
                    recipe_data = plistlib.load(f)
            
            # Validate required fields
            self._validate_recipe_structure(recipe_path, recipe_data)
            
            return len(self.errors) == 0
            
        except Exception as e:
            self.errors.append(f"Failed to parse {recipe_path}: {e}")
            return False
    
    def _validate_recipe_structure(self, recipe_path: Path, recipe_data: dict):
        """Validate the structure of a recipe."""
        required_fields = ['Input', 'Process']
        
        for field in required_fields:
            if field not in recipe_data:
                self.errors.append(
                    f"{recipe_path.name}: Missing required field '{field}'"
                )
        
        # Validate Input section
        if 'Input' in recipe_data:
            input_data = recipe_data['Input']
            
            # Check for required input variables
            recommended_inputs = ['NAME', 'IDENTIFIER']
            for inp in recommended_inputs:
                if inp not in input_data:
                    self.warnings.append(
                        f"{recipe_path.name}: Missing recommended input '{inp}'"
                    )
        
        # Validate Process section
        if 'Process' in recipe_data:
            processes = recipe_data['Process']
            
            if not isinstance(processes, list):
                self.errors.append(
                    f"{recipe_path.name}: 'Process' must be a list"
                )
            else:
                # Check for Jamf-specific processors
                has_jamf_processor = any(
                    'JamfUploader' in str(proc.get('Processor', ''))
                    for proc in processes
                )
                
                if not has_jamf_processor:
                    self.warnings.append(
                        f"{recipe_path.name}: No Jamf processor found. "
                        "Is this a Jamf recipe?"
                    )
    
    def validate_directory(self, directory: Path) -> Tuple[int, int]:
        """
        Validate all recipes in a directory.
        Returns: (valid_count, invalid_count)
        """
        if not directory.exists():
            print(f"❌ Directory not found: {directory}")
            return 0, 0
        
        recipe_files = list(directory.glob('*.recipe')) + list(directory.glob('*.yaml'))
        
        if not recipe_files:
            print(f"⚠️  No recipe files found in {directory}")
            return 0, 0
        
        print(f"📁 Found {len(recipe_files)} recipe(s) to validate\n")
        
        valid_count = 0
        invalid_count = 0
        
        for recipe_file in recipe_files:
            if self.validate_recipe_file(recipe_file):
                valid_count += 1
                print(f"  ✅ Valid\n")
            else:
                invalid_count += 1
                print(f"  ❌ Invalid\n")
        
        return valid_count, invalid_count
    
    def print_summary(self):
        """Print validation summary."""
        print("\n" + "=" * 60)
        print("Validation Summary")
        print("=" * 60)
        
        if self.errors:
            print(f"\n❌ Errors ({len(self.errors)}):")
            for error in self.errors:
                print(f"  - {error}")
        
        if self.warnings:
            print(f"\n⚠️  Warnings ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"  - {warning}")
        
        if not self.errors and not self.warnings:
            print("\n✅ All validations passed!")


def main():
    print("🔍 AutoPkg Recipe Validator")
    print("=" * 60 + "\n")
    
    validator = RecipeValidator()
    
    # Validate recipes directory
    recipes_dir = Path('autopkg/recipes')
    
    if not recipes_dir.exists():
        print(f"⚠️  Recipes directory not found: {recipes_dir}")
        print("Creating directory...")
        recipes_dir.mkdir(parents=True, exist_ok=True)
        print("✅ Directory created. Add your recipes and run validation again.")
        sys.exit(0)
    
    valid, invalid = validator.validate_directory(recipes_dir)
    
    # Validate overrides directory if it exists
    overrides_dir = Path('autopkg/overrides')
    if overrides_dir.exists():
        print("\n" + "=" * 60)
        print("Validating Recipe Overrides")
        print("=" * 60 + "\n")
        
        override_valid, override_invalid = validator.validate_directory(overrides_dir)
        valid += override_valid
        invalid += override_invalid
    
    # Print summary
    validator.print_summary()
    
    print(f"\nTotal: {valid} valid, {invalid} invalid")
    
    # Exit with error if there are errors
    if validator.errors:
        sys.exit(1)
    else:
        print("\n✅ Validation successful!")
        sys.exit(0)


if __name__ == '__main__':
    main()
