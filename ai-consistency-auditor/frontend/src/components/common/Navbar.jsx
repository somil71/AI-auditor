import React from 'react';
import { Link } from 'react-router-dom';

const Navbar = () => {
  return (
    <nav className="bg-gray-800 text-white p-4 shadow-lg">
      <div className="container mx-auto flex justify-between items-center">
        <Link to="/" className="text-2xl font-bold text-blue-400">AI Consistency Auditor</Link>
        <div className="space-x-4">
          <Link to="/" className="hover:text-blue-400 transition-colors">Dashboard</Link>
          <Link to="/upload" className="hover:text-blue-400 transition-colors">Upload</Link>
          <Link to="/rules" className="hover:text-blue-400 transition-colors">Rules</Link>
          <Link to="/history" className="hover:text-blue-400 transition-colors">History</Link>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;