'use client';

import { useState } from 'react';
import { Send, MessageSquare, Bell, Users, Shield, Zap, Terminal, RefreshCw } from 'lucide-react';
import clsx from 'clsx';

export default function TelegramPage() {
  const [message, setMessage] = useState('');
  const [logs, setLogs] = useState([
    { time: '14:20', type: 'info', msg: 'Morning Briefing sent to Personal Chat' },
    { time: '13:05', type: 'alert', msg: 'Breaking News alert pushed to Global Group' },
    { time: '12:00', type: 'success', msg: 'Daily Revenue summary synced' },
  ]);

  const handleSendMessage = () => {
    if (!message) return;
    setLogs([{ time: new Date().toLocaleTimeString().slice(0,5), type: 'info', msg: `Manual Message: ${message}` }, ...logs]);
    setMessage('');
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-slate-900">Telegram Bot Control</h1>
          <p className="text-slate-500 mt-1">Manage bot broadcasts, notifications, and real-time monitoring.</p>
        </div>
        <div className="flex items-center space-x-2 bg-emerald-100 text-emerald-700 px-4 py-2 rounded-xl border border-emerald-200">
          <Zap className="w-4 h-4 fill-emerald-500" />
          <span className="text-sm font-bold uppercase tracking-wider">Bot Online</span>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Quick Broadcast */}
        <div className="lg:col-span-2 space-y-6">
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <h3 className="font-bold text-slate-900 mb-4 flex items-center"><Send className="w-5 h-5 mr-2 text-blue-500" /> Quick Broadcast</h3>
            <div className="space-y-4">
              <textarea 
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                placeholder="Type a message to send to all linked channels..."
                className="w-full h-32 p-4 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:outline-none text-slate-700"
              />
              <div className="flex justify-between items-center">
                <div className="flex gap-2">
                  <span className="px-3 py-1 bg-slate-100 text-slate-600 rounded-lg text-xs font-bold border border-slate-200 cursor-pointer hover:bg-slate-200">#breaking</span>
                  <span className="px-3 py-1 bg-slate-100 text-slate-600 rounded-lg text-xs font-bold border border-slate-200 cursor-pointer hover:bg-slate-200">#update</span>
                </div>
                <button 
                  onClick={handleSendMessage}
                  className="px-6 py-2.5 bg-blue-600 text-white rounded-lg font-bold hover:bg-blue-700 shadow-lg shadow-blue-600/20 transition-all flex items-center"
                >
                  Send Message <Send className="w-4 h-4 ml-2" />
                </button>
              </div>
            </div>
          </div>

          <div className="bg-slate-900 p-6 rounded-2xl shadow-xl border border-slate-800 text-slate-300">
            <div className="flex justify-between items-center mb-4">
              <h3 className="font-bold text-white flex items-center"><Terminal className="w-5 h-5 mr-2 text-blue-400" /> Bot Activity Logs</h3>
              <button onClick={() => setLogs([])} className="text-xs text-slate-500 hover:text-white transition-colors flex items-center">
                <RefreshCw className="w-3 h-3 mr-1" /> Clear Logs
              </button>
            </div>
            <div className="space-y-2 font-mono text-xs overflow-y-auto max-h-60 scrollbar-hide">
              {logs.map((log, i) => (
                <div key={i} className="flex gap-3 py-1 border-b border-slate-800/50">
                  <span className="text-slate-600">[{log.time}]</span>
                  <span className={clsx(
                    "font-bold uppercase",
                    log.type === 'alert' ? "text-amber-500" : log.type === 'success' ? "text-emerald-500" : "text-blue-400"
                  )}>[{log.type}]</span>
                  <span className="text-slate-300">{log.msg}</span>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Channels Sidebar */}
        <div className="lg:col-span-1 space-y-6">
          <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
            <h3 className="font-bold text-slate-900 mb-6 flex items-center"><Users className="w-5 h-5 mr-2 text-indigo-500" /> Linked Channels</h3>
            <div className="space-y-4">
              <ChannelItem name="Personal Admin" id="@aehsj_admin" type="Private" members="1" />
              <ChannelItem name="Global AI News" id="@ai_news_hub" type="Public" members="12.5K" />
              <ChannelItem name="Ops Alerts" id="-10012345678" type="Group" members="8" />
            </div>
            <button className="w-full mt-6 py-3 border-2 border-dashed border-slate-200 text-slate-500 font-bold rounded-xl hover:border-blue-300 hover:text-blue-600 transition-all text-sm">
              + Link New Channel
            </button>
          </div>

          <div className="bg-gradient-to-br from-indigo-600 to-blue-700 p-6 rounded-2xl text-white shadow-lg shadow-blue-900/20">
            <h3 className="font-bold mb-3 flex items-center"><Shield className="w-4 h-4 mr-2" /> Security Policy</h3>
            <p className="text-xs opacity-80 leading-relaxed">
              All messages are encrypted. Bot uses restricted API tokens to prevent unauthorized administrative actions.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}

function ChannelItem({ name, id, type, members }: any) {
  return (
    <div className="p-3 border border-slate-100 rounded-xl hover:bg-slate-50 transition-colors group">
      <div className="flex justify-between items-start">
        <div className="flex items-center">
          <div className="w-8 h-8 rounded-lg bg-slate-100 flex items-center justify-center text-slate-500 group-hover:bg-blue-100 group-hover:text-blue-600 transition-colors">
            <MessageSquare className="w-4 h-4" />
          </div>
          <div className="ml-3">
            <p className="text-sm font-bold text-slate-800">{name}</p>
            <p className="text-[10px] text-slate-500">{id}</p>
          </div>
        </div>
        <span className="text-[10px] font-black uppercase text-slate-400">{type}</span>
      </div>
      <div className="mt-3 flex justify-between items-center">
        <span className="text-[10px] font-bold text-slate-500">{members} active nodes</span>
        <button className="text-[10px] font-bold text-blue-600 hover:underline">Config</button>
      </div>
    </div>
  );
}
