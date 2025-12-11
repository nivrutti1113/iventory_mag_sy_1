import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import axiosClient from '../api/axiosClient';

const PurchaseSaleForm = ({ type }) => {
  const navigate = useNavigate();
  const isPurchase = type === 'purchase';
  const title = isPurchase ? 'Add Purchase Order' : 'Add Sales Order';
  const apiEndpoint = isPurchase ? 'purchase/create/' : 'sale/create/';
  
  const [products, setProducts] = useState([]);
  const [suppliers, setSuppliers] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [formData, setFormData] = useState({
    product_id: '',
    supplier_id: '',
    quantity: '',
    unit_price: '', // For sales
    unit_cost: '',  // For purchases
    invoice_id: '',
    date: new Date().toISOString().split('T')[0]
  });

  useEffect(() => {
    fetchProducts();
    if (isPurchase) {
      fetchSuppliers();
    }
  }, [isPurchase]);

  const fetchProducts = async () => {
    try {
      const response = await axiosClient.get('products/');
      setProducts(response.data);
    } catch (err) {
      console.error('Failed to fetch products', err);
    }
  };

  const fetchSuppliers = async () => {
    try {
      const response = await axiosClient.get('suppliers/');
      setSuppliers(response.data);
    } catch (err) {
      console.error('Failed to fetch suppliers', err);
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      // Prepare data for submission
      const submitData = {
        ...formData,
        unit_price: isPurchase ? undefined : formData.unit_price,
        unit_cost: isPurchase ? formData.unit_cost : undefined
      };
      
      await axiosClient.post(apiEndpoint, submitData);
      navigate(isPurchase ? '/purchases' : '/sales');
    } catch (err) {
      setError(err.response?.data?.detail || err.response?.data?.error || 'Failed to create order');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-6">{title}</h1>
      
      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-6">
          {error}
        </div>
      )}

      <div className="bg-white p-6 rounded-lg shadow">
        <form onSubmit={handleSubmit}>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Product *
              </label>
              <select
                name="product_id"
                value={formData.product_id}
                onChange={handleChange}
                required
                className="w-full border rounded px-4 py-2"
              >
                <option value="">Select Product</option>
                {products.map(product => (
                  <option key={product.id} value={product.id}>
                    {product.name} (Stock: {product.stock})
                  </option>
                ))}
              </select>
            </div>

            {isPurchase && (
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Supplier *
                </label>
                <select
                  name="supplier_id"
                  value={formData.supplier_id}
                  onChange={handleChange}
                  required
                  className="w-full border rounded px-4 py-2"
                >
                  <option value="">Select Supplier</option>
                  {suppliers.map(supplier => (
                    <option key={supplier.id} value={supplier.id}>
                      {supplier.name}
                    </option>
                  ))}
                </select>
              </div>
            )}

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Quantity *
              </label>
              <input
                type="number"
                name="quantity"
                value={formData.quantity}
                onChange={handleChange}
                min="1"
                required
                className="w-full border rounded px-4 py-2"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {isPurchase ? 'Unit Cost *' : 'Unit Price *'}
              </label>
              <input
                type="number"
                name={isPurchase ? "unit_cost" : "unit_price"}
                value={isPurchase ? formData.unit_cost : formData.unit_price}
                onChange={handleChange}
                step="0.01"
                min="0"
                required
                className="w-full border rounded px-4 py-2"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Invoice ID
              </label>
              <input
                type="text"
                name="invoice_id"
                value={formData.invoice_id}
                onChange={handleChange}
                className="w-full border rounded px-4 py-2"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Date
              </label>
              <input
                type="date"
                name="date"
                value={formData.date}
                onChange={handleChange}
                className="w-full border rounded px-4 py-2"
              />
            </div>
          </div>

          <div className="mt-6 flex justify-end space-x-3">
            <button
              type="button"
              onClick={() => navigate(isPurchase ? '/purchases' : '/sales')}
              className="px-4 py-2 border border-gray-300 rounded text-gray-700 hover:bg-gray-50"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 disabled:opacity-50"
            >
              {loading ? `Creating ${type}...` : `Create ${type}`}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default PurchaseSaleForm;