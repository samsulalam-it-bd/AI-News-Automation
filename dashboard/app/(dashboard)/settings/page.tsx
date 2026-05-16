'use client';

import { Save, Key, Clock, MessageCircle, Cloud, GripVertical, CheckCircle2 } from 'lucide-react';
import { useState } from 'react';
import clsx from 'clsx';

export default function SettingsPage() {
  const [activeTab, setActiveTab] = useState('ai');

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-5xl">
      <div>
        <h1 className="text-3xl font-bold tracking-tight text-slate-900">System Settings</h1>
        <p className="text-slate-500 mt-1">Configure AI agents, scheduling, and integrations.</p>
      </div>

      <div className="flex flex-col md:flex-row gap-8">
        {/* Settings Navigation */}
        <div className="w-full md:w-64 space-y-1">
          <TabButton id="ai" label="AI Configuration" icon={Key} activeTab={activeTab} onClick={setActiveTab} />
          <TabButton id="schedule" label="Schedule & Limits" icon={Clock} activeTab={activeTab} onClick={setActiveTab} />
          <TabButton id="notifications" label="Notifications" icon={MessageCircle} activeTab={activeTab} onClick={setActiveTab} />
          <TabButton id="google" label="Google Integration" icon={Cloud} activeTab={activeTab} onClick={setActiveTab} />
        </div>

        {/* Settings Content */}
        <div className="flex-1 bg-white rounded-2xl shadow-sm border border-slate-100 p-6 md:p-8">
          
          {activeTab === 'ai' && (
            <div className="space-y-8 animate-in fade-in slide-in-from-right-4 duration-300">
              <div>
                <h2 className="text-xl font-bold text-slate-900 mb-4">AI API Keys</h2>
                <div className="space-y-4">
                  <ApiKeyInput label="Gemini API Key (Primary)" defaultValue="AIzaSyA***masked***" />
                  <ApiKeyInput label="Claude API Key (Fallback)" defaultValue="" placeholder="sk-ant-api03-..." />
                  <ApiKeyInput label="OpenAI API Key (Optional)" defaultValue="" placeholder="sk-proj-..." />
                </div>
              </div>

              <div className="pt-6 border-t border-slate-100">
                <h2 className="text-xl font-bold text-slate-900 mb-4">AI Priority & Budget</h2>
                <div className="bg-slate-50 border border-slate-200 rounded-xl p-4 space-y-2 mb-6">
                  {/* Draggable Mock List */}
                  {['Gemini 1.5 Pro', 'Claude 3.5 Sonnet', 'GPT-4o'].map((ai, idx) => (
                    <div key={idx} className="flex items-center justify-between p-3 bg-white border border-slate-200 rounded-lg cursor-grab active:cursor-grabbing hover:border-blue-300 transition-colors">
                      <div className="flex items-center">
                        <GripVertical className="w-4 h-4 text-slate-400 mr-3" />
                        <span className="font-medium text-slate-700">{ai}</span>
                      </div>
                      <span className="text-xs font-bold text-slate-400">Priority {idx + 1}</span>
                    </div>
                  ))}
                </div>
                
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-2">Daily Budget Limit (USD)</label>
                  <div className="flex items-center max-w-xs">
                    <span className="bg-slate-100 border border-r-0 border-slate-200 px-4 py-2 rounded-l-lg text-slate-500 font-medium">$</span>
                    <input type="number" defaultValue={5.0} className="w-full border border-slate-200 rounded-r-lg px-4 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:outline-none" />
                  </div>
                  <p className="text-xs text-slate-500 mt-2">System will pause posting if daily API cost exceeds this limit.</p>
                </div>
              </div>
            </div>
          )}

          {activeTab === 'schedule' && (
            <div className="space-y-8 animate-in fade-in slide-in-from-right-4 duration-300">
              <div>
                <h2 className="text-xl font-bold text-slate-900 mb-4">Posting Schedule</h2>
                <div className="space-y-6">
                  <div>
                    <div className="flex justify-between mb-2">
                      <label className="block text-sm font-medium text-slate-700">Target Posts Per Day (Per Site)</label>
                      <span className="font-bold text-blue-600">10 Posts</span>
                    </div>
                    <input type="range" min="1" max="20" defaultValue="10" className="w-full accent-blue-600" />
                  </div>
                  
                  <div>
                    <label className="block text-sm font-medium text-slate-700 mb-3">Active Time Slots</label>
                    <div className="flex flex-wrap gap-2">
                      {['08:00 AM', '11:00 AM', '02:00 PM', '05:00 PM', '08:00 PM'].map(time => (
                        <div key={time} className="flex items-center px-3 py-1.5 bg-blue-50 border border-blue-100 text-blue-700 rounded-lg text-sm font-medium">
                          {time} <button className="ml-2 hover:text-red-500">&times;</button>
                        </div>
                      ))}
                      <button className="px-3 py-1.5 border border-dashed border-slate-300 text-slate-500 hover:text-slate-700 hover:border-slate-400 rounded-lg text-sm font-medium">+ Add Slot</button>
                    </div>
                  </div>

                  <div className="flex items-center p-4 bg-slate-50 rounded-xl border border-slate-100">
                    <input type="checkbox" id="weekend" defaultChecked className="w-4 h-4 text-blue-600 rounded border-slate-300 focus:ring-blue-500" />
                    <label htmlFor="weekend" className="ml-3 font-medium text-slate-700">Continue posting on weekends (Reduced frequency)</label>
                  </div>
                </div>
              </div>
            </div>
          )}

          {activeTab === 'notifications' && (
            <div className="space-y-8 animate-in fade-in slide-in-from-right-4 duration-300">
              <div>
                <h2 className="text-xl font-bold text-slate-900 mb-4">Telegram Integration</h2>
                <div className="space-y-4">
                  <ApiKeyInput label="Bot Token" defaultValue="123456789:ABCdefGHIjklMNOpqrSTUvwxYZ" />
                  <div className="grid grid-cols-2 gap-4">
                    <ApiKeyInput label="Personal Chat ID" defaultValue="987654321" />
                    <ApiKeyInput label="Group Chat ID (Optional)" defaultValue="" />
                  </div>
                </div>
              </div>
              <div className="pt-6 border-t border-slate-100">
                <h2 className="text-lg font-bold text-slate-900 mb-4">Notification Preferences</h2>
                <div className="space-y-3">
                  <Checkbox label="Send daily revenue & performance report" defaultChecked />
                  <Checkbox label="Alert when a viral trend is detected" defaultChecked />
                  <Checkbox label="Alert on critical errors (API limits, site down)" defaultChecked />
                  <Checkbox label="Notify on every successful post publish" />
                </div>
              </div>
            </div>
          )}

          {activeTab === 'google' && (
            <div className="space-y-8 animate-in fade-in slide-in-from-right-4 duration-300">
              <div>
                <h2 className="text-xl font-bold text-slate-900 mb-4">Google Services</h2>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-slate-700 mb-1">Google Drive Folder ID (For Docs Archive)</label>
                    <input type="text" defaultValue="1A2B3C4D5E6F7G8H9I0J" className="w-full border border-slate-200 rounded-lg px-4 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:outline-none" />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-slate-700 mb-1">AdSense Publisher ID</label>
                    <input type="text" defaultValue="pub-1234567890123456" className="w-full border border-slate-200 rounded-lg px-4 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:outline-none" />
                  </div>
                  <div className="p-4 bg-emerald-50 border border-emerald-100 rounded-xl flex items-start">
                    <CheckCircle2 className="w-5 h-5 text-emerald-600 mr-3 mt-0.5" />
                    <div>
                      <h4 className="font-bold text-emerald-800">Google Search Console Linked</h4>
                      <p className="text-sm text-emerald-600 mt-1">Indexing API is active and functioning correctly.</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          )}

          {/* Save Button Footer */}
          <div className="mt-8 pt-6 border-t border-slate-100 flex justify-end">
            <button className="flex items-center px-6 py-2.5 bg-blue-600 text-white hover:bg-blue-700 shadow-md shadow-blue-600/20 rounded-lg font-bold transition-all">
              <Save className="w-4 h-4 mr-2" /> Save Settings
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

function TabButton({ id, label, icon: Icon, activeTab, onClick }: any) {
  const isActive = activeTab === id;
  return (
    <button
      onClick={() => onClick(id)}
      className={clsx(
        "w-full flex items-center px-4 py-3 rounded-xl font-medium transition-all text-left",
        isActive ? "bg-white text-blue-600 shadow-sm border border-slate-200" : "text-slate-500 hover:bg-slate-200/50 hover:text-slate-800 border border-transparent"
      )}
    >
      <Icon className={clsx("w-5 h-5 mr-3", isActive ? "text-blue-500" : "text-slate-400")} />
      {label}
    </button>
  );
}

function ApiKeyInput({ label, defaultValue, placeholder }: any) {
  return (
    <div>
      <label className="block text-sm font-medium text-slate-700 mb-1">{label}</label>
      <div className="flex gap-2">
        <input 
          type="password" 
          defaultValue={defaultValue} 
          placeholder={placeholder}
          className="flex-1 border border-slate-200 rounded-lg px-4 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:outline-none font-mono" 
        />
        <button className="px-4 py-2 bg-slate-100 text-slate-600 font-medium rounded-lg hover:bg-slate-200 text-sm transition-colors">Test</button>
      </div>
    </div>
  );
}

function Checkbox({ label, defaultChecked }: { label: string, defaultChecked?: boolean }) {
  return (
    <label className="flex items-center p-3 border border-slate-100 rounded-xl hover:bg-slate-50 cursor-pointer transition-colors">
      <input type="checkbox" defaultChecked={defaultChecked} className="w-4 h-4 text-blue-600 rounded border-slate-300 focus:ring-blue-500" />
      <span className="ml-3 text-sm font-medium text-slate-700">{label}</span>
    </label>
  );
}
