# Setup Guide - AutoPkg to Jamf Pro CI/CD

This guide will help you set up the complete CI/CD pipeline for deploying AutoPkg packages to Jamf Pro.

## Prerequisites Checklist

Before starting, ensure you have:

- [ ] GitHub repository access with admin permissions
- [ ] Three Jamf Pro tenancies (Sandbox, Staging, Production)
- [ ] Jamf Pro API client credentials for each environment
- [ ] Understanding of AutoPkg and Jamf Pro
- [ ] Basic knowledge of GitHub Actions

## Step 1: Fork/Clone This Repository

```zsh
# Clone the repository
git clone <your-repo-url>
cd autopkg-jamf-cicd

# If starting fresh, initialise git
git init
git add .
git commit -m "chore: Initial commit"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

## Step 2: Configure Jamf Pro API Clients

For each Jamf Pro environment, create an API client:

### In Jamf Pro Console:

1. Navigate to **Settings** → **System** → **API Roles and Clients**
2. Click **New** to create a new API client
3. Configure with these permissions:

**Required Permissions:**
- Packages: Create, Read, Update, Delete
- Policies: Create, Read, Update, Delete
- Computer Groups: Read
- Scripts: Create, Read, Update, Delete
- Categories: Read

4. Note down:
   - Client ID
   - Client Secret
   - Your Jamf Pro URL (e.g., `https://yourorg.jamfcloud.com`)

5. Repeat for all three environments (Sandbox, Staging, Production)

## Step 3: Configure GitHub Repository Secrets

### Add Repository Secrets:

1. Go to your GitHub repository
2. Navigate to **Settings** → **Secrets and variables** → **Actions**
3. Click **New repository secret**

Add the following secrets:

#### Sandbox Environment
```
Name: JAMF_SANDBOX_URL
Value: https://sandbox.jamfcloud.com

Name: JAMF_SANDBOX_CLIENT_ID
Value: <your-sandbox-client-id>

Name: JAMF_SANDBOX_CLIENT_SECRET
Value: <your-sandbox-client-secret>
```

#### Staging Environment
```
Name: JAMF_STAGING_URL
Value: https://staging.jamfcloud.com

Name: JAMF_STAGING_CLIENT_ID
Value: <your-staging-client-id>

Name: JAMF_STAGING_CLIENT_SECRET
Value: <your-staging-client-secret>
```

#### Production Environment
```
Name: JAMF_PRODUCTION_URL
Value: https://production.jamfcloud.com

Name: JAMF_PRODUCTION_CLIENT_ID
Value: <your-production-client-id>

Name: JAMF_PRODUCTION_CLIENT_SECRET
Value: <your-production-client-secret>
```

### Verify Secrets:
- Double-check all URLs (no trailing slashes)
- Ensure Client IDs and Secrets are correct
- Test credentials manually with curl:

```zsh
curl -X POST "https://your-jamf-url.com/api/oauth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "grant_type=client_credentials"
```

## Step 4: Configure Branch Protection Rules

### Protect the Main Branch:

1. Go to **Settings** → **Branches**
2. Click **Add rule**
3. Branch name pattern: `main`
4. Enable these settings:
   - ✅ Require a pull request before merging
   - ✅ Require approvals (set to 1 or more)
   - ✅ Require status checks to pass before merging
   - ✅ Require branches to be up to date before merging
   - ✅ Require conversation resolution before merging
   - ✅ Include administrators

5. Under "Status checks that are required", add:
   - `validate`
   - `test-sandbox`
   - `validate-pr`

6. Click **Create**

## Step 5: Configure Environments

### Create Environments:

1. Go to **Settings** → **Environments**
2. Click **New environment**

Create three environments:

#### Sandbox Environment
- Name: `sandbox`
- No protection rules needed
- Add environment secrets (if needed for override)

#### Staging Environment
- Name: `staging`
- Protection rules:
  - ✅ Required reviewers: 0 (auto-deploy)
  - Wait timer: 0 minutes

#### Production Environment
- Name: `production`
- Protection rules:
  - ✅ Required reviewers: 1-2 (configure your team)
  - Wait timer: 0 minutes (or add a delay if desired)
  - Deployment branches: Selected branches → Only `main`

## Step 6: Add Your AutoPkg Recipes

### Add recipes to the repository:

```zsh
# Create your recipe file
cd autopkg/recipes

# Example: Add a Firefox recipe
touch Firefox.jamf.recipe

# Add your recipe content (see example recipes)
# Commit and push
git add .
git commit -m "feat: Add Firefox AutoPkg recipe"
git push
```

### Recipe Requirements:
- Must end with `.recipe` or `.recipe.yaml`
- Must include proper Jamf processors
- Test locally with AutoPkg before committing

## Step 7: Test the Pipeline

### Test with a Feature Branch:

