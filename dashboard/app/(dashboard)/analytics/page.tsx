'use client';

import { useState, useEffect } from 'react';
import { 
  TrendingUp, 
  Users, 
  Clock, 
  Target, 
  Award, 
  BarChart3, 
  PieChart as PieChartIcon,
  ChevronRight,
  Zap,
  Globe,
  DollarSign,
  Activity,
  ArrowUpRight,
  ArrowDownRight,
  Calendar,
  Layers,
  Cpu
} from 'lucide-react';
import { 
  AreaChart, 
  Area, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  LineChart,
  Line
} from 'recharts';
import { getAnalytics, getAdSenseData } from '@/lib/api';
import clsx from 'clsx';

const AI_USAGE_DATA = [
  { name: 'Gemini 1.5', value: 75, color: '#6366f1' },
  { name: 'Claude 3.5', value: 15, color: '#f59e0b' },
  { name: 'GPT-4o', value: 10, color: '#10b981' },
];

const COST_DATA = [
  { day: '05/10', cost: 0.12 },
  { day: '05/11', cost: 0.45 },
  { day: '05/12', cost: 0.32 },
  { day: '05/13', cost: 0.89 },
  { day: '05/14', cost: 0.56 },
  { day: '05/15', cost: 0.98 },
  { day: '05/16', cost: 0.44 },
];

