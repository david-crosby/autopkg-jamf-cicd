# AutoPkg Recipe Overrides

Place your AutoPkg recipe overrides in this directory.

## What are Recipe Overrides?

Recipe overrides allow you to customise AutoPkg recipes without modifying the original recipe files. This is useful for:

- Customising input variables
- Modifying processor arguments
- Changing output locations
- Environment-specific configurations

## Creating an Override

```zsh
# Use AutoPkg to create an override
autopkg make-override YourRecipe.recipe
```

This will create an override file in your AutoPkg directory, which you can then copy here.

## Naming Convention

Override files should match their parent recipe:
- `GoogleChrome.jamf.recipe.override`
- `Firefox.jamf.recipe.override`

## Example Override

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Identifier</key>
    <string>local.jamf.GoogleChrome</string>
    <key>ParentRecipe</key>
    <string>com.github.autopkg.jamf.googlechrome</string>
    <key>Input</key>
    <dict>
        <key>CATEGORY</key>
        <string>Productivity</string>
        <key>POLICY_CATEGORY</key>
        <string>Automatic Updates</string>
    </dict>
</dict>
</plist>
```

## Usage

Overrides are automatically used by the deployment workflows when present in this directory.
