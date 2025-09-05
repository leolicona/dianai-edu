# Deployment Guide

## Environment Strategy

This project uses a three-environment deployment strategy:

- **Development (dev)**: Feature branches and local development
- **QA (qa)**: Integration testing and staging
- **Production (prod)**: Live production environment

## Branch Strategy

- `feature/*` branches → Deploy to **dev** environment
- `develop` branch → Deploy to **qa** environment  
- `main` branch → Deploy to **prod** environment

## Manual Deployment Commands

### Local Development
```bash
# Build the application
sam build

# Deploy to dev environment
sam deploy --config-env dev

# Deploy to qa environment
sam deploy --config-env qa

# Deploy to prod environment  
sam deploy --config-env prod
```

### Testing Locally
```bash
# Run unit tests
cd tests/unit && python -m pytest . -v

# Run integration tests (requires deployed stack)
cd tests/integration && python -m pytest . -v

# Start local API Gateway
sam local start-api

# Test local endpoint
curl http://127.0.0.1:3000/hello
```

## Automated Deployment (CI/CD)

### Triggers
- **Push to feature branch**: Deploys to dev environment
- **Push to develop**: Deploys to qa environment
- **Push to main**: Deploys to prod environment
- **Pull request**: Runs tests only (no deployment)

### Pipeline Stages
1. **Determine Environment**: Based on branch name
2. **Test**: Run unit tests and linting
3. **Build & Deploy**: Build SAM app and deploy to AWS
4. **Integration Test**: Test deployed endpoints (dev/qa only)
5. **Cleanup**: Remove dev stacks when PR is closed

## Environment Configuration

Each environment has its own parameter file in `environments/`:

- `dev-params.json`: Development settings
- `qa-params.json`: QA/staging settings  
- `prod-params.json`: Production settings

## Stack Naming Convention

- **Dev**: `dianai-edu-dev-{run-number}` (temporary)
- **QA**: `dianai-edu-qa` (persistent)
- **Prod**: `dianai-edu-prod` (persistent)

## Monitoring Deployed Stacks

### View Stack Outputs
```bash
# Get API endpoint URL
aws cloudformation describe-stacks \
  --stack-name dianai-edu-prod \
  --query 'Stacks[0].Outputs[?OutputKey==`HelloWorldApi`].OutputValue' \
  --output text

# Get S3 bucket name
aws cloudformation describe-stacks \
  --stack-name dianai-edu-prod \
  --query 'Stacks[0].Outputs[?OutputKey==`S3Bucket`].OutputValue' \
  --output text
```

### View Logs
```bash
# View Lambda logs
sam logs -n HelloWorldFunction --stack-name dianai-edu-prod --tail

# View logs for specific environment
sam logs -n HelloWorldFunction --stack-name dianai-edu-qa --tail
```

## Troubleshooting

### Common Issues

1. **Stack already exists**: Use `--capabilities CAPABILITY_IAM` flag
2. **S3 bucket name conflicts**: Bucket names are globally unique
3. **Permission denied**: Check AWS IAM permissions
4. **GitHub Actions failing**: Verify secrets are set correctly

### Cleanup Commands
```bash
# Delete a stack
aws cloudformation delete-stack --stack-name dianai-edu-dev-123

# List all stacks
aws cloudformation list-stacks --stack-status-filter CREATE_COMPLETE UPDATE_COMPLETE

# Empty S3 bucket before deletion (if needed)
aws s3 rm s3://bucket-name --recursive
```
