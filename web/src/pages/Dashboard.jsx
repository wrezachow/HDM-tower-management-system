import { useState, useEffect } from 'react';
import { dashboard } from '../services/api';
import Navbar from '../components/Navbar';

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const [statsRes, summaryRes] = await Promise.all([
        dashboard.getStats(),
        dashboard.getSummary(),
      ]);
      setStats(statsRes.data);
      setSummary(summaryRes.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to load dashboard');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="min-h-screen flex items-center justify-center">Loading...</div>;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />

      <div className="container-app">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Dashboard</h1>
          <p className="text-gray-600">Welcome back! Here's an overview of your property</p>
        </div>

        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
            <p className="text-red-700">{error}</p>
          </div>
        )}

        {/* Statistics Grid */}
        {stats && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            {/* Total Units */}
            <div className="card p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-600 text-sm mb-1">Total Units</p>
                  <p className="text-3xl font-bold text-gray-900">{stats.total_units}</p>
                </div>
                <div className="bg-blue-100 p-3 rounded-full">
                  <svg className="w-6 h-6 text-blue-600" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M10.707 2.293a1 1 0 00-1.414 0l-7 7a1 1 0 001.414 1.414L4 10.414V17a1 1 0 001 1h2a1 1 0 001-1v-2a1 1 0 011-1h2a1 1 0 011 1v2a1 1 0 001 1h2a1 1 0 001-1v-6.586l.293.293a1 1 0 001.414-1.414l-7-7z" />
                  </svg>
                </div>
              </div>
            </div>

            {/* Occupied Units */}
            <div className="card p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-600 text-sm mb-1">Occupied</p>
                  <p className="text-3xl font-bold text-gray-900">{stats.occupied_units}</p>
                  <p className="text-xs text-gray-500 mt-1">{stats.occupancy_rate}%</p>
                </div>
                <div className="bg-green-100 p-3 rounded-full">
                  <svg className="w-6 h-6 text-green-600" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                </div>
              </div>
            </div>

            {/* Vacant Units */}
            <div className="card p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-600 text-sm mb-1">Vacant</p>
                  <p className="text-3xl font-bold text-gray-900">{stats.vacant_units}</p>
                </div>
                <div className="bg-yellow-100 p-3 rounded-full">
                  <svg className="w-6 h-6 text-yellow-600" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M5 9V7a1 1 0 011-1h8a1 1 0 011 1v2M5 9c0 1.657-2.239 3-5 3s-5-1.343-5-3m0 0h10m0 0c0 1.657 2.239 3 5 3s5-1.343 5-3m0 0V7a1 1 0 00-1-1h-8a1 1 0 00-1 1v2m9-3l2.707-2.707a1 1 0 00-1.414-1.414L15 4.586" />
                  </svg>
                </div>
              </div>
            </div>

            {/* Pending Charges */}
            <div className="card p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-600 text-sm mb-1">Pending Charges</p>
                  <p className="text-3xl font-bold text-gray-900">₦{(stats.total_pending_charges / 1000).toFixed(0)}K</p>
                </div>
                <div className="bg-red-100 p-3 rounded-full">
                  <svg className="w-6 h-6 text-red-600" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M4 4a2 2 0 00-2 2v4a2 2 0 002 2V6h10a2 2 0 00-2-2H4zm2 6a2 2 0 012-2h8a2 2 0 012 2v4a2 2 0 01-2 2H8a2 2 0 01-2-2v-4zm6 4a2 2 0 100-4 2 2 0 000 4z" clipRule="evenodd" />
                  </svg>
                </div>
              </div>
            </div>
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Recent Tenants */}
          {summary && summary.recent_occupants.length > 0 && (
            <div className="lg:col-span-2 card p-6">
              <h2 className="text-xl font-bold text-gray-900 mb-4">Recent Tenants</h2>
              <div className="space-y-3">
                {summary.recent_occupants.map((occupant) => (
                  <div key={occupant.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                    <div>
                      <p className="font-semibold text-gray-900">{occupant.occupied_by}</p>
                      <p className="text-sm text-gray-600">Unit {occupant.unit_no}</p>
                    </div>
                    {occupant.phone && <p className="text-sm text-gray-600">{occupant.phone}</p>}
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Quick Actions */}
          <div className="card p-6">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Quick Actions</h2>
            <div className="space-y-3">
              <a href="/tenants" className="btn-primary w-full text-center block">
                Manage Tenants
              </a>
              <a href="/units" className="btn-primary w-full text-center block">
                View Units
              </a>
              <a href="/charges" className="btn-primary w-full text-center block">
                Service Charges
              </a>
            </div>
          </div>
        </div>

        {/* Pending Charges */}
        {summary && summary.upcoming_payables.length > 0 && (
          <div className="mt-6 card p-6">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Pending Charges</h2>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-gray-200">
                    <th className="text-left py-2 px-4 text-gray-700 font-semibold">Unit</th>
                    <th className="text-left py-2 px-4 text-gray-700 font-semibold">Month</th>
                    <th className="text-left py-2 px-4 text-gray-700 font-semibold">Amount</th>
                    <th className="text-left py-2 px-4 text-gray-700 font-semibold">Status</th>
                  </tr>
                </thead>
                <tbody>
                  {summary.upcoming_payables.map((payable) => (
                    <tr key={payable.id} className="border-b border-gray-100 hover:bg-gray-50">
                      <td className="py-3 px-4 text-gray-900">{payable.unit_no}</td>
                      <td className="py-3 px-4 text-gray-900">{payable.month}</td>
                      <td className="py-3 px-4 text-gray-900">₦{payable.service_charge.toLocaleString()}</td>
                      <td className="py-3 px-4">
                        <span className="inline-block bg-red-100 text-red-800 text-xs px-2 py-1 rounded">
                          Pending
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
