# AutoPkg to Jamf Pro CI/CD Pipeline

This repository provides a complete CI/CD pipeline for deploying AutoPkg-built images to Jamf Pro across three environments: Sandbox, Staging, and Production.

## Architecture Overview

```
Feature Branch (feat-/fix-) → Sandbox Testing
                ↓
           Pull Request → Staging (main branch)
                ↓
         Release Please → Production (tagged release)
```

## Environments

- **Sandbox**: Testing environment for feature branches
- **Staging**: Pre-production environment (main branch)
- **Production**: Live environment (tagged releases)

Each environment connects to a separate Jamf Pro tenancy.

## Prerequisites

- GitHub repository with Actions enabled
- Three Jamf Pro tenancies (Sandbox, Staging, Production)
- AutoPkg installed and configured
- API credentials for each Jamf Pro instance

## Initial Setup

### 1. Repository Secrets Configuration

Navigate to your repository's **Settings → Secrets and variables → Actions** and add the following secrets:

#### Sandbox Environment
- `JAMF_SANDBOX_URL`: Your sandbox Jamf Pro URL (e.g., `https://sandbox.jamfcloud.com`)
- `JAMF_SANDBOX_CLIENT_ID`: API client ID for sandbox
- `JAMF_SANDBOX_CLIENT_SECRET`: API client secret for sandbox

#### Staging Environment
- `JAMF_STAGING_URL`: Your staging Jamf Pro URL
- `JAMF_STAGING_CLIENT_ID`: API client ID for staging
- `JAMF_STAGING_CLIENT_SECRET`: API client secret for staging

#### Production Environment
- `JAMF_PRODUCTION_URL`: Your production Jamf Pro URL
- `JAMF_PRODUCTION_CLIENT_ID`: API client ID for production
- `JAMF_PRODUCTION_CLIENT_SECRET`: API client secret for production

### 2. Branch Protection Rules

Set up branch protection for `main`:

1. Go to **Settings → Branches → Add rule**
2. Branch name pattern: `main`
3. Enable:
   - Require pull request reviews before merging
   - Require status checks to pass before merging
   - Require branches to be up to date before merging

### 3. Jamf Pro API Client Setup

For each Jamf Pro instance, create an API client with the following permissions:

- **Packages**: Create, Read, Update
- **Policies**: Create, Read, Update
- **Computer Groups**: Read
- **Scripts**: Create, Read, Update

## Workflow Process

### Step 1: Create a Feature Branch

Create a new branch with the appropriate prefix:

```zsh
# Ensure you're on main and it's up to date
git checkout main
git pull

# Create a new branch
git checkout -b feat-new-application
# or
git checkout -b fix-application-deployment
```

**Branch Naming Convention:**
- `feat-*`: New features or applications
- `fix-*`: Bug fixes or corrections

### Step 2: Test in Sandbox

Make your changes locally and push to your feature branch:

```zsh
# Make your changes
# Add AutoPkg recipes, scripts, or configuration

# Commit your changes
git add .
git commit -m "feat: Add Google Chrome autopkg recipe"

# Push to remote
git push -u origin feat-new-application
```

This will automatically trigger the sandbox workflow, which will:
1. Validate your changes
2. Run AutoPkg recipes
3. Deploy to the Sandbox Jamf Pro instance

Monitor the workflow in the **Actions** tab.

### Step 3: Create Pull Request to Staging

Once sandbox testing is successful:

1. Go to your repository on GitHub
2. Click **Pull requests** → **New pull request**
3. Set base branch to `main` and compare branch to your feature branch
4. Title your PR using the format: `feat: Description` or `fix: Description`
   - Example: `feat: Added Google Chrome AutoPkg recipe`
5. Provide detailed description of changes
6. Click **Create pull request**

The PR will trigger:
- Validation checks
- A plan showing what will be deployed to Staging
- Comments will be added to the PR with deployment details

### Step 4: Merge to Staging

After PR approval:

1. Merge the pull request into `main`
2. The workflow will automatically deploy to Staging
3. Release Please will create/update a release PR with:
   - Automatically generated changelog
   - Semantic version bump
   - All merged changes since last release

Monitor progress in the **Actions** tab.

### Step 5: Promote to Production

When ready for production:

1. Review the Release Please PR (titled "chore: release X.Y.Z")
2. Merge the Release Please PR
3. This will:
   - Create a new git tag
   - Trigger the production deployment workflow
   - Deploy to Production Jamf Pro instance

## Project Structure

```
.
├── .github/
│   ├── workflows/
│   │   ├── sandbox-test.yml          # Feature branch testing
│   │   ├── staging-deploy.yml        # Staging deployment
│   │   ├── production-deploy.yml     # Production deployment
│   │   └── pr-validation.yml         # PR validation
│   ├── release-please-config.json    # Release Please config
│   └── release-please-manifest.json  # Version tracking
├── autopkg/
│   ├── recipes/                      # AutoPkg recipes
│   └── overrides/                    # Recipe overrides
├── scripts/
│   ├── deploy-to-jamf.py            # Deployment script
│   ├── validate-packages.py         # Validation script
│   └── utils/                       # Utility functions
├── .gitignore
└── README.md
```

## AutoPkg Recipe Format

Place your AutoPkg recipes in the `autopkg/recipes/` directory. Example structure:

```
autopkg/recipes/
├── GoogleChrome.jamf.recipe
├── Firefox.jamf.recipe
└── Zoom.jamf.recipe
```

## Troubleshooting

### Workflow Fails in Sandbox
- Check the Actions tab for detailed logs
- Verify your AutoPkg recipes are valid
- Ensure Jamf sandbox credentials are correct

### PR Validation Fails
- Ensure PR title starts with `feat:`, `fix:`, or `chore:`
- Check that all required checks pass

### Release Please PR Not Created
- Ensure at least one conventional commit exists since last release
- Check Release Please workflow logs

### Production Deployment Fails
- Verify production Jamf credentials
- Check that packages exist in staging first
- Review production workflow logs

## Semantic Versioning

This project uses [Semantic Versioning](https://semver.org/):

- **MAJOR** (X.0.0): Breaking changes
- **MINOR** (x.Y.0): New features (backward-compatible)
- **PATCH** (x.y.Z): Bug fixes (backward-compatible)

Release Please automatically determines the version based on commit messages:

- `feat:` → Minor version bump
- `fix:` → Patch version bump
- `feat!:` or `fix!:` → Major version bump (breaking change)

## Security Notes

- Never commit API credentials to the repository
- Use GitHub Secrets for all sensitive data
- Regularly rotate API credentials
- Review and audit workflow runs

## Support

For issues or questions:
1. Check the Actions tab for workflow logs
2. Review this README
3. Contact the DevOps team

## Licence

[Your Licence Here]

## Contributors

Maintained by David Crosby (Bing) - bing@bing-bong.co.uk
