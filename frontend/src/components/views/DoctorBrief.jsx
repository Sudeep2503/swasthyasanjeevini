import React from 'react';
import { Download, User, Activity, AlertCircle, Droplet } from 'lucide-react';

const DoctorBrief = () => {
  return (
    <div className="bg-gray-100 min-h-full rounded-xl p-4 md:p-8 animate-in fade-in duration-500 flex justify-center">
      
      {/* Document Container */}
      <div className="bg-white max-w-4xl w-full shadow-lg border border-gray-200 relative">
        
        {/* Document Header */}
        <div className="border-b-[3px] border-gray-900 p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-gray-50">
          <div>
            <h1 className="font-sans font-black text-2xl text-gray-900 tracking-tight uppercase">AI Doctor Brief</h1>
            <p className="font-sans font-bold text-gray-500 text-xs tracking-[0.2em] uppercase mt-1">Pre-Consultation Summary</p>
          </div>
          <button className="flex items-center gap-2 bg-white border-2 border-gray-300 hover:bg-gray-100 text-gray-800 px-4 py-2 text-sm font-bold shadow-sm transition-colors print:hidden">
            <Download className="w-4 h-4" />
            Download PDF
          </button>
        </div>

        <div className="p-6 md:p-10 flex flex-col gap-10">
          
          {/* Patient Demographics & Vitals */}
          <section className="border-2 border-gray-300">
            <div className="bg-gray-100 border-b-2 border-gray-300 px-4 py-2.5 font-sans font-bold text-gray-900 text-xs tracking-widest uppercase flex items-center gap-2">
              <User className="w-4 h-4" /> Patient Demographics
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 divide-y md:divide-y-0 md:divide-x-2 divide-gray-300">
              <div className="p-4">
                <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-1.5">Name</p>
                <p className="font-mono text-sm text-gray-900 font-bold">SUDEEP M.</p>
              </div>
              <div className="p-4">
                <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-1.5">Age / Gender</p>
                <p className="font-mono text-sm text-gray-900 font-bold">32 YRS / MALE</p>
              </div>
              <div className="p-4">
                <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-1.5">Blood Group</p>
                <p className="font-mono text-sm text-gray-900 font-bold flex items-center gap-1.5">
                  <Droplet className="w-3.5 h-3.5 text-red-600 fill-current" /> O+ POSITIVE
                </p>
              </div>
              <div className="p-4">
                <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-1.5">Contact</p>
                <p className="font-mono text-sm text-gray-900 font-bold">+91-9876543210</p>
              </div>
            </div>
            <div className="border-t-2 border-gray-300 p-4 bg-gray-50">
              <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-1.5">Current Medications</p>
              <p className="font-mono text-sm text-gray-900 font-bold">Atorvastatin 10mg (OD), Vitamin D3 (60k IU weekly), Multivitamins</p>
            </div>
          </section>

          {/* SBAR Core Layout */}
          <div className="flex flex-col gap-8">
            
            {/* [S] Situation */}
            <section>
              <div className="flex items-center gap-4 mb-4 border-b-[3px] border-gray-200 pb-2">
                <div className="w-10 h-10 bg-gray-900 text-white font-black font-sans text-xl flex items-center justify-center shrink-0">S</div>
                <h2 className="font-sans font-black text-xl text-gray-900 uppercase tracking-tight">Situation <span className="font-bold text-gray-400 text-sm ml-2 tracking-normal">(Primary Symptoms)</span></h2>
              </div>
              <ul className="list-disc list-outside ml-6 font-mono text-[13px] leading-relaxed text-gray-900 space-y-2 font-medium">
                <li>Sharp, intermittent chest pain localized to the left side.</li>
                <li>Mild shortness of breath following moderate physical exertion.</li>
                <li>Duration of onset: Last 48 hours.</li>
                <li>Aggravating factors: Deep inspiration and sudden movements.</li>
              </ul>
            </section>

            {/* [B] Background */}
            <section>
              <div className="flex items-center gap-4 mb-4 border-b-[3px] border-gray-200 pb-2">
                <div className="w-10 h-10 bg-gray-900 text-white font-black font-sans text-xl flex items-center justify-center shrink-0">B</div>
                <h2 className="font-sans font-black text-xl text-gray-900 uppercase tracking-tight">Background <span className="font-bold text-gray-400 text-sm ml-2 tracking-normal">(Medical History)</span></h2>
              </div>
              <p className="font-mono text-[13px] leading-relaxed text-gray-900 pl-4 border-l-4 border-gray-300 font-medium whitespace-pre-line">
                - No major prior surgical history reported.
                - Known history of mild Hypertension (High BP) - currently controlled on medication.
                - Family History: Father suffered from Ischemic Heart Disease at age 55.
                - Recent routine blood work (3 months ago): Severe Vitamin D Deficiency noted.
              </p>
            </section>

            {/* [A] Assessment */}
            <section>
              <div className="flex items-center gap-4 mb-4 border-b-[3px] border-gray-200 pb-2">
                <div className="w-10 h-10 bg-gray-900 text-white font-black font-sans text-xl flex items-center justify-center shrink-0">A</div>
                <h2 className="font-sans font-black text-xl text-gray-900 uppercase tracking-tight">Assessment <span className="font-bold text-gray-400 text-sm ml-2 tracking-normal">(AI Analysis & Risk)</span></h2>
              </div>
              
              <div className="grid grid-cols-1 md:grid-cols-3 gap-5 pl-1">
                <div className="bg-white border-2 border-orange-300 p-4 shadow-sm relative overflow-hidden">
                  <div className="absolute -right-4 -bottom-4 opacity-10">
                    <AlertCircle className="w-24 h-24 text-orange-500" />
                  </div>
                  <p className="text-[10px] font-bold text-orange-800 uppercase tracking-widest font-sans mb-2">Triage Risk Level</p>
                  <p className="font-mono text-xl text-orange-600 font-black uppercase tracking-wider flex items-center gap-2">
                    <AlertCircle className="w-5 h-5 stroke-[3]" /> MEDIUM
                  </p>
                </div>
                
                <div className="bg-gray-50 border-2 border-gray-200 p-4 shadow-sm">
                  <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-2">AI Confidence</p>
                  <p className="font-mono text-xl text-gray-900 font-black">91%</p>
                </div>
                
                <div className="bg-gray-50 border-2 border-gray-200 p-4 md:col-span-3 shadow-sm">
                  <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-3">Differential Diagnosis (Ranked)</p>
                  <ol className="list-decimal list-outside ml-5 font-mono text-[13px] text-gray-900 space-y-1.5 font-bold">
                    <li className="text-gray-900">Angina Pectoris <span className="text-xs text-gray-500 font-normal ml-2">(To rule out)</span></li>
                    <li className="text-gray-700">Gastroesophageal Reflux Disease (GERD)</li>
                    <li className="text-gray-700">Costochondritis</li>
                  </ol>
                </div>
              </div>
            </section>

            {/* [R] Recommendation */}
            <section>
              <div className="flex items-center gap-4 mb-4 border-b-[3px] border-gray-200 pb-2">
                <div className="w-10 h-10 bg-gray-900 text-white font-black font-sans text-xl flex items-center justify-center shrink-0">R</div>
                <h2 className="font-sans font-black text-xl text-gray-900 uppercase tracking-tight">Recommendation <span className="font-bold text-gray-400 text-sm ml-2 tracking-normal">(Suggested Plan)</span></h2>
              </div>
              
              <div className="pl-1 flex flex-col gap-4">
                <div className="font-mono text-[13px] text-gray-900 font-bold bg-blue-50/50 border-2 border-blue-200 p-4 flex items-start gap-3">
                  <Activity className="w-5 h-5 text-blue-600 shrink-0 mt-0.5 stroke-[2.5]" />
                  <p className="leading-relaxed uppercase tracking-wide">Immediate cardiology consultation recommended to rule out acute coronary syndrome prior to assuming GI origin.</p>
                </div>
                
                <div className="p-4 border-2 border-gray-300 border-dashed bg-white">
                  <p className="text-[10px] font-bold text-gray-500 uppercase tracking-widest font-sans mb-3">Suggested Preliminary Tests</p>
                  <div className="flex flex-wrap gap-2.5 font-mono text-[11px] font-bold uppercase">
                    <span className="bg-gray-100 text-gray-900 px-3 py-1.5 border border-gray-300">12-Lead ECG</span>
                    <span className="bg-gray-100 text-gray-900 px-3 py-1.5 border border-gray-300">Treadmill Test (TMT)</span>
                    <span className="bg-gray-100 text-gray-900 px-3 py-1.5 border border-gray-300">Chest X-Ray (PA View)</span>
                    <span className="bg-gray-100 text-gray-900 px-3 py-1.5 border border-gray-300">Troponin-I (STAT)</span>
                  </div>
                </div>
              </div>
            </section>

          </div>

          {/* Document Footer */}
          <div className="mt-8 pt-4 border-t-2 border-gray-200 flex justify-between items-center opacity-70">
            <p className="font-mono text-[10px] font-bold text-gray-500 uppercase tracking-widest">System: NexusHealth AI • ID: NX-8492-B</p>
            <p className="font-mono text-[10px] font-bold text-gray-500 uppercase tracking-widest">Page 1 of 1</p>
          </div>

        </div>
      </div>
    </div>
  );
};

export default DoctorBrief;
