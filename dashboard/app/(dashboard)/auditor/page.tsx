'use client';

import { useState, useRef } from 'react';
import { ShieldCheck, Cpu, Files, Play, Copy, Check, AlertCircle, Loader2 } from 'lucide-react';
import clsx from 'clsx';

const AGENT_FILES = [
  'orchestrator.py', 'content_agent.py', 'trend_agent.py', 'crawler_agent.py',
  'drive_agent.py', 'seo_agent.py', 'image_agent.py', 'qa_agent.py',
  'publisher_agent.py', 'indexer_agent.py', 'social_agent.py', 'telegram_agent.py',
  'competitor_agent.py', 'learning_agent.py', 'multisite_agent.py', 'adsense_agent.py'
];

const AUDIT_TYPES = [
  { id: 'full', name: 'Full Audit', icon: ShieldCheck },
  { id: 'function', name: 'Function Analysis', icon: Cpu },
  { id: 'relations', name: 'File Relations & Data Flow', icon: Files },
  { id: 'errors', name: 'Error Detection', icon: AlertCircle },
  { id: 'fix', name: 'Auto Fix', icon: ShieldCheck }
];

export default function CodeAuditor() {
  const [selectedFiles, setSelectedFiles] = useState<string[]>([]);
  const [auditType, setAuditType] = useState('full');
  const [pastedCode, setPastedCode] = useState('');
  const [result, setResult] = useState('');
  const [isAuditing, setIsAuditing] = useState(false);
  const [isCopied, setIsCopied] = useState(false);
  
  const resultRef = useRef<HTMLDivElement>(null);

  const toggleFile = (file: string) => {
    if (file === 'ALL') {
      setSelectedFiles(selectedFiles.length === AGENT_FILES.length ? [] : [...AGENT_FILES]);
      return;
    }
    setSelectedFiles(prev => 
      prev.includes(file) ? prev.filter(f => f !== file) : [...prev, file]
    );
  };

  const runAudit = async () => {
    if (selectedFiles.length === 0 && !pastedCode) return;
    
    setIsAuditing(true);
    setResult('');
    
    try {
      const response = await fetch('http://127.0.0.1:8000/audit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          files: selectedFiles,
          audit_type: auditType,
          code: pastedCode
        })
      });

      if (!response.body) return;
      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        const chunk = decoder.decode(value, { stream: true });
        setResult(prev => prev + chunk);
      }
    } catch (error) {
      setResult('Error connecting to Anthropic API. Please check backend status.');
    } finally {
      setIsAuditing(false);
    }
  };

  const copyResult = () => {
    navigator.clipboard.writeText(result);
    setIsCopied(true);
    setTimeout(() => setIsCopied(false), 2000);
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold tracking-tight text-slate-900 flex items-center">
          <ShieldCheck className="w-8 h-8 mr-3 text-indigo-600" /> AI Code Auditor
        </h1>
        <p className="text-slate-500 mt-1">Advanced system audit powered by Claude-4 (Antigravity).</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Column: Controls */}
        <div className="lg:col-span-4 space-y-6">
          <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-5">
            <div className="flex justify-between items-center mb-4">
              <h3 className="font-bold text-slate-800">Select Agents</h3>
              <button 
                onClick={() => toggleFile('ALL')}
                className="text-xs font-bold text-indigo-600 hover:underline"
              >
                {selectedFiles.length === AGENT_FILES.length ? 'Deselect All' : 'Select All'}
              </button>
            </div>
            <div className="grid grid-cols-2 gap-2 max-h-64 overflow-y-auto pr-2 custom-scrollbar">
              {AGENT_FILES.map(file => (
                <button
                  key={file}
                  onClick={() => toggleFile(file)}
                  className={clsx(
                    "text-xs p-2 rounded-lg text-left transition-all border",
                    selectedFiles.includes(file) 
                      ? "bg-indigo-50 border-indigo-200 text-indigo-700 font-medium" 
                      : "bg-slate-50 border-slate-100 text-slate-500 hover:bg-slate-100"
                  )}
                >
                  {file}
                </button>
              ))}
            </div>
          </div>

          <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-5">
            <h3 className="font-bold text-slate-800 mb-4">Audit Type</h3>
            <div className="space-y-2">
              {AUDIT_TYPES.map(type => (
                <button
                  key={type.id}
                  onClick={() => setAuditType(type.id)}
                  className={clsx(
                    "w-full flex items-center p-3 rounded-xl text-sm transition-all border",
                    auditType === type.id 
                      ? "bg-slate-900 border-slate-900 text-white shadow-md" 
                      : "bg-white border-slate-100 text-slate-600 hover:bg-slate-50"
                  )}
                >
                  <type.icon className={clsx("w-4 h-4 mr-3", auditType === type.id ? "text-white" : "text-slate-400")} />
                  {type.name}
                </button>
              ))}
            </div>
          </div>

          <button
            onClick={runAudit}
            disabled={isAuditing || (selectedFiles.length === 0 && !pastedCode)}
            className={clsx(
              "w-full flex items-center justify-center py-4 rounded-2xl font-bold text-white transition-all shadow-lg",
              isAuditing ? "bg-slate-400 cursor-not-allowed" : "bg-indigo-600 hover:bg-indigo-700 shadow-indigo-600/20"
            )}
          >
            {isAuditing ? <Loader2 className="w-5 h-5 mr-2 animate-spin" /> : <Play className="w-5 h-5 mr-2" />}
            {isAuditing ? 'Auditing System...' : 'Run Analysis'}
          </button>
        </div>

        {/* Right Column: Code & Result */}
        <div className="lg:col-span-8 space-y-6">
          <div className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden flex flex-col h-[600px]">
            <div className="flex border-b border-slate-100 bg-slate-50">
              <button className="px-6 py-3 text-sm font-bold border-b-2 border-indigo-600 text-indigo-600 bg-white">Results Output</button>
              <div className="flex-1"></div>
              {result && (
                <button 
                  onClick={copyResult}
                  className="px-4 py-3 text-slate-500 hover:text-indigo-600 flex items-center text-xs font-bold transition-colors"
                >
                  {isCopied ? <Check className="w-4 h-4 mr-1" /> : <Copy className="w-4 h-4 mr-1" />}
                  {isCopied ? 'Copied!' : 'Copy Result'}
                </button>
              )}
            </div>
            
            <div className="flex-1 p-6 overflow-y-auto bg-slate-950 text-slate-300 font-mono text-sm leading-relaxed whitespace-pre-wrap selection:bg-indigo-500/30">
              {result ? result : (
                <div className="h-full flex flex-col items-center justify-center text-slate-500 space-y-4">
                  <div className="p-4 bg-slate-900 rounded-full">
                    <ShieldCheck className="w-8 h-8 opacity-20" />
                  </div>
                  <p className="text-center max-w-xs italic">Select files or paste code to start the audit. Results will stream in Bengali in real-time.</p>
                </div>
              )}
            </div>

            <div className="p-4 border-t border-slate-100 bg-white">
              <textarea
                placeholder="Or paste specific code block here for instant audit..."
                className="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm focus:ring-2 focus:ring-indigo-500 focus:outline-none min-h-[100px] resize-none"
                value={pastedCode}
                onChange={(e) => setPastedCode(e.target.value)}
              />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
