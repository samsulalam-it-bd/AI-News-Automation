'use client';

import { useState } from 'react';
import { BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { DollarSign, CheckCircle2, AlertCircle, PlayCircle, TrendingUp, ChevronRight } from 'lucide-react';
import clsx from 'clsx';

const revenueData = [
  { name: 'Mon', revenue: 12.5 }, { name: 'Tue', revenue: 15.2 },
  { name: 'Wed', revenue: 18.0 }, { name: 'Thu', revenue: 14.8 },
  { name: 'Fri', revenue: 22.5 }, { name: 'Sat', revenue: 25.4 },
  { name: 'Sun', revenue: 30.1 }
];

const rpmData = [
  { name: 'Week 1', rpm: 4.2 }, { name: 'Week 2', rpm: 5.8 },
  { name: 'Week 3', rpm: 6.5 }, { name: 'Week 4', rpm: 8.2 }
];

export default function AdSensePage() {
  const [activeTab, setActiveTab] = useState('revenue');

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-slate-900">AdSense & Revenue</h1>
          <p className="text-slate-500 mt-1">Track earnings, monitor approval status, and project growth.</p>
        </div>
        <div className="flex bg-slate-200 p-1 rounded-lg">
          <button onClick={() => setActiveTab('revenue')} className={clsx("px-4 py-2 rounded-md font-medium text-sm transition-all", activeTab === 'revenue' ? "bg-white shadow text-blue-600" : "text-slate-600 hover:text-slate-900")}>Revenue Dashboard</button>
          <button onClick={() => setActiveTab('status')} className={clsx("px-4 py-2 rounded-md font-medium text-sm transition-all", activeTab === 'status' ? "bg-white shadow text-blue-600" : "text-slate-600 hover:text-slate-900")}>Approval Status</button>
          <button onClick={() => setActiveTab('projections')} className={clsx("px-4 py-2 rounded-md font-medium text-sm transition-all", activeTab === 'projections' ? "bg-white shadow text-blue-600" : "text-slate-600 hover:text-slate-900")}>Projections</button>
        </div>
      </div>

      {activeTab === 'revenue' && (
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
              <p className="text-sm font-medium text-slate-500 mb-1">Today's Earnings</p>
              <div className="flex items-end gap-2"><h3 className="text-4xl font-bold text-slate-900">$30.10</h3><span className="text-emerald-500 text-sm font-bold flex items-center mb-1"><TrendingUp className="w-3 h-3 mr-1"/>+12%</span></div>
            </div>
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
              <p className="text-sm font-medium text-slate-500 mb-1">This Week</p>
              <h3 className="text-4xl font-bold text-slate-900">$138.50</h3>
            </div>
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 border-l-4 border-l-blue-500">
              <p className="text-sm font-medium text-slate-500 mb-1">This Month</p>
              <h3 className="text-4xl font-bold text-blue-600">$542.80</h3>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
              <h3 className="font-bold text-slate-800 mb-6">Revenue by Day (Last 7 Days)</h3>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={revenueData} margin={{ top: 0, right: 0, left: -20, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
                    <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                    <YAxis axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                    <Tooltip cursor={{ fill: '#f1f5f9' }} contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }} />
                    <Bar dataKey="revenue" fill="#3b82f6" radius={[4, 4, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
              <h3 className="font-bold text-slate-800 mb-6">RPM Trend (Last 4 Weeks)</h3>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={rpmData} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
                    <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                    <YAxis axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                    <Tooltip contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }} />
                    <Line type="monotone" dataKey="rpm" stroke="#10b981" strokeWidth={3} dot={{ r: 4, fill: '#10b981' }} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        </div>
      )}

      {activeTab === 'status' && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <div className="flex justify-between items-center mb-6">
              <h3 className="font-bold text-slate-900 text-lg">Tech BD</h3>
              <span className="bg-emerald-100 text-emerald-700 px-3 py-1 rounded-full text-xs font-bold flex items-center"><CheckCircle2 className="w-3 h-3 mr-1"/> Approved</span>
            </div>
            <p className="text-sm text-slate-600 mb-6">This site is fully approved and currently serving ads. Compliance monitoring is active.</p>
            <div className="space-y-3 border-t border-slate-100 pt-4">
              <div className="flex justify-between text-sm">
                <span className="text-slate-500">Auto Ads</span>
                <span className="font-semibold text-emerald-600">Enabled</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-slate-500">Policy Violations</span>
                <span className="font-semibold text-slate-800">0</span>
              </div>
            </div>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 relative overflow-hidden">
            <div className="absolute top-0 left-0 w-full h-1 bg-amber-400"></div>
            <div className="flex justify-between items-center mb-6">
              <h3 className="font-bold text-slate-900 text-lg">Global Sports</h3>
              <span className="bg-amber-100 text-amber-700 px-3 py-1 rounded-full text-xs font-bold">Pending Review</span>
            </div>
            
            <div className="mb-6">
              <div className="flex justify-between text-sm mb-1">
                <span className="font-medium text-slate-700">Readiness Score</span>
                <span className="font-bold text-amber-600">80%</span>
              </div>
              <div className="w-full bg-slate-100 rounded-full h-2">
                <div className="bg-amber-400 h-2 rounded-full" style={{ width: '80%' }}></div>
              </div>
            </div>

            <div className="space-y-3">
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-500 shrink-0" />
                <span className="text-sm text-slate-700 line-through">Publish 20+ quality articles</span>
              </div>
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-500 shrink-0" />
                <span className="text-sm text-slate-700 line-through">Add Privacy Policy & About page</span>
              </div>
              <div className="flex items-start gap-3">
                <AlertCircle className="w-5 h-5 text-amber-500 shrink-0" />
                <span className="text-sm font-medium text-slate-900">Wait 14 days for site aging (Day 10/14)</span>
              </div>
            </div>
            
            <button className="w-full mt-6 py-2.5 bg-slate-900 text-white rounded-xl font-medium hover:bg-slate-800 transition-colors opacity-50 cursor-not-allowed">Apply for AdSense</button>
          </div>
        </div>
      )}

      {activeTab === 'projections' && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="bg-gradient-to-br from-blue-600 to-indigo-700 p-8 rounded-3xl shadow-lg text-white flex flex-col justify-center">
            <h3 className="text-blue-100 font-medium mb-2 uppercase tracking-wider text-sm">Goal: Reach $1,000 / Month</h3>
            <div className="text-5xl font-bold mb-6">65<span className="text-3xl text-blue-200 font-normal">%</span></div>
            <p className="text-blue-100 mb-8 leading-relaxed">Based on current trajectory (Avg RPM $8.20 and daily growth of 1.5%), you are on track to hit $1,000/month in approximately <strong>42 days</strong>.</p>
            <div className="bg-white/10 border border-white/20 p-4 rounded-xl flex items-center justify-between">
              <div>
                <p className="text-sm text-blue-200">Required Posts/Day</p>
                <p className="font-bold text-xl">15</p>
              </div>
              <ChevronRight className="w-6 h-6 text-blue-300" />
            </div>
          </div>
          
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <h3 className="font-bold text-slate-900 mb-6 flex items-center"><PlayCircle className="w-5 h-5 mr-2 text-blue-500"/> AI Growth Recommendations</h3>
            <div className="space-y-4">
              <div className="p-4 rounded-xl bg-blue-50 border border-blue-100 relative overflow-hidden group">
                <div className="absolute top-0 left-0 w-1 h-full bg-blue-500"></div>
                <h4 className="font-bold text-blue-900 mb-1">Target High-CPC Keywords</h4>
                <p className="text-sm text-blue-800">Shift 30% of content to "Finance Tech" category to increase average RPM from $8.20 to $12.00.</p>
              </div>
              <div className="p-4 rounded-xl bg-emerald-50 border border-emerald-100 relative overflow-hidden">
                <div className="absolute top-0 left-0 w-1 h-full bg-emerald-500"></div>
                <h4 className="font-bold text-emerald-900 mb-1">Increase Word Count</h4>
                <p className="text-sm text-emerald-800">Posts over 2000 words have 45% more ad impressions due to dwell time. Update template settings.</p>
              </div>
              <div className="p-4 rounded-xl bg-purple-50 border border-purple-100 relative overflow-hidden">
                <div className="absolute top-0 left-0 w-1 h-full bg-purple-500"></div>
                <h4 className="font-bold text-purple-900 mb-1">Add Sticky Sidebar Ads</h4>
                <p className="text-sm text-purple-800">Your desktop traffic is 40%. Enabling sticky sidebar ads can boost revenue by 15% immediately.</p>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
