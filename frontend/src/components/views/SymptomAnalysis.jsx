import React, { useState } from 'react';
import { Send, Activity, Stethoscope, ChevronRight, Bot, User, ShieldAlert } from 'lucide-react';

const SymptomAnalysis = ({ setActiveView }) => {
  const [inputText, setInputText] = useState('');
  const [messages, setMessages] = useState([
    { id: 1, sender: 'ai', text: 'Welcome to Nexus Health. Share how you are feeling and I’ll help by suggesting what you should consider next.' }
  ]);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [hasResult, setHasResult] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);

  const symptomShortcuts = [
    'Chest discomfort',
    'Headache',
    'Stomach pain',
    'Sore throat',
  ];

  const isGreetingMessage = (text) => {
    const normalized = text.trim().toLowerCase();
    const greetings = [
      'hi',
      'hello',
      'hey',
      'hiya',
      'good morning',
      'good afternoon',
      'good evening',
      'greetings',
    ];

    return greetings.some((greeting) => {
      return normalized === greeting || normalized.startsWith(`${greeting} `);
    }) && normalized.split(' ').length <= 3;
  };

  const handleQuickSymptom = (symptom) => {
    setInputText(symptom);
    handleSend(symptom);
  };

  const handleSend = async (text = inputText) => {
    const trimmedText = text.trim();
    if (!trimmedText) return;
    
    // Add user message
    const userText = trimmedText;
    const newUserMsg = { id: Date.now(), sender: 'user', text: userText };
    setMessages(prev => [...prev, newUserMsg]);
    setInputText('');

    if (isGreetingMessage(userText)) {
      setMessages(prev => [...prev, {
        id: Date.now(),
        sender: 'ai',
        text: 'Hello! I’m Nexus Health Assistant. Share what you are feeling and I’ll help you understand the next best step.',
      }]);
      setHasResult(false);
      return;
    }
    
    // Start Analysis
    setIsAnalyzing(true);
    setHasResult(false);
    setAnalysisResult(null);
    
    try {
      const response = await fetch('http://localhost:5000/api/v1/ai/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          symptoms: [userText],
          duration: "recently",
          pain_level: 5
        }),
      });

      const data = await response.json();
      
      if (response.ok && data.success) {
        setAnalysisResult(data.data);
        setMessages(prev => [...prev, { 
          id: Date.now(), 
          sender: 'ai', 
          text: data.data.explanation || 'I have analyzed your symptoms. It appears there are a few potential conditions. Please review the clinical analysis panel on the right for more details, and consider booking an appointment with a specialist.' 
        }]);
      } else {
        setMessages(prev => [...prev, { 
          id: Date.now(), 
          sender: 'ai', 
          text: 'I encountered an error analyzing your symptoms. Please try again later.' 
        }]);
      }
    } catch (error) {
      console.error("Error calling analyze API:", error);
      setMessages(prev => [...prev, { 
        id: Date.now(), 
        sender: 'ai', 
        text: 'I encountered a network error connecting to the clinical reasoning engine. Please make sure the backend is running.' 
      }]);
    } finally {
      setIsAnalyzing(false);
      setHasResult(true);
    }
  };

  const getRiskColor = (level) => {
    const l = (level || '').toLowerCase();
    if (l === 'high' || l === 'critical') return 'text-red-600';
    if (l === 'medium' || l === 'moderate') return 'text-orange-600';
    return 'text-green-600';
  };

  const getRiskBg = (level) => {
    const l = (level || '').toLowerCase();
    if (l === 'high' || l === 'critical') return 'bg-red-50 border-red-200';
    if (l === 'medium' || l === 'moderate') return 'bg-orange-50 border-orange-200';
    return 'bg-green-50 border-green-200';
  };

  return (
    <div className="flex flex-col lg:flex-row gap-6 h-full animate-in fade-in duration-500">
      
      {/* LEFT PANE - Chat Interface */}
      <div className="flex-1 bg-white rounded-xl border border-nexus-border shadow-sm flex flex-col min-h-[calc(100vh-10rem)] lg:h-[calc(100vh-10rem)] overflow-hidden">
        {/* Chat Header */}
        <div className="p-4 border-b border-nexus-border bg-white flex items-center gap-3 shrink-0">
          <div className="bg-nexus-blue p-2 rounded-lg">
            <Bot className="w-5 h-5 text-white" />
          </div>
          <div>
            <h2 className="font-bold text-nexus-textNavy leading-tight text-lg">Symptom Checker AI</h2>
            <p className="text-xs text-nexus-textSlate font-medium">Always active • Secure session</p>
          </div>
        </div>

        {/* Chat History */}
        <div className="flex-1 overflow-y-auto p-6 space-y-6 bg-slate-50/50">
          {messages.map((msg) => (
            <div key={msg.id} className={`flex gap-3 max-w-[85%] ${msg.sender === 'user' ? 'ml-auto flex-row-reverse' : ''}`}>
              <div className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 shadow-sm ${msg.sender === 'user' ? 'bg-white border border-nexus-border text-nexus-textNavy' : 'bg-nexus-blue text-white'}`}>
                {msg.sender === 'user' ? <User className="w-4 h-4" /> : <Bot className="w-4 h-4" />}
              </div>
              <div className={`p-4 rounded-2xl shadow-sm ${msg.sender === 'user' ? 'bg-gray-100 text-nexus-textNavy rounded-tr-none' : 'bg-nexus-softBlue text-nexus-textNavy border border-blue-100/50 rounded-tl-none'}`}>
                <p className="text-sm leading-relaxed">{msg.text}</p>
              </div>
            </div>
          ))}
          
          {/* Loading Indicator in Chat */}
          {isAnalyzing && (
            <div className="flex gap-3 max-w-[80%] animate-in fade-in duration-300">
              <div className="w-8 h-8 rounded-full bg-nexus-blue text-white flex items-center justify-center shrink-0 shadow-sm">
                <Bot className="w-4 h-4" />
              </div>
              <div className="p-4 rounded-2xl bg-nexus-softBlue border border-blue-100/50 rounded-tl-none flex items-center gap-2 h-[52px]">
                <div className="w-2 h-2 bg-nexus-blue/60 rounded-full animate-bounce"></div>
                <div className="w-2 h-2 bg-nexus-blue/60 rounded-full animate-bounce" style={{ animationDelay: '0.15s' }}></div>
                <div className="w-2 h-2 bg-nexus-blue/60 rounded-full animate-bounce" style={{ animationDelay: '0.3s' }}></div>
              </div>
            </div>
          )}
        </div>

        {/* Chat Input */}
        <div className="p-4 bg-white border-t border-nexus-border shrink-0">
          <div className="mb-4">
            <p className="text-sm font-semibold text-nexus-textNavy mb-3">Try one of these:</p>
            <div className="flex flex-wrap gap-2">
              {symptomShortcuts.map((shortcut) => (
                <button
                  key={shortcut}
                  onClick={() => handleQuickSymptom(shortcut)}
                  className="rounded-full border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-semibold text-slate-700 transition hover:-translate-y-0.5 hover:border-nexus-blue hover:bg-nexus-blue/10"
                >
                  {shortcut}
                </button>
              ))}
            </div>
          </div>

          <div className="relative shadow-sm rounded-xl overflow-hidden border border-transparent bg-gradient-to-r from-white via-slate-50 to-white">
            <textarea
              className="w-full bg-transparent border border-nexus-border rounded-xl p-4 pr-16 resize-none focus:outline-none focus:ring-2 focus:ring-nexus-blue/50 focus:border-nexus-blue text-sm text-nexus-textNavy placeholder:text-gray-400 transition-all shadow-inner"
              rows={3}
              placeholder="Describe what’s bothering you..."
              value={inputText}
              onChange={(e) => setInputText(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSend();
                }
              }}
            />
            <button 
              onClick={handleSend}
              disabled={!inputText.trim() || isAnalyzing}
              className="absolute bottom-4 right-4 bg-nexus-blue text-white p-2.5 rounded-lg hover:bg-blue-700 transition-transform duration-200 disabled:opacity-50 disabled:cursor-not-allowed shadow-md hover:shadow-lg active:scale-95"
            >
              <Send className="w-4 h-4 ml-0.5" />
            </button>
          </div>
          <p className="text-xs text-center text-nexus-textSlate mt-3 font-medium">
            Nexus Health Assistant is here to help you understand symptoms, but it’s not a medical diagnosis.
          </p>
        </div>
      </div>

      {/* RIGHT PANE - Live Analysis Result */}
      <div className="w-full lg:w-[400px] shrink-0 flex flex-col gap-6">
        
        {/* Empty State */}
        {(!hasResult && !isAnalyzing) && (
          <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-8 h-full flex flex-col items-center justify-center text-center opacity-80">
            <div className="w-20 h-20 bg-nexus-bg rounded-full flex items-center justify-center mb-5 shadow-inner">
              <Stethoscope className="w-8 h-8 text-nexus-textSlate" />
            </div>
            <h3 className="font-bold text-nexus-textNavy mb-2 text-lg">Awaiting Symptoms</h3>
            <p className="text-sm text-nexus-textSlate leading-relaxed">Describe your symptoms in the chat, and the AI engine will provide a real-time clinical analysis here.</p>
          </div>
        )}

        {/* Analyzing Skeleton Loader */}
        {isAnalyzing && (
          <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-6 h-full flex flex-col animate-pulse">
            <div className="flex items-center gap-2 mb-8">
              <div className="w-5 h-5 bg-gray-200 rounded-md"></div>
              <div className="h-6 bg-gray-200 rounded w-1/2"></div>
            </div>
            
            <div className="border border-gray-100 rounded-xl p-5 mb-8 bg-slate-50">
              <div className="h-4 bg-gray-200 rounded w-1/4 mb-4"></div>
              <div className="h-8 bg-gray-200 rounded-md w-1/3"></div>
            </div>

            <div className="h-5 bg-gray-200 rounded w-1/2 mb-5"></div>
            <div className="space-y-4 mb-8">
              <div className="h-16 bg-gray-100 rounded-xl w-full border border-gray-50"></div>
              <div className="h-16 bg-gray-100 rounded-xl w-full border border-gray-50"></div>
              <div className="h-16 bg-gray-100 rounded-xl w-full border border-gray-50"></div>
            </div>

            <div className="mt-auto pt-6 border-t border-gray-100">
              <div className="h-12 bg-gray-200 rounded-lg w-full"></div>
            </div>
          </div>
        )}

        {/* Results Panel */}
        {(hasResult && analysisResult) && (
          <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-6 flex flex-col h-full animate-in slide-in-from-right-4 duration-500">
            <h2 className="text-lg font-bold text-nexus-textNavy mb-6 flex items-center gap-2">
              <div className="bg-nexus-softBlue p-1.5 rounded-lg">
                <Activity className="w-5 h-5 text-nexus-blue" />
              </div>
              Clinical Analysis
            </h2>
            
            {/* Risk Level */}
            <div className={`border rounded-xl p-5 mb-6 flex items-start gap-4 shadow-sm relative overflow-hidden ${getRiskBg(analysisResult.risk_level)}`}>
              <div className="absolute top-0 right-0 w-24 h-24 bg-white/40 rounded-full blur-2xl -mr-10 -mt-10"></div>
              <ShieldAlert className={`w-7 h-7 shrink-0 mt-1 relative z-10 ${getRiskColor(analysisResult.risk_level)}`} />
              <div className="relative z-10">
                <p className="text-[11px] font-bold text-gray-600 uppercase tracking-widest mb-1">Risk Level</p>
                <p className={`text-xl font-black leading-none mb-2 capitalize ${getRiskColor(analysisResult.risk_level)}`}>
                  {analysisResult.risk_level || 'Unknown'}
                </p>
                <p className="text-xs text-gray-700 font-medium leading-relaxed">
                  {analysisResult.emergency_detected ? 'Emergency situation detected. Please seek immediate medical attention.' : 'Review conditions below for further details.'}
                </p>
              </div>
            </div>

            {/* Possible Conditions */}
            <div className="mb-6 flex-1">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-sm font-bold text-nexus-textNavy">Possible Conditions</h3>
                <span className="text-[10px] bg-gray-100 text-gray-500 px-2 py-1 rounded-md font-bold tracking-wide uppercase">(AI is not a diagnosis)</span>
              </div>
              <ul className="space-y-3">
                {analysisResult.possible_conditions?.map((condition, idx) => (
                  <li key={idx} className={`flex items-start gap-3 p-3.5 rounded-xl border shadow-sm transition-colors ${idx === 0 ? 'bg-white border-nexus-border hover:border-nexus-blue/30' : 'bg-nexus-bg/50 border-transparent'}`}>
                    <div className={`w-2 h-2 rounded-full mt-1.5 shrink-0 ${idx === 0 ? 'bg-nexus-blue shadow-[0_0_8px_rgba(37,99,235,0.5)]' : 'bg-gray-300'}`}></div>
                    <div>
                      <p className={`text-sm font-bold ${idx === 0 ? 'text-nexus-textNavy' : 'text-gray-700'}`}>{condition}</p>
                    </div>
                  </li>
                ))}
                {(!analysisResult.possible_conditions || analysisResult.possible_conditions.length === 0) && (
                   <li className="text-sm text-gray-500 italic">No specific conditions identified.</li>
                )}
              </ul>
            </div>

            {/* Recommended Specialist */}
            <div className="mt-auto border-t border-nexus-border pt-6">
              <h3 className="text-[11px] font-bold text-nexus-textSlate uppercase tracking-widest mb-4">Recommended Action</h3>
              <div className="flex items-center justify-between mb-5">
                <div className="flex items-center gap-3">
                  <div className="bg-indigo-50 p-2.5 rounded-xl border border-indigo-100">
                    <Stethoscope className="w-5 h-5 text-indigo-600" />
                  </div>
                  <div>
                    <p className="text-sm font-bold text-nexus-textNavy">{analysisResult.recommended_specialization || 'General Physician'}</p>
                    <p className="text-xs font-medium text-nexus-textSlate mt-0.5">For clinical evaluation</p>
                  </div>
                </div>
              </div>
              
              <button 
                onClick={() => setActiveView('Smart Booking')}
                className="w-full bg-nexus-blue text-white py-3.5 rounded-xl font-bold text-sm hover:bg-blue-700 transition-all flex items-center justify-center gap-2 shadow-md hover:shadow-lg active:scale-[0.98]"
              >
                Find Doctors
                <ChevronRight className="w-4 h-4" />
              </button>
            </div>

          </div>
        )}

      </div>
    </div>
  );
};

export default SymptomAnalysis;
