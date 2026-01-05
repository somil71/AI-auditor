import React from 'react';

const RuleList = ({ rules }) => {
  if (!rules || rules.length === 0) {
    return (
      <div className="text-center py-8 text-gray-400">
        No rules defined yet. Create your first rule above.
      </div>
    );
  }

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'HIGH': return 'bg-red-900 border-red-700 text-red-200';
      case 'MEDIUM': return 'bg-yellow-900 border-yellow-700 text-yellow-200';
      case 'LOW': return 'bg-green-900 border-green-700 text-green-200';
      default: return 'bg-gray-800 border-gray-600 text-gray-200';
    }
  };

  return (
    <div className="space-y-3 max-h-96 overflow-y-auto">
      {rules.map((rule) => (
        <div key={rule.id || rule.name} className="bg-gray-800 p-4 border border-gray-600 rounded-lg shadow-sm">
          <div className="flex justify-between items-start mb-2">
            <h3 className="font-bold text-lg text-white">{rule.name}</h3>
            <span className={`px-2 py-1 rounded-full text-xs font-medium ${getSeverityColor(rule.severity)}`}>
              {rule.severity}
            </span>
          </div>
          <p className="text-gray-300 text-sm">{rule.description}</p>
          {rule.id && (
            <p className="text-xs text-gray-500 mt-2">Rule ID: {rule.id}</p>
          )}
        </div>
      ))}
    </div>
  );
};

export default RuleList;