# Vercel deployment

The static field guide is deployed from `website/` in the
`ai-optimization-field-guide` Vercel project.

## GitHub Actions automation

Workflow: `.github/workflows/vercel-deploy.yml`

- Pushes to `main` that change `website/**` deploy to Vercel Production.
- Pull requests targeting `main` that change `website/**` receive Preview deployments.
- Fork pull requests do not receive deployment credentials.
- The workflow can also be started manually with `workflow_dispatch`.

## Required GitHub secret

Add a repository Actions secret named `VERCEL_TOKEN`:

1. In Vercel, create a personal access token with access to the team that owns the field-guide project.
2. In GitHub, open **Settings → Secrets and variables → Actions → New repository secret**.
3. Set the name to `VERCEL_TOKEN` and paste the token as the value.
4. Do not commit the token, put it in workflow YAML, or send it in chat.

The workflow already supplies the known Vercel team and project IDs as non-secret identifiers.
A token is not stored in this repository by the automation authoring process.

## First-run validation

After the workflow is merged into `main` and the secret is configured, make a small
website change or use the manual workflow trigger. Confirm that the production run
finishes successfully and that the Vercel deployment is marked Ready.

The existing Vercel project is not Git-connected. This GitHub Actions workflow uses
the Vercel CLI and the existing project IDs, so it automates the current project
without creating a duplicate Vercel project or moving its domains.
