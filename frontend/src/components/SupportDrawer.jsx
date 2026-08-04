import React, { useState } from 'react';
import { MessageCircle, X, LifeBuoy, Mail, MessageSquare, ChevronDown } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const SupportDrawer = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [openFaq, setOpenFaq] = useState(null);

  const toggleFaq = (index) => {
    setOpenFaq(openFaq === index ? null : index);
  };

  return (
    <>
      {/* Floating Action Button */}
      <motion.button
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        onClick={() => setIsOpen(true)}
        className="fixed bottom-6 right-6 z-40 rounded-full h-14 w-14 bg-[#2563eb] hover:bg-[#1d4ed8] shadow-lg flex items-center justify-center text-white transition-colors"
      >
        <MessageCircle className="w-6 h-6" />
      </motion.button>

      {/* Drawer Overlay & Panel */}
      <AnimatePresence>
        {isOpen && (
          <>
            <motion.div 
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="fixed inset-0 z-50 bg-black/30 backdrop-blur-sm"
              onClick={() => setIsOpen(false)}
            />

            <motion.div 
              initial={{ x: '100%' }}
              animate={{ x: 0 }}
              exit={{ x: '100%' }}
              transition={{ type: "spring", damping: 30, stiffness: 300 }}
              className="fixed inset-y-0 right-0 z-50 w-80 bg-white shadow-2xl flex flex-col"
            >
              {/* Header */}
              <div className="flex items-center justify-between p-5 border-b border-slate-100">
                <div className="flex items-center gap-2 text-slate-900">
                  <LifeBuoy className="w-5 h-5 text-blue-600" />
                  <h2 className="font-bold text-lg">Support & Help Center</h2>
                </div>
                <button 
                  onClick={() => setIsOpen(false)}
                  className="text-slate-400 hover:text-slate-700 bg-slate-50 hover:bg-slate-100 p-1.5 rounded-lg transition-colors"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>

              {/* Content Body */}
              <div className="flex-1 overflow-y-auto p-5">
                
                {/* Contact Support Section */}
                <div className="mb-8">
                  <h3 className="text-sm font-bold text-slate-500 uppercase tracking-wider mb-4">Contact Support</h3>
                  <div className="flex flex-col gap-3">
                    <motion.button whileTap={{ scale: 0.97 }} className="w-full flex items-center gap-3 bg-blue-50 hover:bg-blue-100 text-blue-700 font-semibold p-3 rounded-xl transition-colors border border-blue-100">
                      <MessageSquare className="w-5 h-5" />
                      Live Chat
                    </motion.button>
                    <motion.button whileTap={{ scale: 0.97 }} className="w-full flex items-center gap-3 bg-slate-50 hover:bg-slate-100 text-slate-700 font-semibold p-3 rounded-xl transition-colors border border-slate-200">
                      <Mail className="w-5 h-5" />
                      Email Support
                    </motion.button>
                  </div>
                </div>

                {/* FAQ Section */}
                <div>
                  <h3 className="text-sm font-bold text-slate-500 uppercase tracking-wider mb-4">Frequently Asked Questions</h3>
                  <motion.div 
                    variants={{ show: { transition: { staggerChildren: 0.08 } } }}
                    initial="hidden" animate="show"
                    className="flex flex-col gap-3"
                  >
                    
                    <motion.div variants={{ hidden: { opacity: 0, y: 15 }, show: { opacity: 1, y: 0 } }} className="border border-slate-200 rounded-xl overflow-hidden">
                      <button 
                        onClick={() => toggleFaq(0)}
                        className="w-full flex items-center justify-between p-4 bg-white hover:bg-slate-50 transition-colors text-left font-semibold text-slate-800"
                      >
                        How do I book an emergency slot?
                        <ChevronDown className={`w-4 h-4 text-slate-400 transition-transform ${openFaq === 0 ? 'rotate-180' : ''}`} />
                      </button>
                      <AnimatePresence>
                        {openFaq === 0 && (
                          <motion.div 
                            initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}
                            className="overflow-hidden"
                          >
                            <div className="p-4 pt-0 text-sm text-slate-600 bg-white leading-relaxed">
                              Navigate to the "Smart Booking" view from the sidebar. If an earlier emergency cancellation slot is available, it will be highlighted in red with a "Book This Slot Immediately" button.
                            </div>
                          </motion.div>
                        )}
                      </AnimatePresence>
                    </motion.div>

                    <motion.div variants={{ hidden: { opacity: 0, y: 15 }, show: { opacity: 1, y: 0 } }} className="border border-slate-200 rounded-xl overflow-hidden">
                      <button 
                        onClick={() => toggleFaq(1)}
                        className="w-full flex items-center justify-between p-4 bg-white hover:bg-slate-50 transition-colors text-left font-semibold text-slate-800"
                      >
                        Where is my health history?
                        <ChevronDown className={`w-4 h-4 text-slate-400 transition-transform ${openFaq === 1 ? 'rotate-180' : ''}`} />
                      </button>
                      <AnimatePresence>
                        {openFaq === 1 && (
                          <motion.div 
                            initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}
                            className="overflow-hidden"
                          >
                            <div className="p-4 pt-0 text-sm text-slate-600 bg-white leading-relaxed">
                              You can view your 6-month stability trend on the Dashboard. For a complete detailed history, visit the "Health Memory (Twin)" section.
                            </div>
                          </motion.div>
                        )}
                      </AnimatePresence>
                    </motion.div>

                  </motion.div>
                </div>

              </div>
              
              {/* Footer Area */}
              <div className="p-5 border-t border-slate-100 bg-slate-50">
                <p className="text-xs text-center font-semibold text-slate-500">
                  NexusHealth AI Support<br/>v1.0.0 (Beta)
                </p>
              </div>
            </motion.div>
          </>
        )}
      </AnimatePresence>
    </>
  );
};

export default SupportDrawer;
