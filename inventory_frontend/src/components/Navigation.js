import React from 'react';
import { Link, useNavigate } from 'react-router-dom';

const Navigation = ({ user, onLogout }) => {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    onLogout();
    navigate('/login');
  };

  return (
    <nav className="bg-gray-800 text-white p-4">
      <div className="container mx-auto flex justify-between items-center">
        <Link to="/" className="text-xl font-bold">Inventory Manager</Link>
        
        <div className="flex space-x-4">
          <Link to="/" className="hover:text-gray-300">Dashboard</Link>
          <Link to="/products" className="hover:text-gray-300">Products</Link>
          <Link to="/suppliers" className="hover:text-gray-300">Suppliers</Link>
          <Link to="/purchases" className="hover:text-gray-300">Purchases</Link>
          <Link to="/sales" className="hover:text-gray-300">Sales</Link>
          
          {user && (
            <div className="flex items-center space-x-4">
              <span>Welcome, {user.username} ({user.role})</span>
              <button 
                onClick={handleLogout}
                className="bg-red-500 hover:bg-red-600 px-4 py-2 rounded"
              >
                Logout
              </button>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
};

export default Navigation;