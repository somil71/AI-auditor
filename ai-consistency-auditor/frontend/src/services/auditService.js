import { api } from './api.js';

export const auditService = {
  getAudits: () => api.get('/audit/history'),
  runAudit: (oldDataId, newDataId) => api.post('/audit', { old_data_id: oldDataId, new_data_id: newDataId }),
  getAuditById: (id) => api.get(`/audit/${id}`),
  getAuditHistory: () => api.get('/audit/history'),
};