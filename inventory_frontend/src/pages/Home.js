import React from 'react';

const Home = () => {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center">
      <div className="max-w-4xl w-full text-center p-8">
        <h1 className="text-4xl font-bold text-gray-800 mb-6">Inventory Management System</h1>
        <p className="text-xl text-gray-600 mb-8">
          Manage your products, suppliers, purchases, and sales with ease
        </p>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mt-12">
          <div className="bg-white p-6 rounded-lg shadow">
            <h2 className="text-2xl font-semibold mb-4">Products</h2>
            <p className="text-gray-600 mb-4">Track and manage all your inventory items</p>
            <ul className="text-left text-gray-600 space-y-2">
              <li>• Add new products</li>
              <li>• Update stock levels</li>
              <li>• Set low stock alerts</li>
            </ul>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow">
            <h2 className="text-2xl font-semibold mb-4">Orders</h2>
            <p className="text-gray-600 mb-4">Handle purchases and sales efficiently</p>
            <ul className="text-left text-gray-600 space-y-2">
              <li>• Record purchase orders</li>
              <li>• Process sales transactions</li>
              <li>• Track invoice history</li>
            </ul>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow">
            <h2 className="text-2xl font-semibold mb-4">Analytics</h2>
            <p className="text-gray-600 mb-4">Gain insights from your data</p>
            <ul className="text-left text-gray-600 space-y-2">
              <li>• View sales reports</li>
              <li>• Monitor profit margins</li>
              <li>• Track inventory value</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Home;