import React, { useState } from 'react';
import { Zap, Star, MapPin, Flame, Calendar, ChevronRight, Search } from 'lucide-react';
import { motion } from 'framer-motion';

const doctors = [
  {
    id: 1,
    name: 'Dr. Vivek Sharma',
    specialty: 'Cardiologist',
    experience: '15+ Years',
    rating: 4.9,
    distance: '2.1 km',
    avatar: 'VS',
    isTopPick: true,
    smartSlot: {
      time: '11:30 AM Today',
      reason: 'Slot opened due to cancellation.'
    }
  },
  {
    id: 2,
    name: 'Dr. Anita Desai',
    specialty: 'Cardiologist',
    experience: '12+ Years',
    rating: 4.8,
    distance: '3.4 km',
    avatar: 'AD',
    isTopPick: false,
  },
  {
    id: 3,
    name: 'Dr. Rohan Gupta',
    specialty: 'Cardiologist',
    experience: '8+ Years',
    rating: 4.7,
    distance: '5.0 km',
    avatar: 'RG',
    isTopPick: false,
  }
];

const SmartBooking = () => {
  const [selectedDate, setSelectedDate] = useState('Tomorrow');

  return (
    <div className="flex flex-col gap-6 animate-in fade-in slide-in-from-bottom-2 duration-500 pb-10">
      
      {/* Top Alert Banner */}
      <div className="bg-gradient-to-r from-nexus-blue to-indigo-600 rounded-xl p-4 flex items-center gap-4 text-white shadow-md">
        <div className="bg-white/20 p-2.5 rounded-lg shrink-0">
          <Zap className="w-6 h-6 text-yellow-300" fill="currentColor" />
        </div>
        <div>
          <h2 className="font-bold text-lg flex items-center gap-2">
            AI Optimization Active
          </h2>
          <p className="text-sm text-blue-100 font-medium mt-0.5">
            Routing based on <span className="text-white font-bold bg-white/10 px-1.5 py-0.5 rounded">High Urgency</span> and <span className="text-white font-bold bg-white/10 px-1.5 py-0.5 rounded">Proximity</span>.
          </p>
        </div>
      </div>

      <div className="flex flex-col lg:flex-row gap-6 items-start">
        
        {/* Main Content Area - Doctors Grid */}
        <div className="flex-1 flex flex-col gap-5 w-full">
          <div className="flex items-center justify-between mb-1">
            <h3 className="font-bold text-nexus-textNavy text-lg">Recommended Specialists</h3>
            <div className="relative hidden sm:block">
              <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
              <input type="text" placeholder="Filter by name..." className="pl-9 pr-4 py-2 text-sm border border-nexus-border rounded-lg bg-white focus:ring-2 focus:ring-nexus-blue/50 outline-none shadow-sm transition-all" />
            </div>
          </div>
          
          <motion.div 
            variants={{ show: { transition: { staggerChildren: 0.08 } } }}
            initial="hidden" animate="show"
            className="grid grid-cols-1 gap-5"
          >
            {doctors.map((doctor) => (
              <motion.div 
                key={doctor.id} 
                variants={{ hidden: { opacity: 0, y: 15 }, show: { opacity: 1, y: 0 } }}
                whileHover={{ y: -4, scale: 1.01 }}
                className={`bg-white rounded-xl border ${doctor.isTopPick ? 'border-nexus-blue shadow-[0_4px_20px_-4px_rgba(37,99,235,0.15)] relative overflow-hidden hover:shadow-[0_8px_30px_-4px_rgba(37,99,235,0.25)]' : 'border-nexus-border shadow-sm hover:shadow-md hover:border-nexus-blue/50'} p-6 transition-all duration-300`}
              >
                {/* Top Pick Highlight Border */}
                {doctor.isTopPick && (
                  <div className="absolute top-0 left-0 w-1.5 h-full bg-nexus-blue"></div>
                )}
                
                <div className="flex flex-col sm:flex-row gap-6">
                  {/* Doctor Info */}
                  <div className="flex gap-5 flex-1">
                    <div className={`w-16 h-16 rounded-full flex items-center justify-center font-bold text-xl shrink-0 shadow-sm border-2 border-white ${doctor.isTopPick ? 'bg-gradient-to-br from-nexus-blue to-indigo-600 text-white' : 'bg-indigo-50 text-indigo-700'}`}>
                      {doctor.avatar}
                    </div>
                    <div>
                      <div className="flex items-center gap-2 mb-1">
                        <h4 className="font-bold text-nexus-textNavy text-lg">{doctor.name}</h4>
                        {doctor.isTopPick && <span className="bg-blue-100/80 text-nexus-blue text-[10px] font-bold px-2 py-0.5 rounded-md uppercase tracking-wider border border-blue-200">Top Match</span>}
                      </div>
                      <p className="text-sm font-medium text-nexus-textSlate mb-3">{doctor.specialty} &nbsp;•&nbsp; {doctor.experience}</p>
                      
                      <div className="flex items-center gap-4 text-xs font-bold text-gray-700">
                        <div className="flex items-center gap-1.5 bg-amber-50 text-amber-700 px-2 py-1 rounded-md border border-amber-100">
                          <Star className="w-3.5 h-3.5" fill="currentColor" />
                          {doctor.rating}
                        </div>
                        <div className="flex items-center gap-1.5 text-nexus-textSlate bg-nexus-bg px-2 py-1 rounded-md border border-nexus-border">
                          <MapPin className="w-3.5 h-3.5" />
                          {doctor.distance} away
                        </div>
                      </div>
                    </div>
                  </div>

                  {/* Smart Slot or Standard Action */}
                  <div className="w-full sm:w-72 shrink-0">
                    {doctor.isTopPick && doctor.smartSlot ? (
                      <div className="bg-orange-50 border border-orange-200 rounded-xl p-4 shadow-sm relative overflow-visible">
                        <div className="absolute -top-3 -right-2 bg-red-500 text-white text-[10px] font-black uppercase px-2 py-1 rounded-full shadow-sm flex items-center gap-1 animate-pulse">
                          <Flame className="w-3 h-3" />
                          Hot
                        </div>
                        <h5 className="font-bold text-orange-800 text-sm flex items-center gap-1.5 mb-2.5">
                          <Zap className="w-4 h-4 text-orange-500" fill="currentColor" />
                          AI Found Earlier Slot for You
                        </h5>
                        <div className="bg-white rounded-lg p-3 border border-orange-100 mb-3 shadow-inner">
                          <p className="font-black text-orange-600 text-base flex items-center gap-2 mb-1">
                             <Calendar className="w-4 h-4" />
                             {doctor.smartSlot.time}
                          </p>
                          <p className="text-xs font-semibold text-nexus-textSlate">{doctor.smartSlot.reason}</p>
                        </div>
                        <motion.button whileTap={{ scale: 0.96 }} className="w-full bg-orange-600 hover:bg-orange-700 text-white font-bold py-2.5 rounded-lg text-sm transition-all shadow-md">
                          Book This Slot Immediately
                        </motion.button>
                      </div>
                    ) : (
                      <div className="flex flex-col h-full justify-center gap-3">
                        <motion.button whileTap={{ scale: 0.96 }} className="w-full bg-nexus-softBlue text-nexus-blue hover:bg-blue-100 font-bold py-2.5 rounded-lg text-sm transition-colors border border-blue-200">
                          View Profile
                        </motion.button>
                        <motion.button whileTap={{ scale: 0.96 }} className="w-full bg-white text-nexus-textNavy border border-nexus-border hover:bg-gray-50 font-bold py-2.5 rounded-lg text-sm transition-colors shadow-sm">
                          Check Availability
                        </motion.button>
                      </div>
                    )}
                  </div>
                </div>
              </motion.div>
            ))}
          </motion.div>
        </div>

        {/* Right Sidebar - Standard Booking */}
        <div className="w-full lg:w-[320px] shrink-0 sticky top-6">
          <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-6">
            <h3 className="font-bold text-nexus-textNavy text-lg mb-4 flex items-center gap-2">
              <div className="bg-nexus-softBlue p-1.5 rounded-lg">
                <Calendar className="w-5 h-5 text-nexus-blue" />
              </div>
              Standard Booking
            </h3>
            <p className="text-sm text-nexus-textSlate mb-6 leading-relaxed">Select a preferred date and time to see standard availability across all doctors.</p>
            
            {/* Date Selection */}
            <div className="mb-6">
              <label className="text-xs font-bold text-nexus-textSlate uppercase tracking-wider mb-3 block">Select Date</label>
              <div className="grid grid-cols-2 gap-2.5">
                {['Today', 'Tomorrow', 'Oct 12', 'Oct 13'].map(date => (
                  <button 
                    key={date}
                    onClick={() => setSelectedDate(date)}
                    className={`py-2 text-sm font-bold rounded-lg border transition-all ${
                      selectedDate === date 
                        ? 'bg-nexus-blue text-white border-nexus-blue shadow-md' 
                        : 'bg-white text-nexus-textNavy border-nexus-border hover:border-gray-300 hover:bg-gray-50'
                    }`}
                  >
                    {date}
                  </button>
                ))}
              </div>
            </div>

            {/* Time Preferences */}
            <div className="mb-6">
              <label className="text-xs font-bold text-nexus-textSlate uppercase tracking-wider mb-3 block">Time Preference</label>
              <div className="flex flex-col gap-2.5">
                <label className="flex items-center gap-3 p-3.5 border border-nexus-border rounded-xl cursor-pointer hover:bg-nexus-bg transition-colors">
                  <input type="radio" name="time" className="w-4 h-4 text-nexus-blue focus:ring-nexus-blue/50 border-gray-300" defaultChecked />
                  <span className="text-sm font-bold text-nexus-textNavy">Morning (9 AM - 12 PM)</span>
                </label>
                <label className="flex items-center gap-3 p-3.5 border border-nexus-border rounded-xl cursor-pointer hover:bg-nexus-bg transition-colors">
                  <input type="radio" name="time" className="w-4 h-4 text-nexus-blue focus:ring-nexus-blue/50 border-gray-300" />
                  <span className="text-sm font-bold text-nexus-textNavy">Afternoon (12 PM - 4 PM)</span>
                </label>
                <label className="flex items-center gap-3 p-3.5 border border-nexus-border rounded-xl cursor-pointer hover:bg-nexus-bg transition-colors">
                  <input type="radio" name="time" className="w-4 h-4 text-nexus-blue focus:ring-nexus-blue/50 border-gray-300" />
                  <span className="text-sm font-bold text-nexus-textNavy">Evening (4 PM - 8 PM)</span>
                </label>
              </div>
            </div>

            <motion.button whileTap={{ scale: 0.96 }} className="w-full bg-nexus-blue text-white py-3.5 rounded-xl font-bold text-sm hover:bg-blue-700 transition-all shadow-md flex items-center justify-center gap-2">
              Find Available Slots
              <ChevronRight className="w-4 h-4" />
            </motion.button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SmartBooking;
