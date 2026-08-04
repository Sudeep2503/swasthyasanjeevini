import React from 'react';
import { LayoutDashboard, Stethoscope, CalendarCheck, FileText, BrainCircuit } from 'lucide-react';
import { motion } from 'framer-motion';

const navItems = [
  { name: 'Dashboard', icon: LayoutDashboard },
  { name: 'Symptom Analysis', icon: Stethoscope },
  { name: 'Smart Booking', icon: CalendarCheck },
  { name: 'Doctor Brief (SBAR)', icon: FileText },
  { name: 'Health Memory (Twin)', icon: BrainCircuit },
];

const Sidebar = ({ activeView, setActiveView }) => {
  return (
    <aside className="w-64 bg-white border-r border-nexus-border flex flex-col justify-between py-6">
      <nav className="flex-col gap-2 px-4 flex relative">
        {navItems.map((item) => {
          const Icon = item.icon;
          const isActive = activeView === item.name;
          
          return (
            <button
              key={item.name}
              onClick={() => setActiveView(item.name)}
              className={`relative flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-colors w-full text-left
                ${isActive 
                  ? 'text-nexus-blue' 
                  : 'text-nexus-textSlate hover:text-nexus-textNavy'
                }
              `}
            >
              {isActive && (
                <motion.div
                  layoutId="activeTabIndicator"
                  className="absolute inset-0 bg-nexus-softBlue shadow-sm rounded-lg"
                  transition={{ type: "spring", stiffness: 300, damping: 30 }}
                />
              )}
              <Icon className={`w-5 h-5 relative z-10 transition-colors ${isActive ? 'text-nexus-blue' : 'text-nexus-textSlate'}`} />
              <span className="relative z-10">{item.name}</span>
            </button>
          );
        })}
      </nav>
    </aside>
  );
};

export default Sidebar;
