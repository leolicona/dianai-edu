# GitHub Secrets Setup Guide

## Required Secrets

To enable the CI/CD pipeline, you need to set up the following secrets in your GitHub repository:

### 1. Navigate to Repository Settings
- Go to your repository on GitHub
- Click on "Settings" tab
- Click on "Secrets and variables" > "Actions"

### 2. Add Repository Secrets

Add the following secrets:

#### AWS_ACCESS_KEY_ID
- Your AWS access key ID
- Should have permissions to deploy CloudFormation, Lambda, S3, API Gateway, etc.

#### AWS_SECRET_ACCESS_KEY
- Your AWS secret access key
- Corresponds to the access key ID above

### 3. Create GitHub Environments (Optional but Recommended)

For better security and approval workflows:

1. Go to Settings > Environments
2. Create three environments:
   - `dev`
   - `qa` 
   - `prod`

3. For the `prod` environment, consider adding:
   - Required reviewers
   - Deployment protection rules
   - Environment secrets if different AWS accounts are used

### 4. AWS IAM User/Role Permissions

Your AWS user/role should have the following managed policies:
- `AWSCloudFormationFullAccess`
- `IAMFullAccess` 
- `AmazonS3FullAccess`
- `AWSLambda_FullAccess`
- `AmazonAPIGatewayAdministrator`
- `CloudWatchFullAccess`
- `AWSResourceGroupsAndTagsAPIFullAccess`

Or create a custom policy with the minimum required permissions.

### 5. Optional: Different AWS Accounts per Environment

If using separate AWS accounts for each environment:

1. Create environment-specific secrets:
   - In `dev` environment: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`
   - In `qa` environment: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`  
   - In `prod` environment: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`

2. Update the workflow to use environment secrets instead of repository secrets.

## Testing the Setup

1. Create a feature branch: `git checkout -b feature/test-pipeline`
2. Make a small change and push: `git push origin feature/test-pipeline`
3. Check the Actions tab to see if the pipeline runs
4. Merge to `develop` to test QA deployment
5. Merge to `main` to test production deployment
