import { useState, useEffect } from 'react';
import { Card } from '@/app/components/design-system/Card';
import { Button } from '@/app/components/design-system/Button';
import { Input } from '@/app/components/design-system/Input';
import { Dropdown } from '@/app/components/design-system/Dropdown';
import { Edit, Trash2, Loader2 } from 'lucide-react';
import { api, Service } from '@/lib/api';

export function ServicesPage() {
  // --- Local State ---
  const [services, setServices] = useState<Service[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  // Form State
  const [name, setName] = useState('');
  const [category, setCategory] = useState('Hair');
  const [price, setPrice] = useState('');
  const [cost, setCost] = useState('');
  const [duration, setDuration] = useState('30');
  const [isSubmitting, setIsSubmitting] = useState(false);

  // --- Fetch Logic ---
  const fetchServices = async () => {
    setIsLoading(true);
    try {
      const data = await api.getServices();
      setServices(data);
    } catch (error) {
      console.error("Failed to fetch services:", error);
      // Optional: Add toast notification here
    } finally {
      setIsLoading(false);
    }
  };

  // Initial Load
  useEffect(() => {
    fetchServices();
  }, []);

  // --- Create Logic ---
  const handleSaveService = async () => {
    if (!name || !price || !cost) {
      alert("Please fill in Name, Price, and Product Cost.");
      return;
    }

    setIsSubmitting(true);
    try {
      await api.createService({
        name,
        category,
        price: parseFloat(price),
        product_cost: parseFloat(cost),
        duration_min: parseInt(duration) || 30,
      });

      // Reset Form
      setName('');
      setPrice('');
      setCost('');
      setDuration('30');
      
      // Auto-refresh the list
      await fetchServices();
    } catch (error) {
      console.error("Failed to create service:", error);
      alert("Failed to save service. Ensure backend is running.");
    } finally {
      setIsSubmitting(false);
    }
  };

  // Helper: Profit Calculation
  const calculateProfit = (p: number, c: number) => (p - c).toFixed(2);

  // Categories based on your backend Enum
  const categories = ['Hair', 'Nails', 'Facial', 'Massage', 'Waxing'];

  return (
    <div className="p-6 space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-gray-800">Services Management</h1>
        <Button variant="primary" size="medium" onClick={fetchServices}>
          Refresh List
        </Button>
      </div>

      {/* Services Table */}
      <Card title="All Services">
        {isLoading ? (
          <div className="flex justify-center p-8">
            <Loader2 className="animate-spin text-gray-400" size={32} />
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b-2 border-gray-300">
                  <th className="text-left py-3 px-4 text-sm font-semibold text-gray-700">Service Name</th>
                  <th className="text-left py-3 px-4 text-sm font-semibold text-gray-700">Category</th>
                  <th className="text-right py-3 px-4 text-sm font-semibold text-gray-700">Price</th>
                  <th className="text-right py-3 px-4 text-sm font-semibold text-gray-700">Product Cost</th>
                  <th className="text-right py-3 px-4 text-sm font-semibold text-gray-700">Profit</th>
                  <th className="text-center py-3 px-4 text-sm font-semibold text-gray-700">Time (min)</th>
                  <th className="text-right py-3 px-4 text-sm font-semibold text-gray-700">Actions</th>
                </tr>
              </thead>
              <tbody>
                {services.length === 0 ? (
                  <tr>
                    <td colSpan={7} className="text-center py-8 text-gray-500">
                      No services found. Add your first service below.
                    </td>
                  </tr>
                ) : (
                  services.map((service) => (
                    <tr key={service.id} className="border-b border-gray-200 hover:bg-gray-50">
                      <td className="py-3 px-4 text-sm font-semibold text-gray-800">{service.name}</td>
                      <td className="py-3 px-4 text-sm">
                        <span className="px-2 py-1 bg-gray-100 border border-gray-300 text-gray-700 text-xs rounded-sm">
                          {service.category}
                        </span>
                      </td>
                      <td className="py-3 px-4 text-sm text-right text-gray-700">${service.price.toFixed(2)}</td>
                      <td className="py-3 px-4 text-sm text-right text-gray-700">${service.product_cost.toFixed(2)}</td>
                      <td className="py-3 px-4 text-sm text-right font-semibold text-green-700">
                        ${calculateProfit(service.price, service.product_cost)}
                      </td>
                      <td className="py-3 px-4 text-sm text-center text-gray-700">{service.duration_min}</td>
                      <td className="py-3 px-4 text-right">
                        <div className="flex justify-end gap-2">
                          <button className="p-2 hover:bg-gray-200 transition-colors rounded">
                            <Edit size={16} className="text-gray-600" />
                          </button>
                          <button className="p-2 hover:bg-gray-200 transition-colors rounded">
                            <Trash2 size={16} className="text-red-600" />
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </div>
        )}
      </Card>

      {/* Add/Edit Service Form */}
      <Card title="Add New Service">
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm text-gray-600 mb-2">Service Name</label>
            <Input 
              placeholder="e.g., Premium Haircut" 
              fullWidth 
              value={name}
              onChange={(e) => setName(e.target.value)}
            />
          </div>
          <div>
            <label className="block text-sm text-gray-600 mb-2">Category</label>
            <Dropdown 
              options={categories} 
              placeholder="Select category" 
              value={category}
              onChange={(val) => setCategory(val)}
            />
          </div>
          <div>
            <label className="block text-sm text-gray-600 mb-2">Price ($)</label>
            <Input 
              type="number" 
              placeholder="0.00" 
              fullWidth 
              value={price}
              onChange={(e) => setPrice(e.target.value)}
            />
          </div>
          <div>
            <label className="block text-sm text-gray-600 mb-2">Product Cost ($)</label>
            <Input 
              type="number" 
              placeholder="0.00" 
              fullWidth 
              value={cost}
              onChange={(e) => setCost(e.target.value)}
            />
          </div>
          <div>
            <label className="block text-sm text-gray-600 mb-2">Time (minutes)</label>
            <Input 
              type="number" 
              placeholder="30" 
              fullWidth 
              value={duration}
              onChange={(e) => setDuration(e.target.value)}
            />
          </div>
          <div>
            <label className="block text-sm text-gray-600 mb-2">Auto-Calculated Profit</label>
            <div className="border-2 border-gray-300 bg-gray-50 px-3 py-2 text-gray-800 font-semibold rounded">
              ${(parseFloat(price || '0') - parseFloat(cost || '0')).toFixed(2)}
            </div>
          </div>
        </div>
        <div className="flex gap-3 mt-4">
          <Button 
            variant="primary" 
            size="medium" 
            onClick={handleSaveService}
            disabled={isSubmitting}
          >
            {isSubmitting ? 'Saving...' : 'Save Service'}
          </Button>
          <Button variant="secondary" size="medium">Cancel</Button>
        </div>
      </Card>
    </div>
  );
}
