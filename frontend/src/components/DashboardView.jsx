import React from 'react';
import { Activity, Heart, Scale, Droplet, Moon, Sparkles, Calendar, Clock, ArrowRight, AlertTriangle, ChevronRight } from 'lucide-react';
import { motion } from 'framer-motion';

const DashboardView = () => {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 animate-in fade-in duration-300">
      {/* Left Column (60%) */}
      <div className="lg:col-span-7 flex flex-col gap-6">
        
        {/* Health Overview Card */}
        <motion.div 
          whileHover={{ y: -4, scale: 1.01 }}
          className="bg-white rounded-2xl border border-slate-200 shadow-sm p-6 hover:shadow-xl hover:shadow-blue-500/10 hover:border-blue-300 transition-all duration-300"
        >
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-xl font-bold text-slate-900">Health Overview</h2>
            <button className="text-sm font-medium text-blue-600 hover:text-blue-700 flex items-center gap-1 transition-colors">
              Full Report <ChevronRight className="w-4 h-4" />
            </button>
          </div>

          <div className="flex flex-col sm:flex-row gap-6 mb-8">
            {/* Metric Gauge */}
            <div className="flex flex-col items-center justify-center bg-slate-50 p-6 rounded-2xl border border-slate-100 flex-1">
              <div className="relative w-32 h-32 flex items-center justify-center mb-4">
                <motion.div
                  className="absolute inset-0 rounded-full border-[6px] border-blue-400"
                  animate={{ scale: [1, 1.15, 1], opacity: [0.3, 0, 0.3] }}
                  transition={{ duration: 2, repeat: Infinity, ease: "easeInOut" }}
                />
                <svg className="w-full h-full transform -rotate-90 absolute inset-0">
                  <circle cx="64" cy="64" r="56" stroke="#e2e8f0" strokeWidth="12" fill="none" />
                  <circle cx="64" cy="64" r="56" stroke="#2563eb" strokeWidth="12" fill="none" strokeDasharray="351.8" strokeDashoffset="28" strokeLinecap="round" className="transition-all duration-1000 ease-out" />
                </svg>
                <div className="text-center">
                  <span className="text-3xl font-black text-blue-600">92</span>
                  <span className="text-slate-400 font-bold text-lg">/100</span>
                </div>
              </div>
              <span className="bg-green-100 text-green-700 px-4 py-1.5 rounded-full text-sm font-bold uppercase tracking-wide border border-green-200 shadow-sm">Excellent</span>
            </div>

            {/* Vitals Row */}
            <div className="flex flex-col gap-3 flex-1 justify-center">
              <div className="flex items-center justify-between p-3 bg-slate-50 rounded-xl border border-slate-100 hover:border-slate-300 transition-colors">
                <div className="flex items-center gap-3">
                  <div className="bg-red-100 p-2 rounded-lg text-red-600">
                    <Heart className="w-5 h-5" />
                  </div>
                  <span className="font-semibold text-slate-700">Blood Pressure</span>
                </div>
                <span className="font-bold text-slate-900">120/80 <span className="text-xs text-slate-500 font-normal">mmHg</span></span>
              </div>
              
              <div className="flex items-center justify-between p-3 bg-slate-50 rounded-xl border border-slate-100 hover:border-slate-300 transition-colors">
                <div className="flex items-center gap-3">
                  <div className="bg-blue-100 p-2 rounded-lg text-blue-600">
                    <Activity className="w-5 h-5" />
                  </div>
                  <span className="font-semibold text-slate-700">Heart Rate</span>
                </div>
                <span className="font-bold text-slate-900">72 <span className="text-xs text-slate-500 font-normal">bpm</span></span>
              </div>

              <div className="flex items-center justify-between p-3 bg-slate-50 rounded-xl border border-slate-100 hover:border-slate-300 transition-colors">
                <div className="flex items-center gap-3">
                  <div className="bg-purple-100 p-2 rounded-lg text-purple-600">
                    <Scale className="w-5 h-5" />
                  </div>
                  <span className="font-semibold text-slate-700">BMI</span>
                </div>
                <span className="font-bold text-slate-900">22.4</span>
              </div>
            </div>
          </div>

          {/* Health History Trend */}
          <div>
            <h3 className="text-sm font-bold text-slate-500 uppercase tracking-wider mb-4">6-Month Stability Trend</h3>
            <div className="h-32 w-full relative bg-slate-50 rounded-xl border border-slate-100 p-4 flex items-end">
              <svg viewBox="0 0 400 100" className="w-full h-full overflow-visible" preserveAspectRatio="none">
                <defs>
                  <linearGradient id="trendGradient" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stopColor="#2563eb" stopOpacity="0.15" />
                    <stop offset="100%" stopColor="#2563eb" stopOpacity="0" />
                  </linearGradient>
                </defs>
                <path d="M0,80 L80,60 L160,70 L240,40 L320,50 L400,20 L400,100 L0,100 Z" fill="url(#trendGradient)" className="animate-in fade-in duration-1000" />
                <path d="M0,80 L80,60 L160,70 L240,40 L320,50 L400,20" fill="none" stroke="#2563eb" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
                <circle cx="80" cy="60" r="4.5" fill="white" stroke="#2563eb" strokeWidth="2.5" className="hover:r-[6px] transition-all cursor-pointer" />
                <circle cx="160" cy="70" r="4.5" fill="white" stroke="#2563eb" strokeWidth="2.5" className="hover:r-[6px] transition-all cursor-pointer" />
                <circle cx="240" cy="40" r="4.5" fill="white" stroke="#2563eb" strokeWidth="2.5" className="hover:r-[6px] transition-all cursor-pointer" />
                <circle cx="320" cy="50" r="4.5" fill="white" stroke="#2563eb" strokeWidth="2.5" className="hover:r-[6px] transition-all cursor-pointer" />
                <circle cx="400" cy="20" r="4.5" fill="white" stroke="#2563eb" strokeWidth="2.5" className="hover:r-[6px] transition-all cursor-pointer" />
              </svg>
              <div className="absolute bottom-1 left-3 right-3 flex justify-between text-xs font-bold text-slate-400">
                <span>Jan</span>
                <span>Feb</span>
                <span>Mar</span>
                <span>Apr</span>
                <span>May</span>
                <span>Jun</span>
              </div>
            </div>
          </div>
        </motion.div>

        {/* Nutrition & Lifestyle Intelligence Card */}
        <motion.div 
          whileHover={{ y: -4, scale: 1.01 }}
          className="bg-white rounded-2xl border border-slate-200 shadow-sm p-6 hover:shadow-xl hover:shadow-blue-500/10 hover:border-blue-300 transition-all duration-300"
        >
          <div className="flex items-center justify-between mb-5">
            <h2 className="text-xl font-bold text-slate-900">Lifestyle Intelligence</h2>
          </div>

          <div className="bg-amber-50 border border-amber-200 rounded-xl p-4 flex gap-3 mb-6 shadow-sm">
            <AlertTriangle className="w-5 h-5 text-amber-600 shrink-0 mt-0.5 animate-pulse" />
            <div>
              <p className="font-bold text-amber-800">⚠️ Recurring Vitamin D Deficiency Risk Detected</p>
              <p className="text-sm text-amber-700 mt-1">Your recent reports and lack of outdoor activity suggest a potential drop.</p>
            </div>
          </div>

          <div className="mb-6">
            <h3 className="text-sm font-bold text-slate-500 uppercase tracking-wider mb-3">AI Recommendations</h3>
            <div className="flex flex-wrap gap-2">
              <span className="bg-blue-50 text-blue-700 px-3.5 py-1.5 rounded-full text-sm font-bold border border-blue-200 hover:bg-blue-100 hover:border-blue-300 cursor-pointer transition-all shadow-sm active:scale-95">Increase Sunlight</span>
              <span className="bg-blue-50 text-blue-700 px-3.5 py-1.5 rounded-full text-sm font-bold border border-blue-200 hover:bg-blue-100 hover:border-blue-300 cursor-pointer transition-all shadow-sm active:scale-95">Magnesium Supplement</span>
              <span className="bg-blue-50 text-blue-700 px-3.5 py-1.5 rounded-full text-sm font-bold border border-blue-200 hover:bg-blue-100 hover:border-blue-300 cursor-pointer transition-all shadow-sm active:scale-95">Outdoor Walk</span>
            </div>
          </div>

          <div>
             <h3 className="text-sm font-bold text-slate-500 uppercase tracking-wider mb-4">Daily Targets</h3>
             <div className="flex flex-col gap-5">
                <div>
                  <div className="flex justify-between items-center mb-2">
                    <span className="font-semibold text-slate-700 flex items-center gap-2"><Moon className="w-4 h-4 text-indigo-500" /> Sleep Quality</span>
                    <span className="font-bold text-slate-900">82%</span>
                  </div>
                  <div className="h-2.5 w-full bg-slate-100 rounded-full overflow-hidden border border-slate-200/50">
                    <div className="h-full bg-indigo-500 rounded-full transition-all duration-1000 ease-out" style={{ width: '82%' }}></div>
                  </div>
                </div>
                <div>
                  <div className="flex justify-between items-center mb-2">
                    <span className="font-semibold text-slate-700 flex items-center gap-2"><Droplet className="w-4 h-4 text-cyan-500" /> Hydration Level</span>
                    <span className="font-bold text-slate-900">65%</span>
                  </div>
                  <div className="h-2.5 w-full bg-slate-100 rounded-full overflow-hidden border border-slate-200/50">
                    <div className="h-full bg-cyan-500 rounded-full transition-all duration-1000 ease-out" style={{ width: '65%' }}></div>
                  </div>
                </div>
             </div>
          </div>
        </motion.div>

      </div>

      {/* Right Column (40%) */}
      <div className="lg:col-span-5 flex flex-col gap-6">
        
        {/* AI Risk Forecast Engine Card */}
        <motion.div 
          whileHover={{ y: -4, scale: 1.01 }}
          className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden flex flex-col hover:shadow-xl hover:shadow-blue-500/10 hover:border-blue-300 transition-all duration-300"
        >
          <div className="bg-gradient-to-r from-blue-600 to-indigo-700 p-5 text-white flex items-center gap-3">
            <Sparkles className="w-6 h-6 text-blue-200 animate-pulse" />
            <h2 className="text-lg font-bold tracking-wide">AI Health Prediction Engine</h2>
          </div>
          <div className="p-6 flex flex-col gap-5 flex-1 bg-gradient-to-b from-blue-50/30 to-white">
            <div className="bg-white border border-blue-100 p-5 rounded-xl shadow-sm relative overflow-hidden">
              <div className="absolute top-0 left-0 w-1.5 h-full bg-blue-500 rounded-l-xl"></div>
              <p className="text-slate-700 font-medium leading-relaxed italic">
                "Correlating past fatigue records with current sleep metrics indicates an <span className="font-black text-blue-700 underline decoration-blue-200 decoration-2 underline-offset-4">82% probability</span> of Vitamin D deficiency recurrence."
              </p>
            </div>
            
            <div className="flex items-center justify-between p-5 bg-red-50 rounded-xl border border-red-100 mt-auto shadow-inner">
              <div>
                <p className="text-xs font-bold text-red-500 uppercase tracking-wider mb-1">Risk Assessment</p>
                <p className="font-black text-red-700 text-lg">High Probability</p>
              </div>
              <Activity className="w-10 h-10 text-red-400 opacity-60" />
            </div>
          </div>
        </motion.div>

        {/* Upcoming Appointment Card */}
        <motion.div 
          whileHover={{ y: -4, scale: 1.01 }}
          className="bg-white rounded-2xl border border-slate-200 shadow-sm p-6 relative overflow-hidden hover:shadow-xl hover:shadow-blue-500/10 hover:border-blue-300 transition-all duration-300"
        >
          <div className="absolute -top-4 -right-4 p-4 opacity-5 transform rotate-12 pointer-events-none">
            <Calendar className="w-32 h-32" />
          </div>
          <h2 className="text-lg font-bold text-slate-900 mb-6 flex items-center gap-2">
            <Calendar className="w-5 h-5 text-blue-600" /> Upcoming Appointment
          </h2>
          
          <div className="flex flex-col gap-5 relative z-10">
            <div className="flex items-start gap-4">
              <div className="w-14 h-14 rounded-full bg-blue-100 flex items-center justify-center text-blue-700 font-bold text-2xl border-[3px] border-white shadow-sm shrink-0">
                S
              </div>
              <div className="mt-1">
                <h3 className="font-bold text-slate-900 text-xl">Dr. Sharma</h3>
                <p className="text-sm font-semibold text-blue-600 mt-0.5">Cardiologist <span className="text-slate-300 mx-1">|</span> <span className="text-slate-600">Apollo Hospital</span></p>
              </div>
            </div>
            
            <div className="bg-slate-50 border border-slate-200 rounded-xl p-3.5 flex items-center gap-3 shadow-sm">
              <div className="bg-white p-2 rounded-lg shadow-sm border border-slate-100">
                <Clock className="w-5 h-5 text-blue-600" />
              </div>
              <div>
                <p className="text-xs font-bold text-slate-500 uppercase tracking-wider">Confirmed Slot</p>
                <p className="font-black text-slate-900 text-base">Today at 4:30 PM</p>
              </div>
            </div>

            <motion.button 
              whileTap={{ scale: 0.96 }}
              className="w-full mt-2 bg-white border-2 border-slate-200 hover:border-blue-600 hover:bg-blue-50 hover:text-blue-700 text-slate-700 font-bold py-3 rounded-xl transition-all shadow-sm flex items-center justify-center gap-2"
            >
              View Booking Details <ArrowRight className="w-4 h-4" />
            </motion.button>
          </div>
        </motion.div>

      </div>
    </div>
  );
};

export default DashboardView;
