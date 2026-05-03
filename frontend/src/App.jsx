import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Plus, Trash2, TrendingUp, Calendar, Tag, DollarSign } from 'lucide-react';

const API_BASE = 'http://127.0.0.1:5001/api';

function App() {
  const [subscriptions, setSubscriptions] = useState([]);
  const [summary, setSummary] = useState({ total_monthly_spend: 0, total_count: 0 });
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Form State
  const [formData, setFormData] = useState({
    name: '',
    amount: '',
    currency: 'USD',
    frequency: 'monthly',
    next_billing_date: '',
    category: 'Entertainment'
  });

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [subsRes, summaryRes] = await Promise.all([
        axios.get(`${API_BASE}/subscriptions`),
        axios.get(`${API_BASE}/summary`)
      ]);
      setSubscriptions(subsRes.data);
      setSummary(summaryRes.data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch data. Is the backend running?');
    } finally {
      setLoading(false);
    }
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await axios.post(`${API_BASE}/subscriptions`, {
        ...formData,
        amount: parseFloat(formData.amount)
      });
      setIsModalOpen(false);
      setFormData({ name: '', amount: '', currency: 'USD', frequency: 'monthly', next_billing_date: '', category: 'Entertainment' });
      fetchData();
    } catch (err) {
      alert(err.response?.data?.error || 'Validation failed');
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Delete this subscription?')) {
      await axios.delete(`${API_BASE}/subscriptions/${id}`);
      fetchData();
    }
  };

  if (loading && subscriptions.length === 0) return <div className="container">Loading...</div>;

  return (
    <div className="container">
      <header style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h1>BetterSub</h1>
        <button className="btn btn-primary" onClick={() => setIsModalOpen(true)}>
          <Plus size={18} style={{ marginRight: '0.5rem' }} /> Add Subscription
        </button>
      </header>

      {error && <div className="card" style={{ background: '#450a0a', color: '#fca5a5', marginBottom: '1.5rem' }}>{error}</div>}

      <div className="dashboard-grid">
        <div className="card">
          <div className="stat-label">Total Monthly Spend</div>
          <div className="stat-value">${summary.total_monthly_spend}</div>
        </div>
        <div className="card">
          <div className="stat-label">Active Subscriptions</div>
          <div className="stat-value">{summary.total_count}</div>
        </div>
        <div className="card">
          <div className="stat-label">Top Category</div>
          <div className="stat-value">{Object.keys(summary.categories || {}).sort((a,b) => summary.categories[b] - summary.categories[a])[0] || 'N/A'}</div>
        </div>
      </div>

      <div className="card">
        <table className="sub-table">
          <thead>
            <tr>
              <th>Name</th>
              <th>Category</th>
              <th>Amount</th>
              <th>Frequency</th>
              <th>Next Bill</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {subscriptions.map(sub => (
              <tr key={sub.id}>
                <td style={{ fontWeight: 600 }}>{sub.name}</td>
                <td><span style={{ fontSize: '0.85rem', background: 'rgba(255,255,255,0.1)', padding: '2px 8px', borderRadius: '4px' }}>{sub.category}</span></td>
                <td>{sub.currency} {sub.amount}</td>
                <td style={{ textTransform: 'capitalize' }}>{sub.frequency}</td>
                <td>{new Date(sub.next_billing_date).toLocaleDateString()}</td>
                <td>
                  <button className="btn btn-danger" onClick={() => handleDelete(sub.id)}>
                    <Trash2 size={16} />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {isModalOpen && (
        <div className="modal-overlay">
          <div className="card modal-content">
            <h2>Add New Subscription</h2>
            <form onSubmit={handleCreate}>
              <div className="form-group">
                <label>Service Name</label>
                <input required value={formData.name} onChange={e => setFormData({...formData, name: e.target.value})} placeholder="e.g. Netflix" />
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                <div className="form-group">
                  <label>Amount</label>
                  <input type="number" step="0.01" required value={formData.amount} onChange={e => setFormData({...formData, amount: e.target.value})} placeholder="0.00" />
                </div>
                <div className="form-group">
                  <label>Frequency</label>
                  <select value={formData.frequency} onChange={e => setFormData({...formData, frequency: e.target.value})}>
                    <option value="monthly">Monthly</option>
                    <option value="yearly">Yearly</option>
                  </select>
                </div>
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                <div className="form-group">
                  <label>Next Billing Date</label>
                  <input type="date" required value={formData.next_billing_date} onChange={e => setFormData({...formData, next_billing_date: e.target.value})} />
                </div>
                <div className="form-group">
                  <label>Category</label>
                  <select value={formData.category} onChange={e => setFormData({...formData, category: e.target.value})}>
                    <option value="Entertainment">Entertainment</option>
                    <option value="Software">Software</option>
                    <option value="Utilities">Utilities</option>
                    <option value="Health">Health</option>
                  </select>
                </div>
              </div>
              <div style={{ display: 'flex', gap: '1rem', marginTop: '1rem' }}>
                <button type="submit" className="btn btn-primary" style={{ flex: 1 }}>Add Subscription</button>
                <button type="button" className="btn" style={{ flex: 1, background: 'var(--border)' }} onClick={() => setIsModalOpen(false)}>Cancel</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