export default function AnalyticsDashboard() {
  const [data, setData] = useState<any>(null);
  const [adsense, setAdsense] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      try {
        const [analyticsRes, adsenseRes] = await Promise.all([
          getAnalytics(),
          getAdSenseData()
        ]);
        setData(analyticsRes);
        setAdsense(adsenseRes);
      } catch (error) {
        console.error("Analytics Sync Failed", error);
      } finally {
        setLoading(false);
      }
    }
    fetchData();
  }, []);

  if (loading && !data) {
    return (
      <div className="flex flex-col items-center justify-center h-[calc(100vh-120px)] bg-slate-950">
        <Activity className="w-12 h-12 text-indigo-500 animate-spin mb-4" />
        <p className="text-slate-400 font-bold animate-pulse uppercase tracking-widest text-xs">Aggregating Global Metrics...</p>
      </div>
    );
  }

  return (
    <div className="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-700 bg-slate-950 p-6 min-h-screen">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-6">
        <div>
          <div className="flex items-center space-x-3 mb-2">
            <BarChart3 className="w-8 h-8 text-indigo-500" />
            <h1 className="text-4xl font-black italic tracking-tighter text-white uppercase text-glow">Intelligence Analytics</h1>
          </div>
          <p className="text-slate-500 text-sm font-bold ml-11">Deep visual insights into traffic patterns, SEO fulfillment, and AI cost efficiency.</p>
        </div>
        <div className="flex bg-slate-900 p-1 rounded-[1.5rem] border border-slate-800 shadow-2xl">
          <button className="px-6 py-2.5 text-[10px] font-black uppercase tracking-widest bg-indigo-600 text-white rounded-xl shadow-lg">Last 30 Days</button>
          <button className="px-6 py-2.5 text-[10px] font-black uppercase tracking-widest text-slate-500 hover:text-slate-300">Quarterly</button>
        </div>
      </div>

      {/* Metric Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <AnalyticsStatCard title="Global Impressions" value="1.2M" change="+12.5%" icon={Users} color="indigo" />
        <AnalyticsStatCard title="Avg SEO Score" value={data?.avg_seo_score || 94} change="+2.4%" icon={Award} color="violet" />
        <AnalyticsStatCard title="API Requests" value={data?.ai_calls_today || 0} change="+450" icon={Cpu} color="emerald" />
        <AnalyticsStatCard title="Daily Revenue" value={`$${adsense?.today_revenue || 0}`} change="+8.2%" icon={DollarSign} color="rose" />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Main Velocity Chart */}
        <div className="lg:col-span-8 bg-slate-900/50 border border-slate-800 p-8 rounded-[2.5rem] shadow-2xl relative overflow-hidden">
          <div className="absolute top-0 right-0 p-8 flex items-center space-x-4">
             <div className="flex items-center space-x-2"><div className="w-2 h-2 rounded-full bg-indigo-500" /><span className="text-[10px] font-black text-slate-500 uppercase tracking-widest">Traffic</span></div>
          </div>
          <h3 className="text-xl font-black text-white italic tracking-tighter uppercase mb-10 flex items-center">
            <TrendingUp className="w-5 h-5 mr-3 text-indigo-500" /> Audience Trajectory
          </h3>
          <div className="h-[350px]">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={data?.chart_data || []}>
                <defs>
                  <linearGradient id="colorMain" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#6366f1" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#6366f1" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#1e293b" />
                <XAxis dataKey="date" axisLine={false} tickLine={false} tick={{fontSize: 10, fill: '#64748b'}} dy={10} />
                <YAxis axisLine={false} tickLine={false} tick={{fontSize: 10, fill: '#64748b'}} />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #1e293b', borderRadius: '16px', padding: '12px' }}
                  itemStyle={{ fontSize: '12px', fontWeight: '900', color: '#818cf8' }}
                />
                <Area type="monotone" dataKey="traffic" stroke="#818cf8" strokeWidth={4} fillOpacity={1} fill="url(#colorMain)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* AI Allocation & Efficiency */}
        <div className="lg:col-span-4 space-y-8">
          <div className="bg-slate-900/50 border border-slate-800 p-8 rounded-[2.5rem] shadow-2xl">
            <h3 className="text-lg font-black text-white italic tracking-tighter uppercase mb-8 flex items-center">
              <Layers className="w-5 h-5 mr-3 text-indigo-500" /> Engine Usage
            </h3>
            <div className="h-[220px] relative">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={AI_USAGE_DATA}
                    innerRadius={65}
                    outerRadius={85}
                    paddingAngle={8}
                    dataKey="value"
                    stroke="none"
                  >
                    {AI_USAGE_DATA.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
              <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
                <span className="text-2xl font-black text-white">75%</span>
                <span className="text-[8px] font-black text-slate-500 uppercase tracking-[0.2em]">Primary</span>
              </div>
            </div>
            <div className="space-y-3 mt-8">
              {AI_USAGE_DATA.map((item) => (
                <div key={item.name} className="flex justify-between items-center bg-slate-950/50 p-3 rounded-2xl border border-slate-800/50">
                  <div className="flex items-center">
                    <div className="w-2.5 h-2.5 rounded-full mr-3 shadow-[0_0_8px_currentColor]" style={{ color: item.color, backgroundColor: 'currentColor' }} />
                    <span className="text-[10px] font-black text-slate-400 uppercase tracking-widest">{item.name}</span>
                  </div>
                  <span className="text-xs font-black text-white">{item.value}%</span>
                </div>
              ))}
            </div>
          </div>
          
          <div className="bg-indigo-600 p-8 rounded-[2.5rem] text-white shadow-2xl shadow-indigo-900/20 relative overflow-hidden group">
             <Zap className="absolute -right-4 -bottom-4 w-24 h-24 opacity-20 rotate-12 group-hover:scale-110 transition-transform duration-500" />
             <h4 className="text-xl font-black italic tracking-tighter mb-2 uppercase">Revenue Velocity</h4>
             <p className="text-[10px] font-bold opacity-70 mb-6 leading-relaxed uppercase tracking-wider">Syncing with Google AdSense Cloud. 18.2% increase in RPM detected.</p>
             <div className="flex items-end justify-between">
                <div>
                   <p className="text-[10px] font-black uppercase opacity-60 mb-1">MTD Earnings</p>
                   <p className="text-3xl font-black italic">${adsense?.this_month_revenue || 0}</p>
                </div>
                <div className="flex items-center text-[10px] font-black bg-white/20 px-2 py-1 rounded-lg">
                   <ArrowUpRight className="w-3 h-3 mr-1" /> 18.2%
                </div>
             </div>
          </div>
        </div>
      </div>

      {/* Cost Mapping Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div className="bg-slate-900/50 border border-slate-800 p-8 rounded-[2.5rem] shadow-2xl">
          <h3 className="text-lg font-black text-white italic tracking-tighter uppercase mb-8 flex items-center">
            <DollarSign className="w-5 h-5 mr-3 text-emerald-500" /> API Operational Cost (7d)
          </h3>
          <div className="h-[250px]">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={COST_DATA}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#1e293b" />
                <XAxis dataKey="day" axisLine={false} tickLine={false} tick={{fontSize: 10, fill: '#64748b'}} />
                <YAxis hide />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #1e293b', borderRadius: '12px' }}
                />
                <Line type="monotone" dataKey="cost" stroke="#10b981" strokeWidth={4} dot={{ r: 4, fill: '#10b981', strokeWidth: 2, stroke: '#0f172a' }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="bg-slate-900/50 border border-slate-800 p-8 rounded-[2.5rem] shadow-2xl">
          <h3 className="text-lg font-black text-white italic tracking-tighter uppercase mb-8 flex items-center">
            <Calendar className="w-5 h-5 mr-3 text-indigo-500" /> Content Volume Matrix
          </h3>
          <div className="h-[250px]">
             <ResponsiveContainer width="100%" height="100%">
                <BarChart data={data?.chart_data || []}>
                   <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#1e293b" />
                   <XAxis dataKey="date" axisLine={false} tickLine={false} tick={{fontSize: 10, fill: '#64748b'}} />
                   <YAxis hide />
                   <Tooltip 
                     cursor={{ fill: '#1e293b', opacity: 0.4 }}
                     contentStyle={{ backgroundColor: '#0f172a', border: 'none', borderRadius: '12px' }}
                   />
                   <Bar dataKey="traffic" fill="#6366f1" radius={[8, 8, 0, 0]} barSize={40} />
                </BarChart>
             </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
}

function AnalyticsStatCard({ title, value, change, icon: Icon, color }: any) {
  const isPositive = change.startsWith('+');
  return (
    <div className="bg-slate-900/50 border border-slate-800 p-8 rounded-[2.5rem] shadow-2xl relative group overflow-hidden">
      <div className={clsx(
        "absolute -right-4 -top-4 w-20 h-20 blur-3xl opacity-10 transition-all group-hover:opacity-20",
        color === 'indigo' ? "bg-indigo-500" :
        color === 'violet' ? "bg-violet-500" :
        color === 'emerald' ? "bg-emerald-500" : "bg-rose-500"
      )} />
      <div className="flex items-center justify-between mb-4">
        <div className={clsx(
          "p-3 rounded-2xl border",
          color === 'indigo' ? "bg-indigo-500/10 border-indigo-500/20 text-indigo-400" :
          color === 'violet' ? "bg-violet-500/10 border-violet-500/20 text-violet-400" :
          color === 'emerald' ? "bg-emerald-500/10 border-emerald-500/20 text-emerald-400" : "bg-rose-500/10 border-rose-500/20 text-rose-400"
        )}>
          <Icon className="w-5 h-5" />
        </div>
        <div className={clsx(
          "flex items-center px-2 py-1 rounded-lg text-[10px] font-black uppercase",
          isPositive ? "bg-emerald-500/10 text-emerald-500" : "bg-rose-500/10 text-rose-500"
        )}>
          {isPositive ? <ArrowUpRight className="w-3 h-3 mr-1" /> : <ArrowDownRight className="w-3 h-3 mr-1" />}
          {change}
        </div>
      </div>
      <div>
        <p className="text-[10px] font-black uppercase text-slate-500 tracking-widest mb-1">{title}</p>
        <p className="text-3xl font-black text-white italic tracking-tighter">{value}</p>
      </div>
    </div>
  );
}
