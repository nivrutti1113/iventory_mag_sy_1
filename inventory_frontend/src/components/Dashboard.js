import React, { useState, useEffect } from 'react';
import axiosClient from '../api/axiosClient';

const Dashboard = () => {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await axiosClient.get('dashboard/');
      setDashboardData(response.data);
      setLoading(false);
    } catch (err) {
      setError('Failed to fetch dashboard data');
      setLoading(false);
    }
  };

  if (loading) return <div className="p-4">Loading...</div>;
  if (error) return <div className="p-4 text-red-500">{error}</div>;
  if (!dashboardData) return <div className="p-4">No data available</div>;

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-6">Dashboard</h1>
      
      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-500">Total Products</h3>
          <p className="text-3xl font-bold">{dashboardData.total_products}</p>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-500">Total Suppliers</h3>
          <p className="text-3xl font-bold">{dashboardData.total_suppliers}</p>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-500">Low Stock Items</h3>
          <p className="text-3xl font-bold text-red-500">{dashboardData.low_stock_count}</p>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-500">Total Stock Value</h3>
          <p className="text-3xl font-bold">${dashboardData.total_stock_value?.toFixed(2) || '0.00'}</p>
        </div>
      </div>
      
      {/* Financial Summary */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="bg-blue-50 p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-blue-700">Total Sales</h3>
          <p className="text-2xl font-bold">${dashboardData.total_sales?.toFixed(2) || '0.00'}</p>
        </div>
        
        <div className="bg-green-50 p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-green-700">Total Purchases</h3>
          <p className="text-2xl font-bold">${dashboardData.total_purchases?.toFixed(2) || '0.00'}</p>
        </div>
        
        <div className="bg-purple-50 p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-purple-700">Profit</h3>
          <p className="text-2xl font-bold">${dashboardData.profit?.toFixed(2) || '0.00'}</p>
        </div>
      </div>
      
      {/* Recent Transactions */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-4">Recent Sales</h3>
          <div className="space-y-3">
            {dashboardData.recent_sales && dashboardData.recent_sales.length > 0 ? (
              dashboardData.recent_sales.map(sale => (
                <div key={sale.id} className="border-b pb-2">
                  <p className="font-medium">{sale.product_name}</p>
                  <div className="flex justify-between text-sm text-gray-600">
                    <span>Quantity: {sale.quantity}</span>
                    <span>${(sale.unit_price * sale.quantity).toFixed(2)}</span>
                  </div>
                  <p className="text-xs text-gray-500">{new Date(sale.created_at).toLocaleDateString()}</p>
                </div>
              ))
            ) : (
              <p>No recent sales</p>
            )}
          </div>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-4">Recent Purchases</h3>
          <div className="space-y-3">
            {dashboardData.recent_purchases && dashboardData.recent_purchases.length > 0 ? (
              dashboardData.recent_purchases.map(purchase => (
                <div key={purchase.id} className="border-b pb-2">
                  <p className="font-medium">{purchase.product_name}</p>
                  <div className="flex justify-between text-sm text-gray-600">
                    <span>Quantity: {purchase.quantity}</span>
                    <span>${(purchase.unit_cost * purchase.quantity).toFixed(2)}</span>
                  </div>
                  <p className="text-xs text-gray-500">{new Date(purchase.created_at).toLocaleDateString()}</p>
                </div>
              ))
            ) : (
              <p>No recent purchases</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;