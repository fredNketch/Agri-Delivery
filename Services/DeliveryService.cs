using Agri_Delivery.Models;

namespace Agri_Delivery.Services;

public interface IDeliveryService
{
    Task<List<Delivery>> GetDeliveriesForDriverAsync(string driverId);
    Task<List<Delivery>> GetDeliveriesForClientAsync(string clientId);
    Task<Delivery> GetDeliveryByIdAsync(string deliveryId);
    Task UpdateDeliveryStatusAsync(string deliveryId, string status);
    Task ConfirmDeliveryAsync(string deliveryId);
    Task RateDeliveryAsync(string deliveryId, int rating, string comment);
}

public class DeliveryService : IDeliveryService
{
    private List<Delivery> _deliveries = new List<Delivery>();

    public DeliveryService()
    {
        // Seed some deliveries
        _deliveries.Add(new Delivery
        {
            Id = "101",
            ClientId = "1",
            DriverId = "2",
            PickupAddress = "Farm A, Route 66",
            DeliveryAddress = "123 Main St, City",
            Status = "Pending",
            OrderDetails = "Vegetable Basket XL",
            ClientName = "Client One",
            ClientPhone = "555-0101",
            CurrentLocation = "48.8566,2.3522"
        });
        
        _deliveries.Add(new Delivery
        {
            Id = "102",
            ClientId = "1",
            DriverId = null, // Unassigned
            PickupAddress = "Farm B, Route 99",
            DeliveryAddress = "456 Oak Ave, Town",
            Status = "Pending",
            OrderDetails = "Fruit Basket S",
            ClientName = "Client One",
            ClientPhone = "555-0101",
            CurrentLocation = "48.8566,2.3522"
        });
    }

    public async Task<List<Delivery>> GetDeliveriesForDriverAsync(string driverId)
    {
        await Task.Delay(500);
        // For demo, return all deliveries or those assigned to this driver
        return _deliveries.Where(d => d.DriverId == driverId || d.DriverId == null).ToList();
    }

    public async Task<List<Delivery>> GetDeliveriesForClientAsync(string clientId)
    {
        await Task.Delay(500);
        return _deliveries.Where(d => d.ClientId == clientId).ToList();
    }

    public async Task<Delivery> GetDeliveryByIdAsync(string deliveryId)
    {
        await Task.Delay(200);
        return _deliveries.FirstOrDefault(d => d.Id == deliveryId);
    }

    public async Task UpdateDeliveryStatusAsync(string deliveryId, string status)
    {
        await Task.Delay(500);
        var delivery = _deliveries.FirstOrDefault(d => d.Id == deliveryId);
        if (delivery != null)
        {
            delivery.Status = status;
        }
    }

    public async Task ConfirmDeliveryAsync(string deliveryId)
    {
        await UpdateDeliveryStatusAsync(deliveryId, "Delivered");
    }

    public async Task RateDeliveryAsync(string deliveryId, int rating, string comment)
    {
        await Task.Delay(500);
        // Save rating logic here
    }
}
