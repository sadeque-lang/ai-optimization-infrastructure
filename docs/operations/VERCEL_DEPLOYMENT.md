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


## Production verification — 2 January 2027

- Vercel project `ai-optimization-field-guide` retains the stable domain `https://ai-optimization-field-guide.vercel.app`.
- Latest inspected production deployment is READY: `dpl_4TMQctgLepi4sJfFh1sYGfXyZXGY`, built from main commit `264e79b919013ea619c24051ed3293382d0ad05e`.
- The main baseline after the full audit is `264e79b919013ea619c24051ed3293382d0ad05e`; later commits only refresh the compact master and dependency policy, not website files.
- Repository quality CI passed on the full audit commit: [53290235950](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53290235950). Vercel production workflow [53290235955](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53290235955) succeeded.
- Browser route checks, remote image delivery, mobile rendering, keyboard navigation and accessibility checks remain outstanding. Deployment READY is not browser QA.
