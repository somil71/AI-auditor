const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

/**
 * Handle API response and errors
 */
const handleResponse = async (response) => {
  if (!response.ok) {
    // Try to parse error message from response
    const error = await response.json().catch(() => ({
      detail: `HTTP ${response.status}: ${response.statusText}`
    }));
    
    const errorMessage = error.detail || error.message || 'Request failed';
    console.error(`API Error [${response.status}]:`, errorMessage);
    
    throw new Error(errorMessage);
  }
  
  return response.json();
};

/**
 * Handle network errors
 */
const handleError = (endpoint, method) => (error) => {
  console.error(`${method} ${endpoint} failed:`, error.message);
  throw error;
};

export const api = {
  get: (endpoint) => 
    fetch(`${API_BASE_URL}${endpoint}`)
      .then(handleResponse)
      .catch(handleError(endpoint, 'GET')),
      
  post: (endpoint, data) => 
    fetch(`${API_BASE_URL}${endpoint}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    })
      .then(handleResponse)
      .catch(handleError(endpoint, 'POST')),
      
  put: (endpoint, data) => 
    fetch(`${API_BASE_URL}${endpoint}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    })
      .then(handleResponse)
      .catch(handleError(endpoint, 'PUT')),
      
  delete: (endpoint) => 
    fetch(`${API_BASE_URL}${endpoint}`, {
      method: 'DELETE'
    })
      .then(handleResponse)
      .catch(handleError(endpoint, 'DELETE')),
      
  uploadFile: (endpoint, file) => {
    const formData = new FormData();
    formData.append('file', file);
    return fetch(`${API_BASE_URL}${endpoint}`, {
      method: 'POST',
      body: formData
    })
      .then(handleResponse)
      .catch(handleError(endpoint, 'POST (file)'));
  }
};
