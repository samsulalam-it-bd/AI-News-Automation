'use client';

import { useState, useEffect } from 'react';
import { 
  Activity, 
  Globe, 
  FileText, 
  Zap, 
  TrendingUp, 
  CheckCircle, 
  AlertCircle, 
  Clock, 
  Play, 
  Pause,
  Server,
  DollarSign,
  Cpu
} from 'lucide-react';
import { 
  AreaChart, 
  Area, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer 
} from 'recharts';
import { getSystemStatus, getRecentPosts, pauseSystem, resumeSystem, triggerPost } from '@/lib/api';
import clsx from 'clsx';

const MOCK_TRAFFIC_DATA = [
  { name: '00:00', traffic: 400 },
  { name: '04:00', traffic: 300 },
  { name: '08:00', traffic: 900 },
  { name: '12:00', traffic: 1500 },
  { name: '16:00', traffic: 1200 },
  { name: '20:00', traffic: 1800 },
  { name: '23:59', traffic: 1600 },
];

const AGENT_LIST = [
  { id: 'crawler', name: 'Crawler Agent', desc: 'RSS & NewsAPI Scraper' },
  { id: 'trend', name: 'Trend Agent', desc: 'Predictive Analysis' },
  { id: 'content', name: 'Content Agent', desc: 'AI Writer (Gemini/Claude)' },
  { id: 'seo', name: 'SEO Agent', desc: 'LSI & Metadata Optimizer' },
  { id: 'image', name: 'Image Agent', desc: 'Unsplash & WebP Engine' },
  { id: 'qa', name: 'QA Agent', desc: 'Quality & AdSense Guard' },
  { id: 'publisher', name: 'Publisher Agent', desc: 'WordPress Connector' },
  { id: 'indexer', name: 'Indexer Agent', desc: 'IndexNow / Google Console' },
  { id: 'social', name: 'Social Agent', desc: 'FB/X/LinkedIn Poster' },
  { id: 'telegram', name: 'Telegram Agent', desc: 'System Notifications' },
  { id: 'autopilot', name: 'Autopilot Mode', desc: '24h Scheduler' },
  { id: 'learning', name: 'Learning Agent', desc: 'Performance Pattern Optimizer' },
];

