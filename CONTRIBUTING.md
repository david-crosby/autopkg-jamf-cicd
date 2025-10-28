# Contributing Guide

Thank you for contributing to the AutoPkg Jamf CI/CD pipeline! This guide will help you understand our workflow and contribution standards.

## Quick Start

1. **Fork or clone the repository**
2. **Create a feature branch** with the correct prefix
3. **Make your changes**
4. **Test locally** if possible
5. **Push and create a PR**
6. **Address review comments**
7. **Merge after approval**

## Branch Naming Convention

All branches must use one of these prefixes:

- `feat-*`: New features or applications
  - Example: `feat-add-zoom-recipe`
- `fix-*`: Bug fixes or corrections
  - Example: `fix-chrome-deployment-issue`

### Creating a Branch

```zsh
# Ensure you're on main and it's up to date
git checkout main
git pull

# Create your feature branch
git checkout -b feat-your-feature-name

# Or for bug fixes
git checkout -b fix-your-bugfix-name
```

## Commit Message Convention

We follow [Conventional Commits](https://www.conventionalcommits.org/):

### Format
```
<type>: <description>

[optional body]

[optional footer]
```

### Types
- `feat`: New feature or capability
- `fix`: Bug fix
- `chore`: Maintenance tasks, dependency updates
- `docs`: Documentation changes
- `refactor`: Code refactoring without behaviour change

### Examples

**Good commit messages:**
```
feat: Add Firefox AutoPkg recipe

Added Firefox.jamf.recipe with auto-update capability.
Includes policy configuration for self-service deployment.

feat: Add support for multiple Jamf categories

Allows recipes to specify custom categories.
Updated deployment script to handle category creation.

fix: Correct Chrome package version detection

Fixed issue where version string was incorrectly parsed.
Now properly extracts version from Info.plist.

chore: Update Python dependencies

Updated requests to 2.31.0 for security patch.
```

**Bad commit messages:**
```
update stuff
fix
Added new recipe
WIP
```

## Pull Request Guidelines

### PR Title

Your PR title must follow the commit convention:

```
feat: Add support for new application
fix: Resolve deployment timeout issue
chore: Update AutoPkg version
```

### PR Description

Include:

1. **What**: What changes are being made?
2. **Why**: Why are these changes needed?
3. **How**: How were the changes implemented?
4. **Testing**: How to test these changes?

### PR Template

```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] feat: New feature
- [ ] fix: Bug fix
- [ ] chore: Maintenance
- [ ] docs: Documentation

## Changes Made
- List specific changes
- One per line
- Be detailed

## Testing
- How to test these changes
- Expected behaviour
- Screenshots if relevant

## Checklist
- [ ] Code follows project style
- [ ] Tested in sandbox environment
- [ ] Documentation updated
- [ ] No secrets committed
```

## Development Workflow

### 1. Local Development

```zsh
# Install dependencies
pip install -r requirements.txt

# Validate your recipes
python scripts/validate-packages.py

# Test your changes locally (if possible)
autopkg run YourRecipe.recipe
```

### 2. Testing in Sandbox

Push your feature branch to automatically trigger sandbox testing:

```zsh
git push -u origin feat-your-feature
```

Monitor the workflow in the Actions tab.

### 3. Creating a Pull Request

1. Ensure sandbox testing passed
2. Go to GitHub and create a PR
3. Use a descriptive title with proper prefix
4. Fill out the PR description completely
5. Request reviews from team members
6. Address any review comments

### 4. After PR Approval

1. Ensure all checks pass
2. Merge the PR
3. Staging deployment will automatically trigger
4. Monitor the staging deployment

### 5. Production Release

1. Wait for Release Please to create a release PR
2. Review the automatically generated changelog
3. Merge the release PR when ready
4. Production deployment will automatically trigger

## Code Standards

### Python Scripts

- Follow PEP 8 style guide
- Use type hints where appropriate
- Include docstrings for functions and classes
- Handle errors gracefully
- Use meaningful variable names

**Example:**

```python
def deploy_package(package_path: str, jamf_url: str) -> bool:
    """
    Deploy a package to Jamf Pro.
    
    Args:
        package_path: Path to the package file
        jamf_url: URL of Jamf Pro instance
        
    Returns:
        True if deployment successful, False otherwise
    """
    try:
        # Implementation
        return True
    except Exception as e:
        print(f"Error deploying package: {e}")
        return False
```

### AutoPkg Recipes

- Use descriptive identifiers
- Include proper metadata
- Document any custom keys
- Test recipes before committing
- Follow AutoPkg best practices

### Shell Scripts

- Use `#!/usr/bin/env zsh` shebang
- Include error handling with `set -e`
- Add comments for complex logic
- Use meaningful variable names
- Quote variables: `"${VARIABLE}"`

## Adding New AutoPkg Recipes

1. Create recipe file in `autopkg/recipes/`
2. Name format: `ApplicationName.jamf.recipe`
3. Test locally with AutoPkg
4. Validate with our validation script
5. Commit with appropriate message
6. Create PR

### Recipe Checklist

- [ ] Recipe file properly formatted
- [ ] All required fields present
- [ ] Tested locally with AutoPkg
- [ ] Passes validation script
- [ ] Documentation updated if needed
- [ ] PR created with proper title

## Modifying Workflows

Workflow changes require careful review:

1. Test changes in a fork first
2. Document all changes thoroughly
3. Explain impact on existing deployments
4. Request review from multiple team members
5. Test in sandbox before production

## Security Guidelines

### Never Commit:
- ❌ API credentials
- ❌ Passwords or secrets
- ❌ Private keys
- ❌ Access tokens
- ❌ Sensitive configuration

### Always:
- ✅ Use GitHub Secrets for credentials
- ✅ Review code for sensitive data
- ✅ Use `.gitignore` properly
- ✅ Follow principle of least privilege
- ✅ Report security issues privately

### Checking for Secrets

Before committing:

```zsh
# Check for potential secrets
git grep -i -E '(password|secret|api[_-]?key|token|credential).*=.*["\047]'

# If anything found, remove it before committing
```

## Testing Guidelines

### Local Testing

When possible, test locally before pushing:

```zsh
# Validate recipes
python scripts/validate-packages.py

# Test deployment script (dry run)
python scripts/deploy-to-jamf.py \
  --environment sandbox \
  --recipes autopkg/recipes/*.recipe \
  --dry-run true
```

### Sandbox Testing

Every feature branch is automatically tested in sandbox:
- AutoPkg recipes are run
- Packages are uploaded
- Policies are created
- Results are reported

### Manual Testing

For critical changes:
1. Test in sandbox manually
2. Verify in Jamf Pro console
3. Check logs and reports
4. Test rollback if needed

## Documentation

Update documentation when:
- Adding new features
- Changing workflows
- Modifying scripts
- Adding new recipes

### Documentation Files
- `README.md`: Main documentation
- `SETUP.md`: Setup instructions
- `CONTRIBUTING.md`: This file
- Inline code comments
- Workflow comments

## Getting Help

### Resources
- **Documentation**: Start with README.md and SETUP.md
- **Actions Logs**: Check workflow runs for errors
- **Issues**: Search existing issues
- **Team**: Ask in team channels

### Reporting Issues

When reporting issues, include:
1. Clear description of the problem
2. Steps to reproduce
3. Expected vs actual behaviour
4. Relevant logs or screenshots
5. Environment details

### Asking Questions

Before asking:
1. Check documentation
2. Search existing issues
3. Review workflow logs
4. Try troubleshooting steps

When asking:
- Be specific
- Provide context
- Include relevant details
- Be patient and respectful

## Review Process

### For Reviewers

When reviewing PRs:
1. Check code quality and style
2. Verify tests pass
3. Review security implications
4. Test changes if critical
5. Provide constructive feedback
6. Approve or request changes

### For Authors

When receiving feedback:
1. Address all comments
2. Make requested changes
3. Respond to questions
4. Re-request review when ready
5. Don't take feedback personally

## Release Process

Releases are automated via Release Please:

1. Merge PRs to main (deploys to staging)
2. Release Please creates a release PR
3. Review the changelog
4. Merge release PR (deploys to production)

### Versioning

We use [Semantic Versioning](https://semver.org/):
- **MAJOR**: Breaking changes
- **MINOR**: New features (backward-compatible)
- **PATCH**: Bug fixes (backward-compatible)

Release Please automatically determines version based on commits.

## Communication

### Channels
- **GitHub Issues**: Bug reports, feature requests
- **Pull Requests**: Code reviews, discussions
- **Team Chat**: Quick questions, coordination

### Best Practices
- Be respectful and professional
- Use clear, concise language
- Provide context and details
- Respond promptly to reviews
- Help other contributors

## Continuous Improvement

We're always improving our processes:
- Suggest improvements via issues
- Propose workflow enhancements
- Share learnings with the team
- Document lessons learned
- Update this guide as needed

## License

By contributing, you agree that your contributions will be licensed under the same license as this project.

## Questions?

If you have questions about contributing:
- Review this guide and other documentation
- Check existing issues and PRs
- Ask in team channels
- Contact: David Crosby (Bing) - bing@bing-bong.co.uk

Thank you for contributing! 🎉
