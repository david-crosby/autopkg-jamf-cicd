# Quick Reference Guide

## Common Commands

### Creating a Feature Branch
```zsh
git checkout main && git pull
git checkout -b feat-your-feature-name
```

### Testing Recipes Locally
```zsh
# Validate all recipes
python scripts/validate-packages.py

# Run a specific recipe
autopkg run autopkg/recipes/YourApp.jamf.recipe
```

### Committing Changes
```zsh
git add .
git commit -m "feat: Your descriptive message"
git push -u origin feat-your-feature-name
```

### Creating a Pull Request
1. Go to GitHub repository
2. Click "Pull requests" → "New pull request"
3. Base: `main`, Compare: your feature branch
4. Title: `feat: Your description`
5. Fill in description
6. Create PR

## Workflow Overview

```
┌─────────────────────┐
│  Create Branch      │
│  (feat-* or fix-*)  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Make Changes &     │
│  Commit             │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Push to GitHub     │
│  (Auto: Sandbox)    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Create PR          │
│  (Validation runs)  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Get Approval &     │
│  Merge to main      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Auto-Deploy to     │
│  Staging            │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Release Please     │
│  creates PR         │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Merge Release PR   │
│  (Creates tag)      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Auto-Deploy to     │
│  Production         │
└─────────────────────┘
```

## Branch Naming

- `feat-*`: New features
- `fix-*`: Bug fixes

## Commit Types

- `feat:` - New feature
- `fix:` - Bug fix
- `chore:` - Maintenance
- `docs:` - Documentation

## PR Title Format

```
feat: Add new application recipe
fix: Correct deployment timeout
chore: Update dependencies
docs: Improve setup instructions
```

## Environment URLs

- **Sandbox**: `https://sandbox.jamfcloud.com`
- **Staging**: `https://staging.jamfcloud.com`
- **Production**: `https://production.jamfcloud.com`

## Common Issues

### "Branch name invalid"
- Must start with `feat-` or `fix-`
- Fix: `git branch -m feat-new-name`

### "PR title invalid"
- Must start with `feat:`, `fix:`, or `chore:`
- Edit the PR title on GitHub

### "Sandbox testing failed"
- Check Actions tab for logs
- Verify recipe syntax
- Test recipe locally

### "Package not found in staging"
- Ensure staging deployment completed
- Check staging Jamf Pro console
- Verify package was uploaded

## Useful Links

- [Actions Tab](../../actions)
- [Pull Requests](../../pulls)
- [Issues](../../issues)
- [Settings](../../settings)

## Scripts Location

All scripts are in `scripts/` directory:
- `deploy-to-jamf.py` - Main deployment script
- `validate-packages.py` - Recipe validation
- `verify-staging.py` - Staging verification
- `verify-deployment.py` - Post-deployment check

## Recipe Location

Add your recipes to:
- `autopkg/recipes/` - Main recipes
- `autopkg/overrides/` - Recipe overrides

## Getting Help

1. Check README.md and SETUP.md
2. Review workflow logs in Actions tab
3. Search existing issues
4. Contact: bing@bing-bong.co.uk

## Emergency Procedures

### Rollback Production
1. Identify last working version
2. Create `fix-` branch from that tag
3. Deploy through normal process

### Revoke Compromised Credentials
1. Disable API client in Jamf Pro
2. Create new API client
3. Update GitHub secrets
4. Notify team

## Monitoring

Check these regularly:
- Actions tab for workflow status
- Jamf Pro console for package status
- GitHub issues for problems
- Release Please PR for next version

## Tips

- ✅ Always test in sandbox first
- ✅ Write clear commit messages
- ✅ Request reviews from teammates
- ✅ Monitor workflow runs
- ✅ Keep documentation updated
- ❌ Never commit secrets
- ❌ Don't skip sandbox testing
- ❌ Don't merge without approval

## Support

**Primary Contact**: David Crosby (Bing)
**Email**: bing@bing-bong.co.uk
**Documentation**: README.md, SETUP.md, CONTRIBUTING.md
