import React from 'react';
import { Phone, Navigation, MapPin, Users, X, AlertTriangle, PhoneCall } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const EmergencyModal = ({ isOpen, onClose }) => {
  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 sm:p-6">
          {/* Dark Red Glassmorphism Backdrop */}
          <motion.div 
            initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
            className="absolute inset-0 bg-red-950/80 backdrop-blur-md"
            onClick={onClose}
          />

          {/* Modal Card */}
          <motion.div 
            initial={{ scale: 0.9, opacity: 0, y: 20 }} 
            animate={{ scale: 1, opacity: 1, y: 0 }} 
            exit={{ scale: 0.9, opacity: 0 }} 
            transition={{ type: "spring", damping: 25, stiffness: 300 }}
            className="bg-white w-full max-w-4xl rounded-2xl shadow-2xl relative z-10 overflow-hidden flex flex-col max-h-[95vh] border-2 border-red-500/50"
          >
        
        {/* Header */}
        <div className="bg-red-600 text-white p-5 flex items-center justify-between border-b-4 border-red-800">
          <div className="flex items-center gap-3">
            <AlertTriangle className="w-8 h-8 animate-pulse text-yellow-300" />
            <h2 className="text-xl md:text-2xl font-black tracking-tight uppercase">
              🚨 HIGH RISK DETECTED <span className="hidden md:inline">- Immediate Medical Attention Recommended</span>
            </h2>
          </div>
          <button 
            onClick={onClose}
            className="text-white hover:bg-red-700 p-2 rounded-lg transition-colors"
          >
            <X className="w-6 h-6" />
          </button>
        </div>

        <div className="p-6 overflow-y-auto flex-1 flex flex-col gap-8 bg-gray-50/50">
          
          {/* Quick Actions Row */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <motion.button whileTap={{ scale: 0.96 }} className="flex flex-col items-center justify-center gap-3 bg-red-50 hover:bg-red-100 border-2 border-red-200 text-red-700 p-5 rounded-xl transition-all shadow-[0_0_15px_rgba(239,68,68,0.5)] hover:shadow-[0_0_25px_rgba(239,68,68,0.6)] animate-[pulse_2s_ease-in-out_infinite]">
              <Phone className="w-8 h-8" />
              <span className="font-bold text-sm">Call Ambulance</span>
            </motion.button>
            <motion.button whileTap={{ scale: 0.96 }} className="flex flex-col items-center justify-center gap-3 bg-blue-50 hover:bg-blue-100 border-2 border-blue-200 text-blue-700 p-5 rounded-xl transition-all shadow-sm hover:shadow-md">
              <MapPin className="w-8 h-8" />
              <span className="font-bold text-sm">Nearest Hospitals</span>
            </motion.button>
            <motion.button whileTap={{ scale: 0.96 }} className="flex flex-col items-center justify-center gap-3 bg-green-50 hover:bg-green-100 border-2 border-green-200 text-green-700 p-5 rounded-xl transition-all shadow-sm hover:shadow-md">
              <Navigation className="w-8 h-8" />
              <span className="font-bold text-sm">Share Location</span>
            </motion.button>
            <motion.button whileTap={{ scale: 0.96 }} className="flex flex-col items-center justify-center gap-3 bg-purple-50 hover:bg-purple-100 border-2 border-purple-200 text-purple-700 p-5 rounded-xl transition-all shadow-sm hover:shadow-md">
              <Users className="w-8 h-8" />
              <span className="font-bold text-sm text-center leading-tight">Notify Family</span>
            </motion.button>
          </div>

          {/* Active Intervention Section */}
          <div className="flex flex-col md:flex-row gap-6">
            
            {/* Map Placeholder */}
            <div className="flex-1 bg-gray-200 rounded-2xl border-2 border-gray-300 overflow-hidden relative min-h-[300px] flex items-center justify-center shadow-inner">
              {/* Simulated Map Grid */}
              <div className="absolute inset-0 bg-[linear-gradient(to_right,#80808012_1px,transparent_1px),linear-gradient(to_bottom,#80808012_1px,transparent_1px)] bg-[size:24px_24px]"></div>
              
              <div className="text-center z-10 flex flex-col items-center bg-white/80 p-4 rounded-xl shadow-sm backdrop-blur-sm border border-white">
                <MapPin className="w-10 h-10 text-gray-500 mb-2" />
                <p className="font-bold text-gray-800 text-lg uppercase tracking-wide">Live Location & Routing</p>
                <p className="text-xs font-bold text-green-600 uppercase tracking-widest mt-1">GPS Signal Acquired</p>
              </div>
              
              {/* Fake route line and markers */}
              <svg className="absolute inset-0 w-full h-full pointer-events-none" preserveAspectRatio="none">
                 <path d="M50,250 C150,230 200,80 350,120" fill="none" stroke="#3b82f6" strokeWidth="6" strokeDasharray="12 6" className="animate-[dash_1s_linear_infinite]" />
                 <circle cx="50" cy="250" r="8" fill="#22c55e" className="animate-pulse" />
                 <circle cx="350" cy="120" r="10" fill="#ef4444" className="animate-bounce" />
              </svg>
            </div>

            {/* Nearest Hospitals */}
            <div className="w-full md:w-[320px] shrink-0 flex flex-col gap-4">
              <h3 className="font-bold text-gray-900 text-lg flex items-center gap-2">
                <div className="bg-red-100 p-1.5 rounded-lg">
                  <MapPin className="w-5 h-5 text-red-600" />
                </div>
                Nearest Facilities
              </h3>
              
              <div className="flex flex-col gap-3">
                <div className="bg-white border-2 border-red-200 p-4 rounded-xl shadow-sm hover:border-red-400 transition-colors">
                  <div className="flex justify-between items-start mb-3">
                    <div>
                      <h4 className="font-bold text-gray-900 text-base">City Care Hospital</h4>
                      <p className="text-xs font-bold text-red-600 mt-1 bg-red-50 px-2 py-0.5 rounded uppercase tracking-wider inline-block">Cardiac ER Available</p>
                    </div>
                    <span className="bg-gray-100 text-gray-800 border border-gray-200 px-2 py-1 rounded-md text-xs font-bold">1.2 km</span>
                  </div>
                  <button className="w-full bg-nexus-blue hover:bg-blue-700 text-white text-sm font-bold py-2.5 rounded-lg transition-colors flex items-center justify-center gap-2 shadow-sm">
                    <Navigation className="w-4 h-4" /> Navigate Now
                  </button>
                </div>

                <div className="bg-white border-2 border-gray-200 p-4 rounded-xl shadow-sm hover:border-gray-300 transition-colors opacity-80">
                  <div className="flex justify-between items-start mb-3">
                    <div>
                      <h4 className="font-bold text-gray-900 text-base">Metro Gen Hospital</h4>
                      <p className="text-xs font-bold text-gray-500 mt-1 uppercase tracking-wider">General ER Only</p>
                    </div>
                    <span className="bg-gray-100 text-gray-800 border border-gray-200 px-2 py-1 rounded-md text-xs font-bold">2.8 km</span>
                  </div>
                  <button className="w-full bg-gray-100 hover:bg-gray-200 text-gray-800 text-sm font-bold py-2.5 rounded-lg transition-colors flex items-center justify-center gap-2">
                    <Navigation className="w-4 h-4 text-gray-500" /> Alternate Route
                  </button>
                </div>
              </div>
            </div>

          </div>
        </div>

        {/* Sticky Bottom Bar */}
        <div className="bg-red-600 text-white p-5 flex items-center justify-center gap-4 border-t-4 border-red-800">
          <PhoneCall className="w-8 h-8 animate-pulse text-yellow-300" />
          <p className="font-black text-xl md:text-2xl tracking-wide uppercase flex items-center gap-3">
            National Emergency Helpline: 
            <span className="text-yellow-300 text-3xl md:text-4xl">108</span>
          </p>
        </div>

      </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
};

export default EmergencyModal;
