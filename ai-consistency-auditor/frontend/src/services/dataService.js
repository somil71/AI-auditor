import { api } from './api.js';

export const dataService = {
  uploadData: (file) => api.uploadFile('/data/upload', file),
  getData: () => api.get('/data'),
  getDataById: (id) => api.get(`/data/${id}`),
};