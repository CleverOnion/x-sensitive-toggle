// 打开设置页面
document.getElementById('btnOpen').addEventListener('click', async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  const settingsUrl = 'https://x.com/settings/content_you_see';

  if (tab && tab.url && (tab.url.includes('twitter.com') || tab.url.includes('x.com'))) {
    await chrome.tabs.update(tab.id, { url: settingsUrl });
  } else {
    await chrome.tabs.create({ url: settingsUrl });
  }

  window.close();
});
