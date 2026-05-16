import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const getSystemStatus = async () => {
  const res = await api.get('/status');
  return res.data;
};

export const getRecentPosts = async () => {
  const res = await api.get('/posts');
  return res.data;
};

export const getAnalytics = async () => {
  const res = await api.get('/analytics');
  return res.data;
};

export const getAdSenseData = async () => {
  const res = await api.get('/adsense');
  return res.data;
};

export const triggerPost = async (topic: string) => {
  const res = await api.post('/trigger', { topic });
  return res.data;
};

export const pauseSystem = async () => {
  const res = await api.post('/pause');
  return res.data;
};

export const resumeSystem = async () => {
  const res = await api.post('/resume');
  return res.data;
};

// ── Sites ─────────────────────────────────────────────
export const getSites = async () => {
  const res = await api.get('/sites');
  return res.data;
};

export const testSiteConnection = async (payload: any) => {
  const res = await api.post('/sites/test', payload);
  return res.data;
};

export const addSite = async (name: string, url: string, platform: string, api_key: string) => {
  // In the backend, we expect SiteConfig model for /sites
  // But usually we'd pass individual fields. Let's match the backend expectation.
  const [username, password] = api_key.split(':');
  const res = await api.post('/sites', { name, url, platform, username, password });
  return res.data;
};

export const deleteSite = async (id: number | string) => {
  const res = await api.delete(`/sites/${id}`);
  return res.data;
};

export const WS_URL = API_BASE_URL.replace('http', 'ws') + '/ws';
