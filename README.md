# WZ INTEL
Personal display of MetaRadar's recommended builds. Free GitHub Pages hosting.

1. Create a public GitHub repository named `warzone-meta`.
2. Extract this ZIP. Upload all contents including the hidden `.github` directory (GitHub Desktop or git is easiest; for browser upload, create `.github/workflows/update.yml` separately if hidden files are skipped).
3. In repository Settings > Pages, choose GitHub Actions as source.
4. Under Actions, select Update meta > Run workflow. The first successful run fetches the data and deploys the website. The deployment link appears in Actions or Settings > Pages.
5. Scheduled refresh runs hourly, subject to GitHub scheduling delays. Do not repeatedly run manually: MetaRadar requests no more than one fetch per hour per feed.

No API key. If the upstream feed fails, the previous deployed cache remains available. GitHub may disable scheduled runs in inactive public repositories after 60 days. This is a personal display only, not a competing ranking service. Data by https://metaradar.gg/; terms https://metaradar.gg/developers.

For local preview, run `python3 update.py` then `python3 -m http.server 8000` and visit http://localhost:8000. Separate Resurgence/BR, TTK, pick rates and individual creator feeds are not provided by the documented endpoint; weapon links lead to the source for more detail.
