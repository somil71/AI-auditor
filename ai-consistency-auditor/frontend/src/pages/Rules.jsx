import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { rulesService } from '../services/rulesService';

const Rules = () => {
  const [rules, setRules] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showCreateForm, setShowCreateForm] = useState(false);
  const [newRule, setNewRule] = useState({
    name: '',
    description: '',
    severity: 'MEDIUM',
    rule_type: 'consistency',
    conditions: '',
    actions: ''
  });
  const navigate = useNavigate();

  useEffect(() => {
    loadRules();
  }, []);

  const loadRules = async () => {
    try {
      setLoading(true);
      const result = await rulesService.getRules();
      setRules(result || []);
    } catch (err) {
      setError('Failed to load rules');
      console.error('Load rules error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateRule = async () => {
    if (!newRule.name || !newRule.description) {
      setError('Please fill in all required fields');
      return;
    }

    try {
      await rulesService.createRule(newRule);
      setNewRule({
        name: '',
        description: '',
        severity: 'MEDIUM',
        rule_type: 'consistency',
        conditions: '',
        actions: ''
      });
      setShowCreateForm(false);
      setError(null);
      loadRules();
    } catch (err) {
      setError('Failed to create rule');
      console.error('Create rule error:', err);
    }
  };

  const handleDeleteRule = async (ruleId) => {
    if (!window.confirm('Are you sure you want to delete this rule?')) {
      return;
    }

    try {
      await rulesService.deleteRule(ruleId);
      loadRules();
    } catch (err) {
      setError('Failed to delete rule');
      console.error('Delete rule error:', err);
    }
  };

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'HIGH': return 'text-red-400 bg-red-900 border-red-700';
      case 'MEDIUM': return 'text-yellow-400 bg-yellow-900 border-yellow-700';
      case 'LOW': return 'text-green-400 bg-green-900 border-green-700';
      default: return 'text-gray-400 bg-gray-800 border-gray-600';
    }
  };

  return (
    <div className="p-6 max-w-6xl mx-auto bg-gray-900 min-h-screen text-white">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold text-blue-400">Audit Rules</h1>
        <button
          onClick={() => setShowCreateForm(!showCreateForm)}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          {showCreateForm ? 'Cancel' : 'Create Rule'}
        </button>
      </div>

      {error && (
        <div className="mb-6 p-4 bg-red-900 border border-red-700 text-red-200 rounded">
          {error}
        </div>
      )}

      {showCreateForm && (
        <div className="mb-6 bg-gray-800 p-6 rounded-lg shadow-md border border-gray-700">
          <h2 className="text-xl font-semibold mb-4 text-white">Create New Rule</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Rule Name *
              </label>
              <input
                type="text"
                value={newRule.name}
                onChange={(e) => setNewRule({...newRule, name: e.target.value})}
                className="w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white"
                placeholder="Enter rule name"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Severity
              </label>
              <select
                value={newRule.severity}
                onChange={(e) => setNewRule({...newRule, severity: e.target.value})}
                className="w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white"
              >
                <option value="LOW">Low</option>
                <option value="MEDIUM">Medium</option>
                <option value="HIGH">High</option>
              </select>
            </div>
          </div>
          <div className="mt-4">
            <label className="block text-sm font-medium text-gray-300 mb-2">
              Description *
            </label>
            <textarea
              value={newRule.description}
              onChange={(e) => setNewRule({...newRule, description: e.target.value})}
              className="w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white h-20"
              placeholder="Describe what this rule checks for"
            />
          </div>
          <div className="mt-4">
            <label className="block text-sm font-medium text-gray-300 mb-2">
              Conditions (JSON)
            </label>
            <textarea
              value={newRule.conditions}
              onChange={(e) => setNewRule({...newRule, conditions: e.target.value})}
              className="w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white h-20 font-mono text-sm"
              placeholder='{"field": "value", "operator": "equals"}'
            />
          </div>
          <div className="mt-4">
            <label className="block text-sm font-medium text-gray-300 mb-2">
              Actions (JSON)
            </label>
            <textarea
              value={newRule.actions}
              onChange={(e) => setNewRule({...newRule, actions: e.target.value})}
              className="w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white h-20 font-mono text-sm"
              placeholder='{"type": "flag", "message": "Violation detected"}'
            />
          </div>
          <div className="mt-4 flex space-x-2">
            <button
              onClick={handleCreateRule}
              className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
            >
              Create Rule
            </button>
            <button
              onClick={() => setShowCreateForm(false)}
              className="bg-gray-600 text-white px-4 py-2 rounded hover:bg-gray-700"
            >
              Cancel
            </button>
          </div>
        </div>
      )}

      <div className="bg-gray-800 rounded-lg shadow-md border border-gray-700">
        <div className="p-6">
          <h2 className="text-xl font-semibold mb-4 text-white">Existing Rules</h2>

          {loading ? (
            <div className="text-center py-8 text-gray-300">Loading rules...</div>
          ) : rules.length === 0 ? (
            <div className="text-center py-8 text-gray-400">
              No rules defined yet. Create your first rule above.
            </div>
          ) : (
            <div className="space-y-4">
              {rules.map((rule) => (
                <div key={rule.id} className="border border-gray-600 rounded-lg p-4 bg-gray-700">
                  <div className="flex justify-between items-start">
                    <div className="flex-1">
                      <div className="flex items-center space-x-3 mb-2">
                        <h3 className="text-lg font-medium text-white">{rule.name}</h3>
                        <span className={`px-2 py-1 rounded text-xs font-medium border ${getSeverityColor(rule.severity)}`}>
                          {rule.severity}
                        </span>
                      </div>
                      <p className="text-gray-300 mb-2">{rule.description}</p>
                      <div className="text-sm text-gray-400">
                        Type: {rule.rule_type} | Created: {new Date(rule.created_at).toLocaleString()}
                      </div>
                    </div>
                    <button
                      onClick={() => handleDeleteRule(rule.id)}
                      className="text-red-400 hover:text-red-300 ml-4"
                    >
                      Delete
                    </button>
                  </div>
                </div>
              ))}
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

export default Rules;