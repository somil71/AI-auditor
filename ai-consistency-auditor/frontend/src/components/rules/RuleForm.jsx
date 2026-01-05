import React, { useState } from 'react';

const RuleForm = ({ onSubmit }) => {
  const [rule, setRule] = useState({
    name: '',
    description: '',
    severity: 'MEDIUM'
  });
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!rule.name.trim() || !rule.description.trim()) return;

    setSubmitting(true);
    try {
      await onSubmit(rule);
      // Reset form on success
      setRule({
        name: '',
        description: '',
        severity: 'MEDIUM'
      });
    } catch (err) {
      console.error('Form submission error:', err);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-sm font-medium text-gray-300">Rule Name</label>
        <input
          type="text"
          value={rule.name}
          onChange={(e) => setRule({ ...rule, name: e.target.value })}
          placeholder="e.g., salary NON_DECREASING"
          className="mt-1 block w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white"
          required
        />
        <p className="mt-1 text-sm text-gray-400">
          Format: [field_name] [RULE_TYPE] (e.g., "salary NON_DECREASING")
        </p>
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-300">Description</label>
        <textarea
          value={rule.description}
          onChange={(e) => setRule({ ...rule, description: e.target.value })}
          placeholder="Describe what this rule checks for..."
          className="mt-1 block w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white"
          rows="3"
          required
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-300">Severity</label>
        <select
          value={rule.severity}
          onChange={(e) => setRule({ ...rule, severity: e.target.value })}
          className="mt-1 block w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white"
        >
          <option value="LOW">Low</option>
          <option value="MEDIUM">Medium</option>
          <option value="HIGH">High</option>
        </select>
      </div>

      <button
        type="submit"
        disabled={submitting || !rule.name.trim() || !rule.description.trim()}
        className="w-full bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600 disabled:bg-gray-400 disabled:cursor-not-allowed"
      >
        {submitting ? 'Creating Rule...' : 'Create Rule'}
      </button>
    </form>
  );
};

export default RuleForm;