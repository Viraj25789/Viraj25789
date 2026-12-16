# Portfolio website: preview and publishing

This repository contains a static portfolio website built with HTML and CSS. It does not need a database, Python environment or paid hosting.

## Preview on your own computer

1. Clone or download this repository.
2. Open the repository folder.
3. Double-click `index.html` to preview it in your browser.

For a local web-server preview, open a terminal in the repository folder and run:

```bash
python -m http.server 8000
```

Then visit http://127.0.0.1:8000.

## Publish with GitHub Pages

The repository includes `.github/workflows/deploy-pages.yml`.

One-time GitHub setting:

1. Open https://github.com/Viraj25789/Viraj25789/settings/pages.
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. Save the setting.
4. Open the **Actions** tab and check **Deploy portfolio to GitHub Pages**. The next push to `main` will publish the site; you can also select **Run workflow**.

After a successful deployment, GitHub displays the published address in the Pages settings and workflow deployment. The expected address is https://viraj25789.github.io/; use it only after deployment succeeds.

## Update the website

Edit `index.html` for content and `styles.css` for design. Commit and push to `main`; the workflow publishes updates automatically.

## Important

- This static site links to project repositories; it does not host Flask, Streamlit, PHP or database applications.
- Do not put API keys, passwords, private contact details or database credentials here.
- Add real screenshots and live application URLs only after checking that they work.
