import React, { useState, useEffect } from 'react';
import { ruleService } from '../services/ruleService';
import RuleForm from '../components/rules/RuleForm';
import RuleList from '../components/rules/RuleList';

const DefineRules = () => {
  const [rules, setRules] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadRules();
  }, []);

  const loadRules = async () => {
    try {
      setLoading(true);
      const result = await ruleService.getRules();
      setRules(result.rules || []);
    } catch (err) {
      setError('Failed to load rules');
      console.error('Load rules error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateRule = async (ruleData) => {
    try {
      await ruleService.createRule(ruleData);
      await loadRules(); // Reload rules after creation
    } catch (err) {
      setError('Failed to create rule');
      console.error('Create rule error:', err);
    }
  };

  return (
    <div className="p-6 max-w-4xl mx-auto">
      <h1 className="text-2xl font-bold mb-6">Define Rules</h1>

      {error && (
        <div className="mb-4 p-3 bg-red-900 border border-red-700 text-red-200 rounded">
          {error}
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div>
          <h2 className="text-xl font-semibold mb-4">Create New Rule</h2>
          <RuleForm onSubmit={handleCreateRule} />
        </div>

        <div>
          <h2 className="text-xl font-semibold mb-4">Existing Rules</h2>
          {loading ? (
            <div className="text-center py-8">Loading rules...</div>
          ) : (
            <RuleList rules={rules} />
          )}
        </div>
      </div>
    </div>
  );
};

export default DefineRules;