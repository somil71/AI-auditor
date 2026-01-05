import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { DataProvider } from './contexts/DataContext';
import Navbar from './components/common/Navbar';
import Sidebar from './components/common/Sidebar';
import Dashboard from './pages/Dashboard';
import UploadData from './pages/UploadData';
import DefineRules from './pages/DefineRules';
import AuditHistory from './pages/AuditHistory';
import AuditDetails from './pages/AuditDetails';

function App() {
  return (
    <DataProvider>
      <Router>
        <div className="flex h-screen bg-gray-900 text-white">
          <Sidebar />
          <div className="flex-1 flex flex-col">
            <Navbar />
            <main className="flex-1 p-6">
              <Routes>
                <Route path="/" element={<Dashboard />} />
                <Route path="/upload" element={<UploadData />} />
                <Route path="/rules" element={<DefineRules />} />
                <Route path="/history" element={<AuditHistory />} />
                <Route path="/audit/:id" element={<AuditDetails />} />
              </Routes>
            </main>
          </div>
        </div>
      </Router>
    </DataProvider>
  );
}

export default App;