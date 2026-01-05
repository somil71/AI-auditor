import React from 'react';
import { Link } from 'react-router-dom';

const Sidebar = () => {
  return (
    <aside className="w-64 bg-gray-800 text-white h-full">
      <div className="p-4">
        <h2 className="text-lg font-semibold">Menu</h2>
        <ul className="mt-4 space-y-2">
          <li><Link to="/" className="block p-2 hover:bg-gray-700">Dashboard</Link></li>
          <li><Link to="/upload" className="block p-2 hover:bg-gray-700">Upload Data</Link></li>
          <li><Link to="/rules" className="block p-2 hover:bg-gray-700">Define Rules</Link></li>
          <li><Link to="/history" className="block p-2 hover:bg-gray-700">Audit History</Link></li>
        </ul>
      </div>
    </aside>
  );
};

export default Sidebar;