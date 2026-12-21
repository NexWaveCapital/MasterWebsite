# NexWave Capital — website source

NexWave Capital's corporate website linking OpenFloor Academy and the Tradopus development preview. This package contains the approved website design and original logo assets.

## Development
The site is static HTML/CSS/JavaScript. No dependencies, backend, environment secrets or build process are required.

```sh
python3 scripts/validate.py
node --check dist/main.js
python3 -m http.server 8080 --directory dist
```

Open http://localhost:8080.

## GitHub release workflow

Use a private repository (suggested name: `nexwave-capital-website`).

- `main` is the production branch.
- `dev` is the development and preview branch.
- Create changes on `dev` or feature branches; verify the preview and open a pull request into `main`.
- The included GitHub Actions workflow validates both branches. Deployment is configured separately in the selected hosting provider.

First-time push from an extracted package (replace the placeholder with the actual repository URL):

```sh
git init -b main
git add .
git commit -m "Initial NexWave Capital website"
git remote add origin https://github.com/OWNER/nexwave-capital-website.git
git push -u origin main
git switch -c dev
git push -u origin dev
```

Authenticate securely through GitHub CLI or your existing approved Git credential manager. Never commit a token or password.

## Recommended Cloudflare Pages Git integration

Create a Pages project using the GitHub repository.
- Production branch: `main`
- Preview branch: `dev` (enable preview deployments for it)
- Framework preset: None
- Build command: leave empty (the static site is already built)
- Build output directory: `dist`

Cloudflare provides the production and preview URLs after deployment. Confirm both before attaching a custom domain. To attach the apex domain `nexwavecapital.net` to Cloudflare Pages, the domain must be a Cloudflare zone using Cloudflare nameservers. Hostinger can remain the registrar. Do not switch nameservers without migrating and verifying all DNS records, especially OpenFloor and email.

Official documentation:
- https://developers.cloudflare.com/pages/configuration/git-integration/
- https://developers.cloudflare.com/pages/configuration/custom-domains/

## Alternative hosting

The `dist` directory is deployable directly to a compatible static website host. If using the existing ChatGPT Sites deployment, GitHub is a separate source repository; GitHub pushes will not automatically update that Site unless a supported deployment integration is configured. For Hostinger web hosting, upload the **contents** of `dist` to the selected website document root after ensuring that the existing website and DNS records are backed up.

## DNS safety

Apex production hostname: `nexwavecapital.net`. Set only the exact new provider-issued DNS records at the authoritative DNS provider. Do not replace the `openfloor.nexwavecapital.net` record or any mail records. Production DNS changes require verification and approval; no DNS was changed when this package was created.
