// Live links use the current locator; immutable source documents stay untouched.
export function validLink(value) {
  try {
    const url = new URL(value);
    if (url.protocol !== 'https:' || url.hostname !== 'github.com' || url.username || url.password) return null;
    const roots = ['/bombadil-labs/research-lab', '/bombadil-labs/ym-frontier-lab',
      '/yang-mills-group/OpenAI-YM-20261028', '/rohanarun/yang-mills-mass-gap-auto-research'];
    if (!roots.some(root => url.pathname === root || url.pathname.startsWith(root + '/'))) return null;
    url.pathname = url.pathname.replace(/^\/bombadil-labs\/ym-frontier-lab(?=\/|$)/, '/bombadil-labs/research-lab');
    return url.toString();
  } catch { return null; }
}
