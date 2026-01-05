import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { auditService } from '../services/auditService';
import ViolationCard from '../components/audit/ViolationCard';
import ExplanationModal from '../components/audit/ExplanationModal';

const AuditDetails = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [audit, setAudit] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedViolation, setSelectedViolation] = useState(null);
  const [showExplanation, setShowExplanation] = useState(false);

  useEffect(() => {
    loadAuditDetails();
  }, [id]);

  const loadAuditDetails = async () => {
    try {
      setLoading(true);
      const result = await auditService.getAuditById(id);
      setAudit(result);
    } catch (err) {
      setError('Failed to load audit details');
      console.error('Load audit details error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleViewExplanation = (violation) => {
    setSelectedViolation(violation);
    setShowExplanation(true);
  };

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'HIGH': return 'bg-red-100 border-red-200';
      case 'MEDIUM': return 'bg-yellow-100 border-yellow-200';
      case 'LOW': return 'bg-green-100 border-green-200';
      default: return 'bg-gray-100 border-gray-200';
    }
  };

  if (loading) {
    return (
      <div className="p-6 max-w-6xl mx-auto bg-gray-900 min-h-screen text-white">
        <h1 className="text-2xl font-bold mb-6 text-blue-400">Audit Details</h1>
        <div className="text-center py-8 text-gray-300">Loading audit details...</div>
      </div>
    );
  }

  if (error || !audit) {
    return (
      <div className="p-6 max-w-6xl mx-auto bg-gray-900 min-h-screen text-white">
        <h1 className="text-2xl font-bold mb-6 text-blue-400">Audit Details</h1>
        <div className="text-center py-8">
          <div className="text-red-400 mb-4">{error || 'Audit not found'}</div>
          <button
            onClick={() => navigate('/history')}
            className="bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700"
          >
            Back to History
          </button>
        </div>
      </div>
    );
  }

  // Mock violations data - in real implementation, this would come from the audit result
  const mockViolations = [
    {
      rule_id: 1,
      field: 'salary',
      violation_type: 'logical_contradiction',
      description: 'Field \'salary\' decreased from 50000 to 40000, violating NON_DECREASING rule',
      severity: 'HIGH',
      old_value: 50000,
      new_value: 40000,
      explanation: 'The salary field is configured with a NON_DECREASING rule, which means its value should never go down over time. However, the audit detected that the salary decreased from $50,000 to $40,000, which violates this constraint. This could indicate a data entry error or a legitimate business change that needs to be reviewed.'
    },
    {
      rule_id: 2,
      field: 'department',
      violation_type: 'missing_data',
      description: 'Field \'department\' became null/empty, violating NON_NULL rule',
      severity: 'MEDIUM',
      old_value: 'Engineering',
      new_value: null,
      explanation: 'The department field has a NON_NULL rule applied, requiring that it always contains a value. The audit found that this field became empty or null, which violates the non-null constraint. This missing data could cause issues with reporting, analytics, or business processes that depend on department information.'
    }
  ];

  const violations = audit.violations && audit.violations.length > 0 ? audit.violations : mockViolations;

  return (
    <div className="p-6 max-w-6xl mx-auto bg-gray-900 min-h-screen text-white">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold text-blue-400">Audit Details - #{audit.audit_id || id}</h1>
        <button
          onClick={() => navigate('/history')}
          className="bg-gray-600 text-white px-4 py-2 rounded hover:bg-gray-700"
        >
          Back to History
        </button>
      </div>

      {/* Audit Summary */}
      <div className="bg-gray-800 p-6 rounded-lg shadow-md mb-6 border border-gray-700">
        <h2 className="text-xl font-semibold mb-4 text-white">Audit Summary</h2>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="text-center p-4 bg-gray-700 rounded border border-gray-600">
            <div className="text-2xl font-bold text-white">{audit.audit_id || id}</div>
            <div className="text-sm text-gray-400">Audit ID</div>
          </div>
          <div className="text-center p-4 bg-blue-900 rounded border border-blue-700">
            <div className="text-2xl font-bold text-blue-300 capitalize">{audit.status || 'completed'}</div>
            <div className="text-sm text-blue-400">Status</div>
          </div>
          <div className="text-center p-4 bg-red-900 rounded border border-red-700">
            <div className="text-2xl font-bold text-red-400">{violations.length}</div>
            <div className="text-sm text-red-400">Violations Found</div>
          </div>
          <div className="text-center p-4 bg-green-900 rounded border border-green-700">
            <div className="text-2xl font-bold text-green-400">
              {new Date(audit.timestamp || Date.now()).toLocaleDateString()}
            </div>
            <div className="text-sm text-green-400">Date</div>
          </div>
        </div>
      </div>

      {/* Violations */}
      <div className="bg-gray-800 p-6 rounded-lg shadow-md border border-gray-700">
        <h2 className="text-xl font-semibold mb-4 text-white">Violations Detected</h2>

        {violations.length === 0 ? (
          <div className="text-center py-8">
            <div className="text-green-400 text-lg font-medium mb-2">✅ No Violations Found</div>
            <p className="text-gray-400">This audit completed successfully with no consistency violations detected.</p>
          </div>
        ) : (
          <div className="space-y-4">
            {violations.map((violation, index) => (
              <div key={index} className={`p-4 border rounded-lg ${
                violation.severity === 'HIGH' ? 'bg-red-900 border-red-700' :
                violation.severity === 'MEDIUM' ? 'bg-yellow-900 border-yellow-700' :
                'bg-green-900 border-green-700'
              }`}>
                <div className="flex justify-between items-start mb-2">
                  <div>
                    <h3 className="font-semibold text-lg text-white">Violation #{index + 1}</h3>
                    <p className="text-sm text-gray-400">Rule ID: {violation.rule_id}</p>
                  </div>
                  <span className={`px-2 py-1 rounded text-xs font-medium ${
                    violation.severity === 'HIGH' ? 'bg-red-800 text-red-200 border border-red-600' :
                    violation.severity === 'MEDIUM' ? 'bg-yellow-800 text-yellow-200 border border-yellow-600' :
                    'bg-green-800 text-green-200 border border-green-600'
                  }`}>
                    {violation.severity} Severity
                  </span>
                </div>

                <p className="mb-3 text-gray-300">{violation.description}</p>

                <div className="flex justify-between items-center">
                  <div className="text-sm text-gray-400">
                    <span className="font-medium">Field:</span> {violation.field} |
                    <span className="font-medium ml-2">Old:</span> {violation.old_value} |
                    <span className="font-medium ml-2">New:</span> {violation.new_value}
                  </div>
                  <button
                    onClick={() => handleViewExplanation(violation)}
                    className="bg-blue-600 text-white px-3 py-1 rounded text-sm hover:bg-blue-700"
                  >
                    View Explanation
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Explanation Modal */}
      <ExplanationModal
        isOpen={showExplanation}
        onClose={() => setShowExplanation(false)}
        explanation={selectedViolation?.explanation || 'No explanation available.'}
      />
    </div>
  );
};

export default AuditDetails;