export default function OverviewPage() {
  const [status, setStatus] = useState<any>(null);
  const [posts, setPosts] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      try {
        const [statusData, postsData] = await Promise.all([
          getSystemStatus(),
          getRecentPosts()
        ]);
        setStatus(statusData);
        setPosts(postsData);
      } catch (error) {
        console.error("Dashboard Sync Failed", error);
      } finally {
        setLoading(false);
      }
    }
    fetchData();
    const interval = setInterval(fetchData, 10000);
    return () => clearInterval(interval);
  }, []);

  const handleToggleSystem = async () => {
    if (!status) return;
    try {
      if (status.paused) await resumeSystem();
      else await pauseSystem();
      const updatedStatus = await getSystemStatus();
      setStatus(updatedStatus);
    } catch (error) {
      console.error("Action failed", error);
    }
  };

  const handleQuickPost = async () => {
    const topic = prompt("Enter topic for instant automation:");
    if (topic) {
      try {
        await triggerPost(topic);
        alert("Pipeline Triggered!");
      } catch (error) {
        alert("Trigger Failed");
      }
    }
  };

  if (loading && !status) {
    return (
      <div className="flex flex-col items-center justify-center h-[calc(100vh-120px)] bg-slate-950">
        <Activity className="w-12 h-12 text-indigo-500 animate-spin mb-4" />
        <p className="text-slate-400 font-bold animate-pulse">Syncing with Autonomous Engine...</p>
      </div>
    );
  }

  return (
    <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-700 bg-slate-950 p-6 min-h-screen">
      {/* Top Status Bar */}
      <div className={clsx(
        "p-5 rounded-3xl flex items-center justify-between border transition-all shadow-2xl backdrop-blur-md",
        status?.paused 
          ? "bg-amber-950/20 border-amber-900/50 text-amber-200" 
          : "bg-indigo-950/20 border-indigo-900/50 text-indigo-100"
      )}>
        <div className="flex items-center space-x-4">
          <div className={clsx(
            "p-3 rounded-2xl shadow-inner",
            status?.paused ? "bg-amber-900/40" : "bg-indigo-900/40"
          )}>
            <Cpu className={clsx("w-6 h-6", status?.paused ? "text-amber-400" : "text-indigo-400")} />
          </div>
          <div>
            <div className="flex items-center space-x-2">
              <h3 className="text-lg font-black tracking-tight uppercase italic">Engine {status?.paused ? 'Hibernating' : 'Operational'}</h3>
              <div className={clsx("w-2 h-2 rounded-full", status?.paused ? "bg-amber-500" : "bg-emerald-500 animate-pulse")} />
            </div>
            <p className="text-[10px] font-bold opacity-60 uppercase tracking-widest mt-1">
              Active Model: <span className="text-white">Gemini 1.5 Flash</span> | Uptime: {status?.uptime || '48h 12m'}
            </p>
          </div>
        </div>
        <div className="flex space-x-3">
          <button 
            onClick={handleQuickPost}
            className="px-6 py-3 bg-white text-slate-950 rounded-2xl text-xs font-black uppercase tracking-tighter hover:scale-105 transition-all active:scale-95 shadow-lg"
          >
            Instant Trigger
          </button>
          <button 
            onClick={handleToggleSystem}
            className={clsx(
              "px-6 py-3 rounded-2xl text-xs font-black uppercase tracking-tighter flex items-center transition-all shadow-lg",
              status?.paused 
                ? "bg-amber-600 text-white hover:bg-amber-500" 
                : "bg-indigo-600 text-white hover:bg-indigo-500"
            )}
          >
            {status?.paused ? <Play className="w-4 h-4 mr-2 fill-current" /> : <Pause className="w-4 h-4 mr-2 fill-current" />}
            {status?.paused ? 'Resume' : 'Pause'}
          </button>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard title="Posts Today" value={status?.today_posts || 0} icon={FileText} color="indigo" />
        <StatCard title="Queue Size" value={status?.queue_size || 0} icon={Zap} color="violet" />
        <StatCard title="Daily Cost" value={`$${(status?.today_posts * 0.005).toFixed(3)}`} icon={DollarSign} color="emerald" />
        <StatCard title="Avg SEO Score" value="94.8" icon={TrendingUp} color="rose" />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Agent Status Grid */}
        <div className="lg:col-span-8 space-y-6">
          <div className="bg-slate-900/50 border border-slate-800 p-6 rounded-[2.5rem] shadow-2xl">
            <div className="flex items-center justify-between mb-8">
              <h3 className="text-xl font-black text-white italic tracking-tighter uppercase">Agent Neural Network</h3>
              <span className="text-[10px] font-bold text-slate-500 uppercase tracking-widest">Live Updates: Every 10s</span>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4">
              {AGENT_LIST.map((agent) => (
                <AgentCard 
                  key={agent.id} 
                  name={agent.name} 
                  desc={agent.desc} 
                  status={status?.paused ? 'idle' : 'active'} 
                />
              ))}
            </div>
          </div>
          
          {/* Traffic Graph */}
          <div className="bg-slate-900/50 border border-slate-800 p-6 rounded-[2.5rem] shadow-2xl">
            <h3 className="text-xl font-black text-white italic tracking-tighter uppercase mb-8">Data Flow Velocity</h3>
            <div className="h-[250px]">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={MOCK_TRAFFIC_DATA}>
                  <defs>
                    <linearGradient id="colorTraffic" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#6366f1" stopOpacity={0.3}/>
                      <stop offset="95%" stopColor="#6366f1" stopOpacity={0}/>
                    </linearGradient>
                  </defs>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#1e293b" />
                  <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{fontSize: 10, fill: '#64748b'}} />
                  <YAxis hide />
                  <Tooltip 
                    contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #1e293b', borderRadius: '12px', fontSize: '10px' }}
                    itemStyle={{ color: '#818cf8', fontWeight: 'bold' }}
                  />
                  <Area type="monotone" dataKey="traffic" stroke="#818cf8" strokeWidth={3} fillOpacity={1} fill="url(#colorTraffic)" />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>

        {/* Recent Feed Sidebar */}
        <div className="lg:col-span-4 space-y-6">
          <div className="bg-slate-900/50 border border-slate-800 rounded-[2.5rem] shadow-2xl overflow-hidden">
            <div className="p-6 border-b border-slate-800 flex items-center justify-between">
              <h3 className="text-lg font-black text-white italic tracking-tighter uppercase">Recent Pulse</h3>
              <div className="p-1.5 bg-slate-800 rounded-lg">
                <Clock className="w-4 h-4 text-indigo-400" />
              </div>
            </div>
            <div className="divide-y divide-slate-800">
              {posts.slice(0, 6).map((post) => (
                <div key={post.id} className="p-5 hover:bg-slate-800/40 transition-colors cursor-pointer group">
                  <div className="flex justify-between items-start mb-2">
                    <span className="text-[9px] font-black uppercase text-indigo-400 bg-indigo-500/10 px-2 py-0.5 rounded border border-indigo-500/20">{post.site}</span>
                    <span className="text-[10px] font-bold text-slate-500">{post.time}</span>
                  </div>
                  <h4 className="text-sm font-bold text-slate-200 line-clamp-1 group-hover:text-indigo-300 transition-colors">{post.title}</h4>
                  <div className="flex items-center mt-3 space-x-3">
                    <div className="flex items-center">
                      <div className="w-1.5 h-1.5 rounded-full bg-emerald-500 mr-1.5 shadow-[0_0_8px_rgba(16,185,129,0.5)]" />
                      <span className="text-[10px] font-bold text-emerald-500 uppercase">{post.status}</span>
                    </div>
                    <div className="flex items-center">
                      <TrendingUp className="w-3 h-3 text-indigo-400 mr-1" />
                      <span className="text-[10px] font-black text-indigo-300">{post.seo_score}% SEO</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="bg-gradient-to-br from-indigo-600 to-violet-700 p-8 rounded-[2.5rem] text-white shadow-2xl relative overflow-hidden group">
            <Zap className="absolute -right-6 -bottom-6 w-32 h-32 opacity-20 rotate-12 group-hover:scale-110 transition-transform duration-500" />
            <h4 className="text-2xl font-black italic tracking-tighter mb-2">Autopilot v2.5</h4>
            <p className="text-xs font-bold opacity-80 leading-relaxed mb-6">Autonomous systems are scanning 1,200+ news sources per minute. AdSense optimization is active.</p>
            <div className="bg-white/10 backdrop-blur-md p-4 rounded-2xl border border-white/10">
              <div className="flex justify-between text-[10px] font-black uppercase tracking-widest mb-2">
                <span>Efficiency</span>
                <span>98.2%</span>
              </div>
              <div className="h-1.5 bg-white/10 rounded-full overflow-hidden">
                <div className="h-full bg-white rounded-full w-[98.2%]" />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function StatCard({ title, value, icon: Icon, color }: any) {
  const colors: any = {
    indigo: 'from-indigo-600/20 to-indigo-900/20 border-indigo-800/50 text-indigo-400',
    violet: 'from-violet-600/20 to-violet-900/20 border-violet-800/50 text-violet-400',
    emerald: 'from-emerald-600/20 to-emerald-900/20 border-emerald-800/50 text-emerald-400',
    rose: 'from-rose-600/20 to-rose-900/20 border-rose-800/50 text-rose-400'
  };

  return (
    <div className={clsx("bg-gradient-to-br p-6 rounded-3xl border shadow-xl", colors[color])}>
      <div className="flex items-center justify-between mb-4">
        <div className="p-3 bg-white/5 rounded-2xl">
          <Icon className="w-6 h-6" />
        </div>
        <div className="text-right">
          <p className="text-[10px] font-black uppercase tracking-widest opacity-60 mb-1">{title}</p>
          <p className="text-3xl font-black text-white tracking-tighter">{value}</p>
        </div>
      </div>
    </div>
  );
}

function AgentCard({ name, desc, status }: any) {
  return (
    <div className="bg-slate-800/30 border border-slate-800/50 p-4 rounded-2xl hover:border-indigo-500/30 transition-all hover:bg-slate-800/50 group">
      <div className="flex items-center justify-between mb-3">
        <h4 className="text-xs font-black text-slate-200 uppercase tracking-tight">{name}</h4>
        <div className={clsx(
          "w-2 h-2 rounded-full shadow-[0_0_8px_currentColor]",
          status === 'active' ? "text-emerald-500 bg-current animate-pulse" : 
          status === 'idle' ? "text-amber-500 bg-current" : "text-rose-500 bg-current"
        )} />
      </div>
      <p className="text-[10px] font-bold text-slate-500 leading-tight">{desc}</p>
    </div>
  );
}
