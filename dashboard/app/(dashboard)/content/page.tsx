'use client';

import { useState, useEffect } from 'react';
import { 
  Plus, 
  Search, 
  Filter, 
  ExternalLink, 
  CheckCircle, 
  XCircle, 
  Clock, 
  MoreVertical,
  Eye,
  Trash2,
  RefreshCw,
  Edit,
  ArrowUp,
  Layout,
  Layers,
  Sparkles,
  BarChart3,
  ShieldCheck,
  ChevronDown,
  Globe
} from 'lucide-react';
import { getRecentPosts, triggerPost } from '@/lib/api';
import clsx from 'clsx';

const MOCK_QUEUE = [
  { id: 'q1', topic: 'Neuralink Surface-to-Brain Interface 2026', priority: 'High', site: 'TechPulse', time: '14:30', status: 'In Analysis' },
  { id: 'q2', topic: 'Cybersecurity Framework for Quantum AI', priority: 'Medium', site: 'SecurityBD', time: '16:00', status: 'Pending' },
  { id: 'q3', topic: 'Global Warming Effects on Asian Agriculture', priority: 'Low', site: 'GlobalEco', time: '18:15', status: 'Pending' },
];

export default function ContentManager() {
  const [posts, setPosts] = useState<any[]>([]);
  const [queue, setQueue] = useState(MOCK_QUEUE);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState<'published' | 'queue'>('published');
  const [newTopic, setNewTopic] = useState('');

  useEffect(() => {
    async function fetchPosts() {
      try {
        const data = await getRecentPosts();
        setPosts(data);
      } catch (error) {
        console.error("Content Sync Failed", error);
      } finally {
        setLoading(false);
      }
    }
    fetchPosts();
  }, []);

  const handleManualTrigger = async () => {
    if (!newTopic) return;
    try {
      await triggerPost(newTopic);
      setNewTopic('');
      alert("Autonomous Pipeline Initialized for: " + newTopic);
    } catch (error) {
      alert("Trigger Aborted");
    }
  };

  return (
    <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-700 bg-slate-950 p-6 min-h-screen">
      {/* Header & Controls */}
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-6">
        <div>
          <div className="flex items-center space-x-3 mb-2">
            <Layers className="w-8 h-8 text-indigo-500" />
            <h1 className="text-4xl font-black italic tracking-tighter text-white uppercase">Content Nucleus</h1>
          </div>
          <p className="text-slate-500 text-sm font-bold ml-11">Command center for automated content lifecycle and queue prioritization.</p>
        </div>
        
        <div className="flex items-center space-x-3">
          <div className="relative group">
            <input 
              type="text" 
              placeholder="Inject new topic..."
              value={newTopic}
              onChange={(e) => setNewTopic(e.target.value)}
              className="pl-5 pr-12 py-4 bg-slate-900 border border-slate-800 rounded-3xl text-sm font-bold text-white focus:ring-4 focus:ring-indigo-500/20 focus:border-indigo-500 outline-none w-80 shadow-2xl transition-all"
            />
            <button 
              onClick={handleManualTrigger}
              className="absolute right-2 top-2 p-2 bg-indigo-600 text-white rounded-2xl hover:bg-indigo-500 transition-all hover:scale-105 active:scale-95 shadow-lg"
            >
              <Sparkles className="w-5 h-5" />
            </button>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Left Column: Queue & Stats */}
        <div className="lg:col-span-4 space-y-6">
          {/* Queue Panel */}
          <div className="bg-slate-900/50 border border-slate-800 rounded-[2.5rem] shadow-2xl overflow-hidden flex flex-col h-full">
            <div className="p-6 border-b border-slate-800 bg-slate-900/80 flex justify-between items-center">
              <h3 className="text-lg font-black text-white italic tracking-tighter uppercase flex items-center">
                <Clock className="w-5 h-5 mr-3 text-indigo-500" /> Neural Queue
              </h3>
              <span className="bg-indigo-600 text-white text-[10px] font-black px-2.5 py-1 rounded-full shadow-[0_0_10px_rgba(79,70,229,0.4)]">{queue.length}</span>
            </div>
            <div className="divide-y divide-slate-800 flex-grow overflow-y-auto max-h-[600px] scrollbar-hide">
              {queue.map((item) => (
                <div key={item.id} className="p-6 hover:bg-slate-800/40 transition-all group relative">
                  <div className="flex justify-between items-start mb-3">
                    <span className={clsx(
                      "text-[9px] font-black uppercase px-2 py-1 rounded-lg border",
                      item.priority === 'High' ? "bg-rose-500/10 text-rose-400 border-rose-500/20" : "bg-blue-500/10 text-blue-400 border-blue-500/20"
                    )}>
                      {item.priority}
                    </span>
                    <span className="text-[10px] font-bold text-slate-500">{item.time}</span>
                  </div>
                  <h4 className="font-bold text-slate-200 mb-2 group-hover:text-indigo-400 transition-colors leading-tight">{item.topic}</h4>
                  <div className="flex items-center text-[10px] text-slate-500 font-bold mb-4">
                    <Globe className="w-3 h-3 mr-1.5 text-indigo-500/50" />
                    <span>Target: <span className="text-slate-300">{item.site}</span></span>
                  </div>
                  <div className="flex space-x-2">
                    <button className="flex-1 bg-white text-slate-950 text-[10px] font-black uppercase py-2.5 rounded-xl hover:bg-indigo-400 transition-all">Prioritize</button>
                    <button className="p-2.5 bg-slate-800 text-slate-400 hover:text-rose-500 hover:bg-rose-500/10 rounded-xl transition-all border border-slate-700/50"><Trash2 className="w-4 h-4" /></button>
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="bg-gradient-to-br from-indigo-900 to-indigo-950 border border-indigo-500/20 rounded-[2.5rem] p-8 text-white relative overflow-hidden">
            <RefreshCw className="absolute -right-6 -bottom-6 w-32 h-32 opacity-5 rotate-12" />
            <h3 className="text-xl font-black italic tracking-tighter mb-2 uppercase">Core Engine</h3>
            <p className="text-xs font-bold opacity-60 mb-6 leading-relaxed">Agent coordination is currently optimized for AdSense Revenue maximization.</p>
            <div className="space-y-4">
              <ProgressItem label="Topic Accuracy" val={99.2} />
              <ProgressItem label="SEO Fulfillment" val={94.5} />
            </div>
          </div>
        </div>

        {/* Right Column: Published Viewport */}
        <div className="lg:col-span-8 space-y-6">
          <div className="bg-slate-900/50 border border-slate-800 rounded-[2.5rem] shadow-2xl overflow-hidden flex flex-col min-h-[700px]">
            <div className="p-8 border-b border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
              <div className="flex items-center space-x-6">
                <h3 className="text-xl font-black text-white italic tracking-tighter uppercase">Article Repository</h3>
                <div className="flex bg-slate-950 p-1 rounded-2xl border border-slate-800">
                  <button className="px-5 py-2 text-[10px] font-black uppercase tracking-widest bg-indigo-600 text-white rounded-xl shadow-lg">Live</button>
                  <button className="px-5 py-2 text-[10px] font-black uppercase tracking-widest text-slate-500 hover:text-slate-300">Drafts</button>
                </div>
              </div>
              <div className="flex items-center space-x-2">
                <div className="relative">
                  <input type="text" placeholder="Search index..." className="bg-slate-950 border border-slate-800 rounded-xl pl-8 pr-4 py-2 text-xs font-bold text-white outline-none focus:border-indigo-500" />
                  <Search className="w-3.5 h-3.5 absolute left-2.5 top-2.5 text-slate-500" />
                </div>
                <button className="p-2.5 bg-slate-950 border border-slate-800 text-slate-500 hover:text-white rounded-xl transition-all"><Filter className="w-4 h-4" /></button>
              </div>
            </div>
            
            <div className="overflow-x-auto">
              <table className="w-full text-left">
                <thead className="bg-slate-900/80 text-slate-500 text-[10px] font-black uppercase tracking-[0.2em] border-b border-slate-800">
                  <tr>
                    <th className="px-8 py-5">Article & Intel</th>
                    <th className="px-6 py-5">SEO Status</th>
                    <th className="px-6 py-5">Policy</th>
                    <th className="px-6 py-5 text-right">Traffic</th>
                    <th className="px-8 py-5 text-right">Actions</th>
                  </tr>
                </thead>
                <tbody className="text-sm divide-y divide-slate-800">
                  {posts.map((post) => (
                    <tr key={post.id} className="hover:bg-slate-800/30 transition-all group">
                      <td className="px-8 py-6">
                        <div className="max-w-xs">
                          <p className="font-bold text-slate-200 mb-1 leading-tight group-hover:text-indigo-300 transition-colors">{post.title}</p>
                          <div className="flex items-center space-x-2">
                            <span className="text-[9px] font-black text-indigo-400 uppercase tracking-tighter bg-indigo-500/10 px-1.5 py-0.5 rounded border border-indigo-500/20">{post.site}</span>
                            <a href={post.url} target="_blank" className="text-[10px] text-slate-500 hover:text-indigo-400 transition-colors flex items-center">
                              {post.url?.substring(0, 20)}... <ExternalLink className="w-2.5 h-2.5 ml-1" />
                            </a>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-6">
                        <div className="flex items-center">
                          <div className={clsx(
                            "w-10 h-10 rounded-2xl flex items-center justify-center text-xs font-black mr-3 shadow-lg",
                            post.seo_score > 90 ? "bg-emerald-500/10 text-emerald-400 border border-emerald-500/20" : "bg-amber-500/10 text-amber-400 border border-amber-500/20"
                          )}>
                            {post.seo_score}
                          </div>
                          <div>
                            <p className="text-[10px] font-black text-white uppercase tracking-tighter">Optimized</p>
                            <p className="text-[9px] font-bold text-slate-500">{post.adsense_score}% ADS</p>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-6">
                        <div className="flex items-center space-x-2 bg-emerald-500/10 px-3 py-1.5 rounded-xl border border-emerald-500/20 w-fit">
                          <ShieldCheck className="w-3.5 h-3.5 text-emerald-500" />
                          <span className="text-[10px] font-black text-emerald-500 uppercase tracking-widest">Safe</span>
                        </div>
                      </td>
                      <td className="px-6 py-6 text-right">
                        <p className="font-black text-white text-base tracking-tighter">1.4k</p>
                        <p className="text-[10px] text-emerald-500 flex items-center justify-end font-bold uppercase">
                          <ArrowUp className="w-3 h-3 mr-0.5" /> 18%
                        </p>
                      </td>
                      <td className="px-8 py-6 text-right">
                        <div className="flex items-center justify-end space-x-1 opacity-0 group-hover:opacity-100 transition-all translate-x-4 group-hover:translate-x-0">
                          <button className="p-2.5 text-slate-400 hover:text-indigo-400 hover:bg-indigo-500/10 rounded-xl transition-all border border-transparent hover:border-indigo-500/20"><Edit className="w-4 h-4" /></button>
                          <button className="p-2.5 text-slate-400 hover:text-rose-500 hover:bg-rose-500/10 rounded-xl transition-all border border-transparent hover:border-rose-500/20"><Trash2 className="w-4 h-4" /></button>
                          <button className="p-2.5 text-slate-400 hover:bg-slate-800 rounded-xl transition-all"><MoreVertical className="w-4 h-4" /></button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="mt-auto p-8 bg-slate-900/80 border-t border-slate-800 flex flex-col sm:flex-row justify-between items-center gap-4">
              <p className="text-[10px] font-bold text-slate-500 uppercase tracking-widest">Indexing <span className="text-white">{posts.length}</span> autonomous payloads from global sources</p>
              <div className="flex space-x-2">
                <button className="px-5 py-2.5 text-[10px] font-black uppercase tracking-widest bg-slate-950 border border-slate-800 rounded-xl text-slate-400 hover:text-white transition-all">Previous</button>
                <button className="px-5 py-2.5 text-[10px] font-black uppercase tracking-widest bg-indigo-600 text-white rounded-xl shadow-lg shadow-indigo-500/20 hover:bg-indigo-500 transition-all">Next Cluster</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function ProgressItem({ label, val }: { label: string, val: number }) {
  return (
    <div>
      <div className="flex justify-between text-[10px] font-black uppercase tracking-[0.2em] mb-2">
        <span className="text-slate-400">{label}</span>
        <span className="text-white">{val}%</span>
      </div>
      <div className="h-1 bg-white/5 rounded-full overflow-hidden">
        <div className="h-full bg-indigo-500 rounded-full shadow-[0_0_8px_rgba(99,102,241,0.6)]" style={{ width: `${val}%` }} />
      </div>
    </div>
  );
}
