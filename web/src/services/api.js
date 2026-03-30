import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle responses
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Authentication endpoints
export const auth = {
  login: (email, password) =>
    api.post('/api/auth/login', { email, password }),
  logout: () => api.post('/api/auth/logout'),
  getCurrentUser: () => api.get('/api/auth/me'),
};

// Units endpoints
export const units = {
  getAll: (filters = {}) =>
    api.get('/api/units', { params: filters }),
  getById: (unitNo) =>
    api.get(`/api/units/${unitNo}`),
  create: (data) =>
    api.post('/api/units', data),
  update: (unitNo, data) =>
    api.put(`/api/units/${unitNo}`, data),
  delete: (unitNo) =>
    api.delete(`/api/units/${unitNo}`),
};

// Occupants endpoints
export const occupants = {
  getAll: () =>
    api.get('/api/occupants'),
  getByUnit: (unitNo) =>
    api.get(`/api/occupants/${unitNo}`),
  create: (data) =>
    api.post('/api/occupants', data),
  update: (unitNo, data) =>
    api.put(`/api/occupants/${unitNo}`, data),
  delete: (unitNo) =>
    api.delete(`/api/occupants/${unitNo}`),
};

// Payables endpoints
export const payables = {
  getAll: (filters = {}) =>
    api.get('/api/payables', { params: filters }),
  getByUnit: (unitNo) =>
    api.get(`/api/payables/${unitNo}`),
  create: (data) =>
    api.post('/api/payables', data),
  autoAdd: (month) =>
    api.post(`/api/payables/auto-add/${month}`),
  update: (unitNo, month, data) =>
    api.put(`/api/payables/${unitNo}/${month}`, data),
  delete: (unitNo, month) =>
    api.delete(`/api/payables/${unitNo}/${month}`),
};

// Dashboard endpoints
export const dashboard = {
  getStats: () =>
    api.get('/api/dashboard/stats'),
  getSummary: () =>
    api.get('/api/dashboard/summary'),
  getMonthlyPayables: () =>
    api.get('/api/dashboard/monthly-payables'),
};

export default api;
