import React from 'react';

const ViolationCard = ({ violation }) => {
  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'HIGH': return 'bg-red-900 border-red-700 text-red-200';
      case 'MEDIUM': return 'bg-yellow-900 border-yellow-700 text-yellow-200';
      case 'LOW': return 'bg-green-900 border-green-700 text-green-200';
      default: return 'bg-gray-800 border-gray-600 text-gray-200';
    }
  };

  return (
    <div className={`border px-4 py-3 rounded ${getSeverityColor(violation.severity)}`}>
      <h3 className="font-bold">Violation - {violation.severity} Severity</h3>
      <p>{violation.description}</p>
      <div className="mt-2 text-sm">
        <span className="font-medium">Field:</span> {violation.field} |
        <span className="font-medium ml-2">Old:</span> {violation.old_value} |
        <span className="font-medium ml-2">New:</span> {violation.new_value}
      </div>
    </div>
  );
};

export default ViolationCard;