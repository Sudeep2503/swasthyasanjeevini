import React from 'react';
import { Activity, AlertTriangle, Calendar, Droplets, Moon, TrendingUp } from 'lucide-react';

const Dashboard = () => {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 animate-in fade-in slide-in-from-bottom-2 duration-500">
      {/* LEFT COLUMN (60% Width -> 7/12 cols in Tailwind) */}
      <div className="lg:col-span-7 flex flex-col gap-6">
        
        {/* Health Overview Card */}
        <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-6">
          <div className="flex justify-between items-start mb-6">
            <h2 className="text-lg font-bold text-nexus-textNavy flex items-center gap-2">
              <Activity className="w-5 h-5 text-nexus-blue" />
              Health Overview
            </h2>
            <span className="px-3 py-1 bg-green-100 text-green-700 text-xs font-bold rounded-full">
              Low Risk
            </span>
          </div>

          <div className="flex flex-col sm:flex-row gap-8 items-center mb-2">
            {/* Placeholder Circular Gauge */}
            <div className="w-32 h-32 rounded-full border-[8px] border-nexus-softBlue flex flex-col items-center justify-center relative shadow-inner">
              <svg className="absolute inset-0 w-full h-full transform -rotate-90">
                <circle cx="64" cy="64" r="56" fill="transparent" stroke="#2563eb" strokeWidth="8" strokeDasharray="351" strokeDashoffset="28" className="text-nexus-blue rounded-full" strokeLinecap="round"></circle>
              </svg>
              <span className="text-3xl font-bold text-nexus-textNavy leading-none">92</span>
              <span className="text-xs text-nexus-textSlate font-semibold">/100</span>
              <span className="text-xs font-bold text-nexus-blue mt-1 bg-nexus-softBlue px-2 py-0.5 rounded-full">Excellent</span>
            </div>

            {/* Health Timeline Line Chart (SVG Placeholder) */}
            <div className="flex-1 w-full">
              <h3 className="text-sm font-semibold text-nexus-textSlate mb-2">Health Timeline (6 Mos)</h3>
              <div className="h-28 w-full rounded-lg relative overflow-hidden flex items-end">
                <svg viewBox="0 0 100 40" className="w-full h-full text-nexus-blue stroke-current" preserveAspectRatio="none">
                  {/* Subtle Grid Lines */}
                  <line x1="0" y1="10" x2="100" y2="10" stroke="#f1f5f9" strokeWidth="0.5" />
                  <line x1="0" y1="20" x2="100" y2="20" stroke="#f1f5f9" strokeWidth="0.5" />
                  <line x1="0" y1="30" x2="100" y2="30" stroke="#f1f5f9" strokeWidth="0.5" />
                  
                  {/* Line Chart */}
                  <path d="M0,30 C20,30 30,15 50,20 C70,25 80,5 100,10" fill="none" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
                  {/* Gradient Fill */}
                  <path d="M0,30 C20,30 30,15 50,20 C70,25 80,5 100,10 L100,40 L0,40 Z" fill="currentColor" className="opacity-10" />
                  
                  {/* Data Points */}
                  <circle cx="50" cy="20" r="1.5" fill="white" stroke="#2563eb" strokeWidth="1" />
                  <circle cx="100" cy="10" r="2" fill="white" stroke="#2563eb" strokeWidth="1.5" />
                </svg>
              </div>
            </div>
          </div>
        </div>

        {/* Nutrition & Lifestyle Intelligence Card */}
        <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-6">
          <h2 className="text-lg font-bold text-nexus-textNavy mb-5">Nutrition & Lifestyle Intelligence</h2>
          
          {/* Warning Banner */}
          <div className="bg-amber-50 border border-amber-200 rounded-lg p-4 mb-6 flex items-start gap-3 transition-colors hover:bg-amber-100/50">
            <AlertTriangle className="w-5 h-5 text-amber-600 mt-0.5 shrink-0" />
            <div>
              <p className="text-sm font-bold text-amber-900">Vitamin D Deficiency detected in last report.</p>
              <div className="flex flex-wrap gap-2 mt-3">
                <span className="px-3 py-1 bg-white border border-amber-200 text-amber-800 text-xs rounded-full shadow-sm font-semibold hover:bg-amber-50 cursor-pointer transition-colors">Increase sunlight</span>
                <span className="px-3 py-1 bg-white border border-amber-200 text-amber-800 text-xs rounded-full shadow-sm font-semibold hover:bg-amber-50 cursor-pointer transition-colors">Add Magnesium</span>
              </div>
            </div>
          </div>

          {/* Macro Trackers */}
          <div className="grid grid-cols-2 gap-4">
            <div className="p-4 bg-nexus-bg rounded-xl border border-nexus-border hover:shadow-md transition-shadow cursor-pointer">
              <div className="flex justify-between items-center mb-3">
                <div className="flex items-center gap-2">
                  <div className="bg-indigo-100 p-1.5 rounded-md">
                    <Moon className="w-4 h-4 text-indigo-600" />
                  </div>
                  <span className="text-sm font-bold text-nexus-textNavy">Sleep</span>
                </div>
                <span className="text-xs font-bold text-nexus-textNavy bg-white px-2 py-1 rounded-md shadow-sm">6.5 hr</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-indigo-500 h-2 rounded-full" style={{ width: '70%' }}></div>
              </div>
            </div>
            
            <div className="p-4 bg-nexus-bg rounded-xl border border-nexus-border hover:shadow-md transition-shadow cursor-pointer">
              <div className="flex justify-between items-center mb-3">
                <div className="flex items-center gap-2">
                  <div className="bg-cyan-100 p-1.5 rounded-md">
                    <Droplets className="w-4 h-4 text-cyan-600" />
                  </div>
                  <span className="text-sm font-bold text-nexus-textNavy">Hydration</span>
                </div>
                <span className="text-xs font-bold text-nexus-textNavy bg-white px-2 py-1 rounded-md shadow-sm">1.2 L</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-cyan-500 h-2 rounded-full" style={{ width: '45%' }}></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* RIGHT COLUMN (40% Width -> 5/12 cols in Tailwind) */}
      <div className="lg:col-span-5 flex flex-col gap-6">
        
        {/* AI Prediction Engine Card */}
        <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-6 relative overflow-hidden group">
          <div className="absolute top-0 right-0 w-32 h-32 bg-amber-100 rounded-full filter blur-3xl opacity-60 -mr-10 -mt-10 group-hover:scale-110 transition-transform duration-700"></div>
          
          <h2 className="text-lg font-bold text-nexus-textNavy mb-5 flex items-center gap-2 relative z-10">
            <div className="bg-amber-100 p-1.5 rounded-lg">
              <TrendingUp className="w-5 h-5 text-amber-600" />
            </div>
            AI Health Forecast
          </h2>
          
          <div className="bg-gradient-to-br from-amber-50 to-white border border-amber-100 rounded-xl p-5 relative z-10 shadow-inner">
            <p className="text-sm text-nexus-textNavy leading-relaxed">
              Based on previous symptoms <span className="font-bold text-amber-900 bg-amber-100/50 px-1 rounded">(Fatigue)</span> and current lifestyle data, there is an <span className="font-bold text-amber-700 bg-amber-100 px-1.5 py-0.5 rounded-md inline-block mt-1">82% probability</span> of recurring Vitamin D deficiency.
            </p>
          </div>
        </div>

        {/* Upcoming Appointments Snapshot */}
        <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-6 hover:border-nexus-blue/30 transition-colors">
          <div className="flex items-center justify-between mb-5">
            <h2 className="text-lg font-bold text-nexus-textNavy flex items-center gap-2">
              <div className="bg-nexus-softBlue p-1.5 rounded-lg">
                <Calendar className="w-5 h-5 text-nexus-blue" />
              </div>
              Upcoming Visit
            </h2>
            <button className="text-xs font-bold text-nexus-blue hover:underline">View All</button>
          </div>
          
          <div className="flex items-center gap-4 p-4 border border-nexus-border rounded-xl bg-nexus-bg cursor-pointer hover:bg-white hover:shadow-sm transition-all group">
            <div className="w-14 h-14 rounded-full bg-gradient-to-br from-indigo-100 to-nexus-softBlue text-indigo-700 flex items-center justify-center font-bold text-xl border-2 border-white shadow-sm group-hover:scale-105 transition-transform">
              DS
            </div>
            <div className="flex-1">
              <h3 className="font-bold text-nexus-textNavy text-base group-hover:text-nexus-blue transition-colors">Dr. Sharma</h3>
              <p className="text-sm font-medium text-nexus-textSlate">Cardiologist</p>
              <div className="flex items-center gap-1.5 mt-2 text-nexus-blue text-xs font-bold bg-nexus-softBlue w-fit px-2 py-1 rounded-md">
                <Calendar className="w-3.5 h-3.5" />
                Today, 4:30 PM
              </div>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
};

export default Dashboard;
