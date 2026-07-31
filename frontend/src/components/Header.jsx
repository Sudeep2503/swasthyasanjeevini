import React from 'react';
import { Search, AlertCircle, Activity } from 'lucide-react';

const Header = ({ onEmergencyClick }) => {
  return (
    <header className="flex items-center justify-between px-6 py-4 bg-white border-b border-nexus-border z-10">
      {/* Logo Area */}
      <div className="flex items-center gap-3 w-64">
        <div className="bg-nexus-blue p-2 rounded-lg">
          <Activity className="w-6 h-6 text-white" />
        </div>
        <h1 className="text-xl font-bold text-nexus-textNavy tracking-tight">NexusHealth AI</h1>
      </div>

      {/* Global Search */}
      <div className="flex-1 max-w-2xl px-8">
        <div className="relative group">
          <div className="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none">
            <Search className="w-5 h-5 text-nexus-textSlate group-focus-within:text-nexus-blue transition-colors" />
          </div>
          <input 
            type="text" 
            className="block w-full p-2.5 pl-10 text-sm text-nexus-textNavy bg-nexus-bg border border-nexus-border rounded-lg focus:ring-2 focus:ring-nexus-blue focus:border-nexus-blue outline-none transition-all placeholder:text-nexus-textSlate" 
            placeholder="Search patients, conditions, or protocols..." 
          />
        </div>
      </div>

      {/* Right Actions & Profile */}
      <div className="flex items-center gap-6">
        <button 
          onClick={onEmergencyClick}
          className="flex items-center gap-2 bg-nexus-redBg text-nexus-redText border border-nexus-redBorder hover:bg-red-100 px-4 py-2 rounded-lg font-semibold text-sm transition-all shadow-sm animate-pulse"
        >
          <AlertCircle className="w-4 h-4" />
          <span>Emergency Protocol</span>
        </button>
        
        <div className="w-px h-8 bg-nexus-border"></div>

        <div className="flex items-center gap-3 cursor-pointer hover:opacity-80 transition-opacity">
          <div className="text-right">
            <p className="text-sm font-semibold text-nexus-textNavy leading-none">Sudeep M</p>
            <p className="text-xs text-nexus-textSlate mt-1">Patient</p>
          </div>
          <div className="w-10 h-10 rounded-full bg-nexus-softBlue border-2 border-nexus-border flex items-center justify-center text-nexus-blue font-bold">
            SM
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
