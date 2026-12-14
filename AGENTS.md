# Foxroar Studios project guidance

- Repository: `Foxroar/FOXROAR-STUDIOS`; app root: repository root (`index.html`); intended PR base: `main`.
- The current live ChatGPT Site is separate. Do not change it, link hosting, or create a Vercel project without Fox's approval. Keep archives and original media intact.
- Run `python3 tests/check_site.py` and `node --check script.js && node --check listings.js` before pushing.

## FOXROAR STANDING WORKFLOW

- Verify repository, app root, and production branch. Inventory active repos read-only and leave archives alone. Reuse existing hosting; ask before creating or linking anything. Keep sign-in required unless Fox approves public access. Use test data as needed.
- Preserve existing guidance when adding this workflow to each repo as you work on it. Include it in new app templates and show Fox the PR that saves it.
- For each change, test, push a review branch, and open or update a PR against the intended base. Confirm the protected Vercel Git Preview and GitHub Actions runnable ZIP match the PR head SHA; then test the changed interaction on that preview.
- Report in order: Safari preview and access requirement; actual PR link and status; exact-SHA Actions ZIP link (attach the runnable ZIP where supported, and give a separate exact-SHA full source ZIP if requested); SHA, checks passed, and one iPad test.
- No dashboard visit, merge, or manual upload is needed to test. Never merge, push to production, or publish live without Fox's approval. State blockers and the one next step, with no substitute public site, stale build, or local path. If already merged, link the existing PR and say so.
