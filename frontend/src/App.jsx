import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import Header from './components/Header';
import Sidebar from './components/Sidebar';
import DashboardView from './components/DashboardView';
import SymptomAnalysis from './components/views/SymptomAnalysis';
import SmartBooking from './components/views/SmartBooking';
import DoctorBrief from './components/views/DoctorBrief';
import EmergencyModal from './components/EmergencyModal';
import SupportDrawer from './components/SupportDrawer';

function App() {
  const [activeView, setActiveView] = useState('Dashboard');
  const [isEmergencyModalOpen, setIsEmergencyModalOpen] = useState(false);

  return (
    <div className="flex flex-col h-screen overflow-hidden bg-nexus-bg relative">
      <Header onEmergencyClick={() => setIsEmergencyModalOpen(true)} />
      <div className="flex flex-1 overflow-hidden">
        <Sidebar activeView={activeView} setActiveView={setActiveView} />
        <main className="flex-1 overflow-y-auto p-6 relative">
          {/* Dynamic Content Area */}
          <AnimatePresence mode="wait">
            <motion.div
              key={activeView}
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -12 }}
              transition={{ duration: 0.25, ease: "easeOut" }}
              className="h-full"
            >
              {(activeView === 'Dashboard' || activeView === 'Health Memory (Twin)') && <DashboardView />}
              {activeView === 'Symptom Analysis' && <SymptomAnalysis setActiveView={setActiveView} />}
              {activeView === 'Smart Booking' && <SmartBooking />}
              {activeView === 'Doctor Brief (SBAR)' && <DoctorBrief />}
              
              {activeView !== 'Dashboard' && activeView !== 'Health Memory (Twin)' && activeView !== 'Symptom Analysis' && activeView !== 'Smart Booking' && activeView !== 'Doctor Brief (SBAR)' && (
                <div className="bg-white rounded-xl border border-nexus-border shadow-sm p-8 min-h-[calc(100vh-8rem)]">
                  <h1 className="text-2xl font-bold text-nexus-textNavy mb-4">{activeView}</h1>
                  <p className="text-nexus-textSlate">
                    This is the dynamic content area for the {activeView} view. Components will be injected here.
                  </p>
                </div>
              )}
            </motion.div>
          </AnimatePresence>
        </main>
      </div>

      {/* Global Modals */}
      <EmergencyModal 
        isOpen={isEmergencyModalOpen} 
        onClose={() => setIsEmergencyModalOpen(false)} 
      />
      <SupportDrawer />
    </div>
  );
}

export default App;
