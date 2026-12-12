// This script is included only for products with a configured release repository.
async function showLatestRelease(panel) {
  const { repository, later, loading, error } = panel.dataset;
  const status = panel.querySelector('[role="status"]');
  const list = panel.querySelector("ul");
  const primary = panel.querySelector("[data-primary-download]");
  panel.addEventListener("click", event => {
    if (event.target.closest("[data-primary-download], .release-assets a")) {
      document.querySelector("#download-thanks").showModal();
    }
  });
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 10000);
  status.textContent = loading;

  try {
    const response = await fetch(`https://api.github.com/repos/${repository}/releases/latest`, {
      headers: { Accept: "application/vnd.github+json" },
      credentials: "omit",
      signal: controller.signal
    });
    if (response.status === 404) {
      status.textContent = primary ? "" : later;
      return;
    }
    if (!response.ok) throw new Error("Release lookup failed");
    const release = await response.json();
    if (release.draft || release.prerelease) {
      status.textContent = later;
      return;
    }
    const published = new Date(release.published_at);
    if (!release.published_at || !Number.isFinite(published.getTime()) ||
        typeof release.tag_name !== "string" || !release.tag_name.trim() || !Array.isArray(release.assets)) {
      throw new Error("Incomplete release metadata");
    }

    const links = [];
    const prefix = `/${repository}/releases/download/`.toLowerCase();
    for (const asset of release.assets) {
      if (asset?.state !== "uploaded" || typeof asset.name !== "string" || !asset.name.trim() ||
          !URL.canParse(asset.browser_download_url)) continue;
      const url = new URL(asset.browser_download_url);
      if (url.origin !== "https://github.com" || url.username || url.password ||
          !url.pathname.toLowerCase().startsWith(prefix)) continue;
      if (primary && url.href === primary.href) continue;
      const link = document.createElement("a");
      link.href = url.href;
      link.textContent = asset.name;
      const item = document.createElement("li");
      item.append(link);
      links.push(item);
    }
    const date = new Intl.DateTimeFormat(document.documentElement.lang, {
      dateStyle: "long", timeZone: "UTC"
    }).format(published);
    document.querySelector("#release-version").textContent = release.tag_name;
    const hasPrimary = primary && release.assets.some(asset => asset?.browser_download_url === primary.href);
    if (primary && !hasPrimary && links.length) primary.remove();
    status.textContent = [release.tag_name, date, ...(links.length || primary ? [] : [later])].join(" · ");
    list.replaceChildren(...links);
    list.hidden = !links.length;
  } catch {
    status.textContent = primary ? "" : error;
  } finally {
    clearTimeout(timeout);
  }
}

showLatestRelease(document.querySelector("#release"));
