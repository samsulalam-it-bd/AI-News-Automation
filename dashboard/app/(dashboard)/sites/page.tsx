'use client';

import { useState, useEffect } from 'react';
import { 
  Plus, 
  Globe, 
  Key, 
  Link as LinkIcon, 
  Trash2, 
  CheckCircle, 
  AlertCircle,
  Settings,
  Shield,
  Layout,
  ExternalLink,
  Zap,
  Server,
  Terminal,
  Unlink,
  Lock,
  User,
  Activity,
  HardDrive
} from 'lucide-react';
import { getSites, addSite, deleteSite, testSiteConnection } from '@/lib/api';
import clsx from 'clsx';

export default function SitesManager() {
  const [sites, setSites] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [showAddModal, setShowAddModal] = useState(false);
  const [testStatus, setTestStatus] = useState<'idle' | 'testing' | 'success' | 'failed'>('idle');
  
  const [newSite, setNewSite] = useState({
    name: '',
    url: '',
    platform: 'wordpress',
    username: '',
    password: ''
  });

  useEffect(() => {
    fetchSites();
  }, []);

  async function fetchSites() {
    try {
      const data = await getSites();
      setSites(data);
    } catch (error) {
      console.error("Site Sync Failed", error);
    } finally {
      setLoading(false);
    }
  }

  const handleTestConnection = async () => {
    setTestStatus('testing');
    try {
      const res = await testSiteConnection({
        name: newSite.name,
        url: newSite.url,
        platform: newSite.platform,
        username: newSite.username,
        password: newSite.password
      });
      
      if (res.success) {
        setTestStatus('success');
      } else {
        setTestStatus('failed');
        console.error("Test Failed:", res.error);
      }
    } catch (error) {
      setTestStatus('failed');
      console.error("Connection Error:", error);
    }
  };

  const handleAddSite = async (e: React.FormEvent) => {
    e.preventDefault();
    if (testStatus !== 'success') {
      alert("Please test connection successfully before saving.");
      return;
    }
    try {
      const credentials = `${newSite.username}:${newSite.password}`;
      await addSite(newSite.name, newSite.url, newSite.platform, credentials);
      setShowAddModal(false);
      setNewSite({ name: '', url: '', platform: 'wordpress', username: '', password: '' });
      setTestStatus('idle');
      fetchSites();
    } catch (error) {
      console.error("Add Site Failed:", error);
      alert("Registration Aborted");
    }
  };

  const handleDelete = async (id: number) => {
    if (confirm("Permanently disconnect this neural node?")) {
      try {
        await deleteSite(id);
        fetchSites();
      } catch (error) {
        alert("Disconnect Failed");
      }
    }
  };

  return (
    <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-700 bg-slate-950 p-6 min-h-screen">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-6">
        <div>
          <div className="flex items-center space-x-3 mb-2">
            <Globe className="w-8 h-8 text-indigo-500" />
            <h1 className="text-4xl font-black italic tracking-tighter text-white uppercase">Site Network</h1>
          </div>
          <p className="text-slate-500 text-sm font-bold ml-11">Management of autonomous publishing endpoints and WordPress integrations.</p>
        </div>
        <button 
          onClick={() => setShowAddModal(true)}
          className="bg-white text-slate-950 px-8 py-4 rounded-[1.5rem] font-black text-xs uppercase tracking-widest flex items-center shadow-[0_10px_40px_rgba(255,255,255,0.1)] hover:scale-105 transition-all active:scale-95"
        >
          <Plus className="w-4 h-4 mr-2 stroke-[3]" /> Connect Endpoint
        </button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Sites Cluster */}
        <div className="lg:col-span-8 space-y-6">
          {loading ? (
            <div className="bg-slate-900/30 p-20 rounded-[2.5rem] border border-dashed border-slate-800 flex flex-col items-center justify-center">
              <Activity className="w-12 h-12 text-indigo-500/30 animate-spin mb-6" />
              <p className="text-slate-500 font-black uppercase tracking-widest text-[10px]">Synchronizing Nodes...</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {sites.map((site) => (
                <div key={site.id} className="bg-slate-900/50 border border-slate-800 p-8 rounded-[2.5rem] shadow-2xl hover:border-indigo-500/30 transition-all group relative overflow-hidden">
                  {/* Decorative background element */}
                  <div className="absolute -right-8 -top-8 w-24 h-24 bg-indigo-500/5 rounded-full blur-2xl group-hover:bg-indigo-500/10 transition-all" />
                  
                  <div className="flex justify-between items-start mb-6">
                    <div className="w-14 h-14 bg-indigo-500/10 border border-indigo-500/20 rounded-2xl flex items-center justify-center text-indigo-400">
                      <HardDrive className="w-7 h-7" />
                    </div>
                    <div className="flex space-x-1 opacity-0 group-hover:opacity-100 transition-all">
                      <button className="p-2.5 bg-slate-800 text-slate-400 hover:text-indigo-400 rounded-xl transition-all border border-slate-700/50"><Settings className="w-4 h-4" /></button>
                      <button 
                        onClick={() => handleDelete(site.id)}
                        className="p-2.5 bg-slate-800 text-slate-400 hover:text-rose-500 rounded-xl transition-all border border-slate-700/50"
                      >
                        <Unlink className="w-4 h-4" />
                      </button>
                    </div>
                  </div>

                  <h4 className="text-xl font-black text-white italic tracking-tighter mb-1 uppercase">{site.name}</h4>
                  <p className="text-[10px] font-bold text-slate-500 truncate mb-6 flex items-center">
                    <LinkIcon className="w-3 h-3 mr-1.5 opacity-50" /> {site.url}
                  </p>

                  <div className="grid grid-cols-2 gap-4 mb-8">
                    <div className="bg-slate-950 p-4 rounded-2xl border border-slate-800">
                      <p className="text-[9px] text-slate-500 uppercase font-black mb-1 tracking-widest">Protocol</p>
                      <p className="text-sm font-black text-slate-200 capitalize italic">{site.platform}</p>
                    </div>
                    <div className="bg-slate-950 p-4 rounded-2xl border border-slate-800">
                      <p className="text-[9px] text-slate-500 uppercase font-black mb-1 tracking-widest">Connectivity</p>
                      <div className="flex items-center space-x-2">
                        <div className="w-1.5 h-1.5 bg-emerald-500 rounded-full shadow-[0_0_8px_rgba(16,185,129,0.5)]" />
                        <p className="text-xs font-black text-emerald-500 uppercase">Live</p>
                      </div>
                    </div>
                  </div>

                  <div className="flex items-center justify-between pt-6 border-t border-slate-800/50">
                    <div className="flex items-center space-x-2">
                      <ShieldCheckIcon className="w-4 h-4 text-indigo-400" />
                      <span className="text-[10px] font-black text-slate-400 uppercase tracking-widest">Encrypted</span>
                    </div>
                    <a 
                      href={site.url} 
                      target="_blank" 
                      className="px-4 py-2 bg-indigo-600/10 text-indigo-400 rounded-xl text-[10px] font-black uppercase tracking-widest hover:bg-indigo-600 hover:text-white transition-all flex items-center"
                    >
                      Audit <ExternalLink className="w-3 h-3 ml-2" />
                    </a>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Intelligence Sidebar */}
        <div className="lg:col-span-4 space-y-6">
          <div className="bg-gradient-to-br from-slate-900 to-slate-950 border border-slate-800 rounded-[2.5rem] p-8 text-white shadow-2xl relative overflow-hidden">
            <Shield className="absolute -right-6 -bottom-6 w-32 h-32 opacity-5 -rotate-12" />
            <h3 className="text-xl font-black italic tracking-tighter mb-6 uppercase flex items-center">
              <Lock className="w-5 h-5 mr-3 text-indigo-500" /> Protocol Guard
            </h3>
            <ul className="space-y-6">
              <li className="flex items-start">
                <div className="w-6 h-6 bg-indigo-500/20 rounded-lg flex items-center justify-center mr-4 mt-0.5 font-black text-[10px] text-indigo-400 border border-indigo-500/20">01</div>
                <div>
                  <p className="text-xs font-black uppercase tracking-tight mb-1 text-slate-200">Application Passwords</p>
                  <p className="text-[10px] font-bold text-slate-500 leading-relaxed">Mandatory for WordPress. Generate in Users → Profile. Never use main admin creds.</p>
                </div>
              </li>
              <li className="flex items-start">
                <div className="w-6 h-6 bg-indigo-500/20 rounded-lg flex items-center justify-center mr-4 mt-0.5 font-black text-[10px] text-indigo-400 border border-indigo-500/20">02</div>
                <div>
                  <p className="text-xs font-black uppercase tracking-tight mb-1 text-slate-200">REST API Authorization</p>
                  <p className="text-[10px] font-bold text-slate-500 leading-relaxed">Ensure Basic Auth or JWT is supported by your hosting environment.</p>
                </div>
              </li>
              <li className="flex items-start">
                <div className="w-6 h-6 bg-indigo-500/20 rounded-lg flex items-center justify-center mr-4 mt-0.5 font-black text-[10px] text-indigo-400 border border-indigo-500/20">03</div>
                <div>
                  <p className="text-xs font-black uppercase tracking-tight mb-1 text-slate-200">SSL Enforcement</p>
                  <p className="text-[10px] font-bold text-slate-500 leading-relaxed">Connections over non-HTTPS are blocked by the autonomous engine.</p>
                </div>
              </li>
            </ul>
          </div>

          <div className="bg-slate-900/50 p-8 rounded-[2.5rem] border border-slate-800 shadow-2xl">
            <h3 className="text-lg font-black text-white italic tracking-tighter uppercase mb-6 flex items-center">
              <Terminal className="w-5 h-5 mr-3 text-indigo-500" /> Neural Stats
            </h3>
            <div className="space-y-5">
              <NetworkStat label="Relay Latency" value="28ms" status="optimal" />
              <NetworkStat label="Packet Success" value="99.9%" status="optimal" />
              <NetworkStat label="Throughput" value="1.2GB/d" status="normal" />
            </div>
          </div>
        </div>
      </div>

      {/* Connection Modal */}
      {showAddModal && (
        <div className="fixed inset-0 bg-slate-950/80 backdrop-blur-xl z-50 flex items-center justify-center p-4">
          <div className="bg-slate-900 w-full max-w-lg rounded-[3rem] border border-slate-800 shadow-[0_30px_100px_rgba(0,0,0,0.5)] overflow-hidden animate-in zoom-in-95 duration-300">
            <div className="p-10 bg-indigo-600 text-white relative">
              <Zap className="absolute -right-4 -bottom-4 w-24 h-24 opacity-20" />
              <h3 className="text-3xl font-black italic tracking-tighter uppercase">Nexus Injection</h3>
              <p className="text-xs font-bold opacity-80 mt-1 uppercase tracking-widest">Connect a new WordPress neural node to the network.</p>
            </div>
            <form onSubmit={handleAddSite} className="p-10 space-y-6">
              <div className="grid grid-cols-2 gap-6">
                <div>
                  <label className="text-[10px] font-black uppercase text-slate-500 mb-2 block tracking-[0.2em]">Node Identifier</label>
                  <div className="relative">
                    <input 
                      type="text" 
                      placeholder="e.g. Tech Core"
                      required
                      value={newSite.name}
                      onChange={(e) => setNewSite({...newSite, name: e.target.value})}
                      className="w-full px-5 py-4 bg-slate-950 border border-slate-800 rounded-2xl text-white outline-none focus:ring-4 focus:ring-indigo-500/20 focus:border-indigo-500 text-sm font-bold transition-all"
                    />
                    <Settings className="w-4 h-4 absolute right-4 top-4 text-slate-700" />
                  </div>
                </div>
                <div>
                  <label className="text-[10px] font-black uppercase text-slate-500 mb-2 block tracking-[0.2em]">Protocol (v2)</label>
                  <select className="w-full px-5 py-4 bg-slate-950 border border-slate-800 rounded-2xl text-white outline-none focus:border-indigo-500 text-sm font-bold appearance-none">
                    <option>WordPress REST</option>
                    <option>Custom API (Webhook)</option>
                  </select>
                </div>
              </div>
              
              <div>
                <label className="text-[10px] font-black uppercase text-slate-500 mb-2 block tracking-[0.2em]">Endpoint URL</label>
                <div className="relative">
                  <input 
                    type="url" 
                    placeholder="https://mysite.com"
                    required
                    value={newSite.url}
                    onChange={(e) => setNewSite({...newSite, url: e.target.value})}
                    className="w-full px-5 py-4 bg-slate-950 border border-slate-800 rounded-2xl text-white outline-none focus:ring-4 focus:ring-indigo-500/20 focus:border-indigo-500 text-sm font-bold transition-all"
                  />
                  <Globe className="w-4 h-4 absolute right-4 top-4 text-slate-700" />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-6">
                <div>
                  <label className="text-[10px] font-black uppercase text-slate-500 mb-2 block tracking-[0.2em]">Admin ID</label>
                  <div className="relative">
                    <input 
                      type="text" 
                      placeholder="admin"
                      required
                      value={newSite.username}
                      onChange={(e) => setNewSite({...newSite, username: e.target.value})}
                      className="w-full px-5 py-4 bg-slate-950 border border-slate-800 rounded-2xl text-white outline-none focus:border-indigo-500 text-sm font-bold"
                    />
                    <User className="w-4 h-4 absolute right-4 top-4 text-slate-700" />
                  </div>
                </div>
                <div>
                  <label className="text-[10px] font-black uppercase text-slate-500 mb-2 block tracking-[0.2em]">Access Key</label>
                  <div className="relative">
                    <input 
                      type="password" 
                      placeholder="•••• •••• ••••"
                      required
                      value={newSite.password}
                      onChange={(e) => setNewSite({...newSite, password: e.target.value})}
                      className="w-full px-5 py-4 bg-slate-950 border border-slate-800 rounded-2xl text-white outline-none focus:border-indigo-500 text-sm font-bold"
                    />
                    <Lock className="w-4 h-4 absolute right-4 top-4 text-slate-700" />
                  </div>
                </div>
              </div>

              {/* Status Feedback */}
              {testStatus !== 'idle' && (
                <div className={clsx(
                  "p-4 rounded-2xl border flex items-center animate-in fade-in slide-in-from-top-2",
                  testStatus === 'testing' ? "bg-indigo-500/10 border-indigo-500/20 text-indigo-400" :
                  testStatus === 'success' ? "bg-emerald-500/10 border-emerald-500/20 text-emerald-400" :
                  "bg-rose-500/10 border-rose-500/20 text-rose-400"
                )}>
                  <Activity className={clsx("w-4 h-4 mr-3", testStatus === 'testing' && "animate-spin")} />
                  <span className="text-[10px] font-black uppercase tracking-widest">
                    {testStatus === 'testing' ? "Verifying Authorization..." : 
                     testStatus === 'success' ? "Connection established successfully" : 
                     "Invalid endpoint or access key"}
                  </span>
                </div>
              )}

              <div className="flex space-x-4 pt-4">
                <button 
                  type="button" 
                  onClick={() => setShowAddModal(false)}
                  className="flex-1 px-6 py-4 bg-slate-800 text-slate-400 rounded-2xl font-black text-xs uppercase tracking-widest hover:bg-slate-700 transition-all"
                >
                  Abort
                </button>
                <button 
                  type="button"
                  onClick={handleTestConnection}
                  disabled={testStatus === 'testing'}
                  className="flex-1 px-6 py-4 bg-slate-950 border border-slate-800 text-white rounded-2xl font-black text-xs uppercase tracking-widest hover:border-indigo-500 transition-all flex items-center justify-center disabled:opacity-50"
                >
                  Test Link
                </button>
                <button 
                  type="submit" 
                  disabled={testStatus !== 'success'}
                  className="flex-1 px-6 py-4 bg-indigo-600 text-white rounded-2xl font-black text-xs uppercase tracking-widest hover:bg-indigo-500 shadow-xl shadow-indigo-500/20 transition-all disabled:opacity-50"
                >
                  Save Node
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

function NetworkStat({ label, value, status }: any) {
  return (
    <div className="flex justify-between items-center">
      <span className="text-[10px] font-black uppercase text-slate-500 tracking-widest">{label}</span>
      <div className="flex items-center">
        <span className={clsx(
          "text-xs font-black tracking-tight mr-3",
          status === 'optimal' ? "text-emerald-400" : "text-indigo-400"
        )}>{value}</span>
        <div className={clsx(
          "w-1.5 h-1.5 rounded-full",
          status === 'optimal' ? "bg-emerald-500" : "bg-indigo-500"
        )} />
      </div>
    </div>
  );
}

function ShieldCheckIcon({ className }: { className: string }) {
  return (
    <div className={clsx("relative", className)}>
      <Shield className="w-full h-full" />
      <CheckCircle className="w-1/2 h-1/2 absolute top-1/4 left-1/4 text-current" />
    </div>
  );
}
