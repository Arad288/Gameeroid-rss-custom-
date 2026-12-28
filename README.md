# GameeRoid Custom RSS

A small GitHub Pages feed that republishes the public GameeRoid Telegram RSS feed with a short title and a custom green icon.

## Setup

1. Create a **public** GitHub repository (for example, `gameeroid-rss`).
2. Upload all files and folders from this project to the repository root. Keep `.github/workflows/refresh.yml` in that exact location.
3. In the repository, open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**.
5. Select branch **main** and folder **/docs**, then Save.
6. Open **Actions → Refresh GameeRoid RSS → Run workflow** once. Wait for it to finish successfully.
7. Your feed URL will be:

   `https://YOUR-USERNAME.github.io/gameeroid-rss/`

   The direct XML URL is:

   `https://YOUR-USERNAME.github.io/gameeroid-rss/index.xml`

   Use the direct `index.xml` URL in Smart Launcher.

The workflow refreshes the feed twice per hour. GitHub Pages and GitHub Actions are free for public repositories within GitHub's standard usage limits.

## Notes

- The feed content comes from `https://rsshub.rssforever.com/telegram/channel/gameeroid`.
- The title is changed to `GameeRoid`, and the channel image is replaced with `docs/gameeroid.svg`.
- Individual article titles, descriptions, dates, and links are kept from the source feed.
- This is a community-made feed wrapper, not an official GameeRoid service.
