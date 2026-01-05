import { api } from './api.js';

export const ruleService = {
  getRules: () => api.get('/rules'),
  createRule: (data) => api.post('/rules', data),
  updateRule: (id, data) => api.put(`/rules/${id}`, data),
  deleteRule: (id) => api.delete(`/rules/${id}`),
};