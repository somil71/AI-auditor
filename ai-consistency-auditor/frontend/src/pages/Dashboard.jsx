import React, { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { dataService } from '../services/dataService';
import { auditService } from '../services/auditService';

const Dashboard = () => {
  const [dataStates, setDataStates] = useState([]);
  const [selectedOldData, setSelectedOldData] = useState('');
  const [selectedNewData, setSelectedNewData] = useState('');
  const [runningAudit, setRunningAudit] = useState(false);
  const [auditResult, setAuditResult] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    loadDataStates();
  }, []);

  const loadDataStates = async () => {
    try {
      setLoading(true);
      const result = await dataService.getData();
      setDataStates(result.data || []);
    } catch (err) {
      setError('Failed to load data states');
      console.error('Load data error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleRunAudit = async () => {
    if (!selectedOldData || !selectedNewData) {
      setError('Please select both old and new data states');
      return;
    }

    if (selectedOldData === selectedNewData) {
      setError('Please select different data states for comparison');
      return;
    }

    setRunningAudit(true);
    setError(null);
    setAuditResult(null);

    try {
      const result = await auditService.runAudit(selectedOldData, selectedNewData);
      setAuditResult(result);

      // Navigate to audit details if violations found
      if (result.violations_found > 0) {
        setTimeout(() => {
          navigate(`/audit/${result.audit_id}`);
        }, 2000);
      }
    } catch (err) {
      setError('Audit failed. Please try again.');
      console.error('Audit error:', err);
    } finally {
      setRunningAudit(false);
    }
  };

  return (
    <div className="p-6 max-w-4xl mx-auto bg-gray-900 min-h-screen text-white">
      <h1 className="text-2xl font-bold mb-6 text-blue-400">AI Consistency Auditor Dashboard</h1>

      {error && (
        <div className="mb-6 p-4 bg-red-900 border border-red-700 text-red-200 rounded">
          {error}
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
        {/* Data Selection */}
        <div className="bg-gray-800 p-6 rounded-lg shadow-md border border-gray-700">
          <h2 className="text-xl font-semibold mb-4 text-white">Select Data for Audit</h2>

          {loading ? (
            <div className="text-center py-4 text-gray-300">Loading data states...</div>
          ) : dataStates.length === 0 ? (
            <div className="text-center py-4 text-gray-400">
              No data uploaded yet. <Link to="/upload" className="text-blue-400 hover:underline">Upload data first</Link>
            </div>
          ) : (
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-300 mb-2">
                  Old Data State (Baseline)
                </label>
                <select
                  value={selectedOldData}
                  onChange={(e) => setSelectedOldData(e.target.value)}
                  className="w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white"
                >
                  <option value="">Select old data...</option>
                  {dataStates.map((data) => (
                    <option key={data.id} value={data.id}>
                      {data.filename} - {new Date(data.timestamp).toLocaleString()}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-300 mb-2">
                  New Data State (Current)
                </label>
                <select
                  value={selectedNewData}
                  onChange={(e) => setSelectedNewData(e.target.value)}
                  className="w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white"
                >
                  <option value="">Select new data...</option>
                  {dataStates.map((data) => (
                    <option key={data.id} value={data.id}>
                      {data.filename} - {new Date(data.timestamp).toLocaleString()}
                    </option>
                  ))}
                </select>
              </div>

              <button
                onClick={handleRunAudit}
                disabled={runningAudit || !selectedOldData || !selectedNewData}
                className="w-full bg-blue-600 text-white py-3 px-4 rounded-md hover:bg-blue-700 disabled:bg-gray-600 disabled:cursor-not-allowed font-medium"
              >
                {runningAudit ? 'Running Audit...' : 'Run Consistency Audit'}
              </button>
            </div>
          )}
        </div>

        {/* Quick Stats */}
        <div className="bg-gray-800 p-6 rounded-lg shadow-md border border-gray-700">
          <h2 className="text-xl font-semibold mb-4 text-white">System Status</h2>
          <div className="space-y-3">
            <div className="flex justify-between text-gray-300">
              <span>Data States:</span>
              <span className="font-semibold text-white">{dataStates.length}</span>
            </div>
            <div className="flex justify-between text-gray-300">
              <span>Backend Status:</span>
              <span className="text-green-400 font-semibold">Connected</span>
            </div>
            <div className="flex justify-between text-gray-300">
              <span>Last Audit:</span>
              <span className="text-gray-400">None</span>
            </div>
          </div>

          <div className="mt-6">
            <h3 className="font-medium mb-2 text-white">Quick Actions</h3>
            <div className="space-y-2">
              <Link to="/upload" className="block w-full text-center bg-gray-700 hover:bg-gray-600 text-gray-200 py-2 px-4 rounded border border-gray-600">
                Upload New Data
              </Link>
              <Link to="/rules" className="block w-full text-center bg-gray-700 hover:bg-gray-600 text-gray-200 py-2 px-4 rounded border border-gray-600">
                Define Rules
              </Link>
              <Link to="/history" className="block w-full text-center bg-gray-700 hover:bg-gray-600 text-gray-200 py-2 px-4 rounded border border-gray-600">
                View Audit History
              </Link>
            </div>
          </div>
        </div>
      </div>

      {/* Audit Results */}
      {auditResult && (
        <div className="bg-gray-800 p-6 rounded-lg shadow-md border border-gray-700">
          <h2 className="text-xl font-semibold mb-4 text-white">Audit Results</h2>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
            <div className="text-center p-4 bg-red-900 rounded border border-red-700">
              <div className="text-2xl font-bold text-red-400">{auditResult.summary?.HIGH || 0}</div>
              <div className="text-sm text-red-400">High Severity</div>
            </div>
            <div className="text-center p-4 bg-yellow-900 rounded border border-yellow-700">
              <div className="text-2xl font-bold text-yellow-400">{auditResult.summary?.MEDIUM || 0}</div>
              <div className="text-sm text-yellow-400">Medium Severity</div>
            </div>
            <div className="text-center p-4 bg-green-900 rounded border border-green-700">
              <div className="text-2xl font-bold text-green-400">{auditResult.summary?.LOW || 0}</div>
              <div className="text-sm text-green-400">Low Severity</div>
            </div>
          </div>

          <div className="text-center">
            <p className="text-lg mb-2 text-gray-300">
              Found {auditResult.violations_found} violation{auditResult.violations_found !== 1 ? 's' : ''}
            </p>
            {auditResult.violations_found > 0 ? (
              <button
                onClick={() => navigate(`/audit/${auditResult.audit_id}`)}
                className="bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700"
              >
                View Details
              </button>
            ) : (
              <p className="text-green-400 font-medium">✅ No consistency violations detected!</p>
            )}
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;