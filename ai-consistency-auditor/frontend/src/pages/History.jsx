import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { auditService } from '../services/auditService';

const History = () => {
  const [audits, setAudits] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    loadAuditHistory();
  }, []);

  const loadAuditHistory = async () => {
    try {
      setLoading(true);
      const result = await auditService.getAuditHistory();
      setAudits(result || []);
    } catch (err) {
      setError('Failed to load audit history');
      console.error('Load audit history error:', err);
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status) => {
    switch (status?.toLowerCase()) {
      case 'completed': return 'text-green-400 bg-green-900 border-green-700';
      case 'running': return 'text-blue-400 bg-blue-900 border-blue-700';
      case 'failed': return 'text-red-400 bg-red-900 border-red-700';
      default: return 'text-gray-400 bg-gray-800 border-gray-600';
    }
  };

  const getSeveritySummary = (audit) => {
    if (!audit.summary) return { high: 0, medium: 0, low: 0 };
    return {
      high: audit.summary.HIGH || 0,
      medium: audit.summary.MEDIUM || 0,
      low: audit.summary.LOW || 0
    };
  };

  return (
    <div className="p-6 max-w-6xl mx-auto bg-gray-900 min-h-screen text-white">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold text-blue-400">Audit History</h1>
        <button
          onClick={() => navigate('/')}
          className="bg-gray-600 text-white px-4 py-2 rounded hover:bg-gray-700"
        >
          Back to Dashboard
        </button>
      </div>

      {error && (
        <div className="mb-6 p-4 bg-red-900 border border-red-700 text-red-200 rounded">
          {error}
        </div>
      )}

      <div className="bg-gray-800 rounded-lg shadow-md border border-gray-700">
        <div className="p-6">
          <h2 className="text-xl font-semibold mb-4 text-white">Recent Audits</h2>

          {loading ? (
            <div className="text-center py-8 text-gray-300">Loading audit history...</div>
          ) : audits.length === 0 ? (
            <div className="text-center py-8 text-gray-400">
              No audits found. Run your first audit from the dashboard.
            </div>
          ) : (
            <div className="space-y-4">
              {audits.map((audit) => {
                const severity = getSeveritySummary(audit);
                return (
                  <div key={audit.audit_id} className="border border-gray-600 rounded-lg p-4 bg-gray-700 hover:bg-gray-600 transition-colors">
                    <div className="flex justify-between items-start mb-3">
                      <div>
                        <h3 className="text-lg font-medium text-white">Audit #{audit.audit_id}</h3>
                        <p className="text-sm text-gray-400">
                          {new Date(audit.timestamp).toLocaleString()}
                        </p>
                      </div>
                      <div className="flex items-center space-x-2">
                        <span className={`px-2 py-1 rounded text-xs font-medium border ${getStatusColor(audit.status)}`}>
                          {audit.status || 'completed'}
                        </span>
                        <button
                          onClick={() => navigate(`/audit/${audit.audit_id}`)}
                          className="bg-blue-600 text-white px-3 py-1 rounded text-sm hover:bg-blue-700"
                        >
                          View Details
                        </button>
                      </div>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-3">
                      <div className="text-center p-3 bg-gray-800 rounded border border-gray-600">
                        <div className="text-xl font-bold text-white">{audit.violations_found || 0}</div>
                        <div className="text-xs text-gray-400">Total Violations</div>
                      </div>
                      <div className="text-center p-3 bg-red-900 rounded border border-red-700">
                        <div className="text-xl font-bold text-red-400">{severity.high}</div>
                        <div className="text-xs text-red-400">High Severity</div>
                      </div>
                      <div className="text-center p-3 bg-yellow-900 rounded border border-yellow-700">
                        <div className="text-xl font-bold text-yellow-400">{severity.medium}</div>
                        <div className="text-xs text-yellow-400">Medium Severity</div>
                      </div>
                      <div className="text-center p-3 bg-green-900 rounded border border-green-700">
                        <div className="text-xl font-bold text-green-400">{severity.low}</div>
                        <div className="text-xs text-green-400">Low Severity</div>
                      </div>
                    </div>

                    {audit.violations_found > 0 && (
                      <div className="text-sm text-gray-400">
                        <span className="font-medium">Data compared:</span> {audit.old_data_id} → {audit.new_data_id}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          )}
        </div>
      </div>

      <div className="mt-6 text-center">
        <button
          onClick={() => navigate('/')}
          className="text-blue-400 hover:text-blue-300 underline"
        >
          Back to Dashboard
        </button>
      </div>
    </div>
  );
};

export default History;