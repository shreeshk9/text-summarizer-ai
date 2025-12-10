import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = {
  summarize: async (text, length, format) => {
    const response = await axios.post(`${API_BASE_URL}/api/summarize`, {
      text,
      length,
      format
    });
    return response.data;
  },

  humanize: async (text) => {
    const response = await axios.post(`${API_BASE_URL}/api/humanize`, {
      text
    });
    return response.data;
  }
};

export default api;