'use client';

import { useState } from 'react';
import { Search, Plus, TrendingUp, AlertCircle, HeartPulse, Activity, Target } from 'lucide-react';
import clsx from 'clsx';

export default function SeoCenterPage() {
  const [activeTab, setActiveTab] = useState('tracker');

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-slate-900">SEO Center</h1>
          <p className="text-slate-500 mt-1">Track keywords, analyze competitors, and monitor site health.</p>
        </div>
        <div className="flex bg-slate-200 p-1 rounded-lg">
          <button onClick={() => setActiveTab('tracker')} className={clsx("px-4 py-2 rounded-md font-medium text-sm transition-all", activeTab === 'tracker' ? "bg-white shadow text-blue-600" : "text-slate-600 hover:text-slate-900")}>Keywords</button>
          <button onClick={() => setActiveTab('competitors')} className={clsx("px-4 py-2 rounded-md font-medium text-sm transition-all", activeTab === 'competitors' ? "bg-white shadow text-blue-600" : "text-slate-600 hover:text-slate-900")}>Competitors</button>
          <button onClick={() => setActiveTab('health')} className={clsx("px-4 py-2 rounded-md font-medium text-sm transition-all", activeTab === 'health' ? "bg-white shadow text-blue-600" : "text-slate-600 hover:text-slate-900")}>Site Health</button>
        </div>
      </div>

      {activeTab === 'tracker' && (
        <div className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden">
          <div className="px-6 py-4 border-b border-slate-100 flex justify-between items-center bg-slate-50">
            <h3 className="font-bold text-slate-900 flex items-center"><Target className="w-5 h-5 mr-2 text-blue-500"/> Tracked Keywords</h3>
            <button className="px-3 py-2 bg-blue-600 text-white rounded-lg text-sm flex items-center font-medium shadow-sm hover:bg-blue-700"><Plus className="w-4 h-4 mr-1" /> Add Keyword</button>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="bg-white text-slate-500 text-xs uppercase tracking-wider border-b border-slate-100">
                  <th className="px-6 py-4 font-semibold">Keyword</th>
                  <th className="px-6 py-4 font-semibold">Position</th>
                  <th className="px-6 py-4 font-semibold">Change</th>
                  <th className="px-6 py-4 font-semibold">Search Volume</th>
                  <th className="px-6 py-4 font-semibold">Linked Post</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 text-sm">
                {[
                  { kw: 'AI startup ideas 2026', pos: 3, diff: '+2', vol: '12K', post: 'Top AI Ideas' },
                  { kw: 'Quantum computing news', pos: 12, diff: '-1', vol: '45K', post: 'Quantum Era' },
                  { kw: 'Best web3 games', pos: 8, diff: '+5', vol: '8K', post: 'Web3 Gaming 2026' }
                ].map((item, i) => (
                  <tr key={i} className="hover:bg-slate-50">
                    <td className="px-6 py-4 font-medium text-slate-900">{item.kw}</td>
                    <td className="px-6 py-4 font-bold text-slate-700">{item.pos}</td>
                    <td className="px-6 py-4">
                      <span className={clsx("flex items-center text-xs font-bold", item.diff.startsWith('+') ? "text-emerald-600" : "text-red-500")}>
                        {item.diff.startsWith('+') ? <TrendingUp className="w-3 h-3 mr-1" /> : <TrendingUp className="w-3 h-3 mr-1 rotate-180" />}
                        {item.diff}
                      </span>
                    </td>
                    <td className="px-6 py-4 text-slate-600">{item.vol}</td>
                    <td className="px-6 py-4 text-blue-600 hover:underline cursor-pointer">{item.post}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {activeTab === 'competitors' && (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="lg:col-span-1 space-y-4">
            <div className="bg-white p-5 rounded-2xl shadow-sm border border-slate-100">
              <label className="block text-sm font-bold text-slate-800 mb-2">Analyze Topic</label>
              <div className="flex gap-2">
                <input type="text" placeholder="e.g. Machine Learning" className="flex-1 border border-slate-200 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500" />
                <button className="bg-slate-900 text-white px-4 rounded-lg hover:bg-slate-800 transition-colors"><Search className="w-4 h-4" /></button>
              </div>
            </div>
            
            <div className="bg-gradient-to-br from-blue-50 to-indigo-50 p-5 rounded-2xl border border-blue-100">
              <h3 className="font-bold text-blue-900 mb-3 flex items-center"><Activity className="w-4 h-4 mr-2" /> Gemini Suggestions</h3>
              <ul className="space-y-3 text-sm text-blue-800">
                <li className="flex items-start"><div className="w-1.5 h-1.5 rounded-full bg-blue-500 mt-1.5 mr-2 shrink-0"></div> Competitors are missing "Cost Analysis" section. Add it to rank higher.</li>
                <li className="flex items-start"><div className="w-1.5 h-1.5 rounded-full bg-blue-500 mt-1.5 mr-2 shrink-0"></div> Average word count for top 10 is 2,400 words.</li>
              </ul>
            </div>
          </div>
          
          <div className="lg:col-span-2 bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden">
            <div className="px-6 py-4 border-b border-slate-100 bg-slate-50"><h3 className="font-bold text-slate-900">Top 10 Competitors</h3></div>
            <div className="p-4 space-y-3">
              {[1, 2, 3].map(i => (
                <div key={i} className="p-4 border border-slate-100 rounded-xl flex items-center justify-between hover:bg-slate-50 transition-colors">
                  <div className="flex items-center gap-4">
                    <div className="w-8 h-8 rounded bg-slate-100 flex items-center justify-center font-bold text-slate-500">#{i}</div>
                    <div>
                      <h4 className="font-medium text-blue-600 hover:underline cursor-pointer">Ultimate Guide to Machine Learning {2026-i}</h4>
                      <p className="text-xs text-slate-500">techblog{i}.com • 2,{800-i*100} words</p>
                    </div>
                  </div>
                  <div className="text-right">
                    <p className="text-xs font-bold text-slate-500 uppercase">Est. DA</p>
                    <p className="font-bold text-slate-800">{85-i*5}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {activeTab === 'health' && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <div className="flex items-center justify-between mb-6">
              <h3 className="font-bold text-slate-900 flex items-center"><HeartPulse className="w-5 h-5 mr-2 text-rose-500" /> Site SEO Health</h3>
              <span className="bg-emerald-100 text-emerald-700 px-3 py-1 rounded-full text-xs font-bold">Score: 92/100</span>
            </div>
            <div className="space-y-4">
              <div className="flex justify-between items-center p-3 bg-slate-50 rounded-lg">
                <span className="font-medium text-slate-700">Broken Links</span>
                <span className="text-emerald-600 font-bold">0</span>
              </div>
              <div className="flex justify-between items-center p-3 bg-slate-50 rounded-lg">
                <span className="font-medium text-slate-700">Missing Meta Tags</span>
                <span className="text-emerald-600 font-bold">0</span>
              </div>
              <div className="flex justify-between items-center p-3 bg-red-50 rounded-lg border border-red-100">
                <span className="font-medium text-red-700">Large Images (&gt;200kb)</span>
                <span className="text-red-700 font-bold">12</span>
              </div>
            </div>
          </div>
          
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <h3 className="font-bold text-slate-900 mb-4 flex items-center"><AlertCircle className="w-5 h-5 mr-2 text-amber-500"/> Action Items</h3>
            <ul className="space-y-3 text-sm">
              <li className="flex gap-3">
                <button className="px-3 py-1 bg-amber-100 text-amber-700 rounded text-xs font-bold shrink-0 h-fit">FIX</button>
                <span className="text-slate-600">Compress 12 large WebP images on "Tech BD" site to improve page speed.</span>
              </li>
              <li className="flex gap-3">
                <button className="px-3 py-1 bg-blue-100 text-blue-700 rounded text-xs font-bold shrink-0 h-fit">AUTO</button>
                <span className="text-slate-600">Update internal linking structure for orphaned posts (System will run tonight).</span>
              </li>
            </ul>
          </div>
        </div>
      )}
    </div>
  );
}