```zsh
# Create a test branch
git checkout -b feat-test-deployment

# Make a small change (e.g., add a comment to README)
echo "# Test" >> README.md

# Commit and push
git add .
git commit -m "feat: Test deployment pipeline"
git push -u origin feat-test-deployment
```

### Verify Workflow Execution:

1. Go to **Actions** tab in GitHub
2. Watch the "Sandbox Testing" workflow run
3. Check the logs for any errors
4. Verify deployment report in workflow summary

### Create a Test PR:

```zsh
# On GitHub, create a PR from feat-test-deployment to main
# Title: "feat: Test deployment pipeline"
# Description: "Testing the CI/CD pipeline"
```

1. Verify PR validation passes
2. Verify sandbox tests pass
3. Merge the PR
4. Watch staging deployment
5. Check Release Please PR creation

### Test Production Deployment:

1. Review the Release Please PR
2. Merge the Release Please PR
3. Watch the production deployment
4. Verify packages in Production Jamf Pro

## Step 8: Configure Notifications (Optional)

### Slack Integration:

Add Slack webhook URL as a secret:
```
Name: SLACK_WEBHOOK_URL
Value: <your-slack-webhook-url>
```

### Email Notifications:

GitHub will send email notifications by default to watchers of the repository.

Configure in: **Settings** → **Notifications**

## Step 9: Team Onboarding

### Share this information with your team:

1. **Repository URL**: `<your-repo-url>`
2. **Branch naming convention**: `feat-*` or `fix-*`
3. **PR title format**: `feat:`, `fix:`, or `chore:` followed by description
4. **Workflow process**: Feature → Sandbox → Staging → Production
5. **Documentation**: Point to README.md

### Create a team guide:

```markdown
# Quick Start for Team

1. Clone the repo
2. Create a feature branch: `git checkout -b feat-my-change`
3. Add/modify recipes in `autopkg/recipes/`
4. Test locally with AutoPkg
5. Commit: `git commit -m "feat: Description"`
6. Push and create PR
7. Wait for sandbox testing
8. Request reviews
9. Merge to deploy to staging
```

## Step 10: Maintenance Tasks

### Regular Maintenance:

1. **Rotate API credentials** every 90 days
2. **Review workflow runs** weekly
3. **Update AutoPkg** version in workflows as needed
4. **Monitor deployment reports** for failures
5. **Update dependencies** (Python packages, actions)

### Monthly Review:

- Review all deployed packages
- Audit failed deployments
- Update documentation as needed
- Review and optimise workflows

## Troubleshooting

### Sandbox Workflow Fails

**Problem**: Authentication errors

**Solution**:
1. Verify secrets are correct in GitHub
2. Test credentials manually with curl
3. Check API client permissions in Jamf Pro
4. Ensure API client is enabled

### PR Validation Fails

**Problem**: Branch naming error

**Solution**:
1. Ensure branch starts with `feat-` or `fix-`
2. Rename branch: `git branch -m feat-new-name`
3. Force push: `git push -f origin feat-new-name`

### Release Please Not Creating PR

**Problem**: No commits since last release

**Solution**:
1. Ensure commits follow conventional format
2. Check commit messages include `feat:` or `fix:`
3. Review Release Please workflow logs

### Production Deployment Fails

**Problem**: Package not in staging

**Solution**:
1. Ensure staging deployment completed successfully
2. Verify package exists in Staging Jamf Pro
3. Check staging deployment logs
4. Re-run staging deployment if needed

## Additional Resources

- [AutoPkg Documentation](https://github.com/autopkg/autopkg/wiki)
- [Jamf Pro API Documentation](https://developer.jamf.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Release Please Documentation](https://github.com/googleapis/release-please)
- [Conventional Commits](https://www.conventionalcommits.org/)

## Support

For issues or questions:
- Create an issue in this repository
- Contact: David Crosby (Bing) - bing@bing-bong.co.uk
- Check workflow logs in the Actions tab

## Security Considerations

### Best Practices:
- ✅ Never commit secrets or credentials
- ✅ Regularly rotate API credentials
- ✅ Use branch protection rules
- ✅ Require code reviews for production
- ✅ Monitor workflow runs for suspicious activity
- ✅ Use GitHub's security features (Dependabot, CodeQL)

### Incident Response:
If credentials are compromised:
1. Immediately revoke API clients in Jamf Pro
2. Create new API clients
3. Update GitHub secrets
4. Review recent deployments
5. Notify team and stakeholders

## Conclusion

Your AutoPkg to Jamf Pro CI/CD pipeline is now set up! 🎉

Test thoroughly in Sandbox before promoting to Production.

Remember:
- Always use feature branches
- Write clear commit messages
- Request reviews for all PRs
- Monitor deployment reports
- Keep documentation updated

Happy deploying! 🚀
