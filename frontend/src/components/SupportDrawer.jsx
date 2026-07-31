import React, { useState } from 'react';
import { MessageCircle, X, LifeBuoy, Mail, MessageSquare, ChevronDown } from 'lucide-react';

const SupportDrawer = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [openFaq, setOpenFaq] = useState(null);

  const toggleFaq = (index) => {
    setOpenFaq(openFaq === index ? null : index);
  };

  return (
    <>
      {/* Floating Action Button */}
      <button
        onClick={() => setIsOpen(true)}
        className="fixed bottom-6 right-6 z-40 rounded-full h-14 w-14 bg-[#2563eb] hover:bg-[#1d4ed8] shadow-lg flex items-center justify-center text-white transition-all transform hover:scale-105 active:scale-95"
      >
        <MessageCircle className="w-6 h-6" />
      </button>

      {/* Drawer Overlay */}
      {isOpen && (
        <div 
          className="fixed inset-0 z-50 bg-black/30 backdrop-blur-sm animate-in fade-in duration-300"
          onClick={() => setIsOpen(false)}
        ></div>
      )}

      {/* Drawer Panel */}
      <div 
        className={`fixed inset-y-0 right-0 z-50 w-80 bg-white shadow-2xl transform transition-transform duration-300 ease-in-out ${
          isOpen ? 'translate-x-0' : 'translate-x-full'
        } flex flex-col`}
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
              <button className="w-full flex items-center gap-3 bg-blue-50 hover:bg-blue-100 text-blue-700 font-semibold p-3 rounded-xl transition-colors border border-blue-100">
                <MessageSquare className="w-5 h-5" />
                Live Chat
              </button>
              <button className="w-full flex items-center gap-3 bg-slate-50 hover:bg-slate-100 text-slate-700 font-semibold p-3 rounded-xl transition-colors border border-slate-200">
                <Mail className="w-5 h-5" />
                Email Support
              </button>
            </div>
          </div>

          {/* FAQ Section */}
          <div>
            <h3 className="text-sm font-bold text-slate-500 uppercase tracking-wider mb-4">Frequently Asked Questions</h3>
            <div className="flex flex-col gap-3">
              
              <div className="border border-slate-200 rounded-xl overflow-hidden">
                <button 
                  onClick={() => toggleFaq(0)}
                  className="w-full flex items-center justify-between p-4 bg-white hover:bg-slate-50 transition-colors text-left font-semibold text-slate-800"
                >
                  How do I book an emergency slot?
                  <ChevronDown className={`w-4 h-4 text-slate-400 transition-transform ${openFaq === 0 ? 'rotate-180' : ''}`} />
                </button>
                {openFaq === 0 && (
                  <div className="p-4 pt-0 text-sm text-slate-600 bg-white leading-relaxed">
                    Navigate to the "Smart Booking" view from the sidebar. If an earlier emergency cancellation slot is available, it will be highlighted in red with a "Book This Slot Immediately" button.
                  </div>
                )}
              </div>

              <div className="border border-slate-200 rounded-xl overflow-hidden">
                <button 
                  onClick={() => toggleFaq(1)}
                  className="w-full flex items-center justify-between p-4 bg-white hover:bg-slate-50 transition-colors text-left font-semibold text-slate-800"
                >
                  Where is my health history?
                  <ChevronDown className={`w-4 h-4 text-slate-400 transition-transform ${openFaq === 1 ? 'rotate-180' : ''}`} />
                </button>
                {openFaq === 1 && (
                  <div className="p-4 pt-0 text-sm text-slate-600 bg-white leading-relaxed">
                    You can view your 6-month stability trend on the Dashboard. For a complete detailed history, visit the "Health Memory (Twin)" section.
                  </div>
                )}
              </div>

            </div>
          </div>

        </div>
        
        {/* Footer Area */}
        <div className="p-5 border-t border-slate-100 bg-slate-50">
          <p className="text-xs text-center font-semibold text-slate-500">
            NexusHealth AI Support<br/>v1.0.0 (Beta)
          </p>
        </div>
      </div>
    </>
  );
};

export default SupportDrawer;
