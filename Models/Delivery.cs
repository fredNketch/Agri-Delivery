namespace Agri_Delivery.Models;

public class Delivery
{
    public string Id { get; set; }
    public string ClientId { get; set; }
    public string DriverId { get; set; }
    public string PickupAddress { get; set; }
    public string DeliveryAddress { get; set; }
    public string Status { get; set; } // "Pending", "InTransit", "Delivered"
    public string CurrentLocation { get; set; } // Mock coordinates "lat,long"
    public string OrderDetails { get; set; }
    public string ClientName { get; set; }
    public string ClientPhone { get; set; }
    public string DriverPhone { get; set; }

    // Propriété calculée pour compatibilité avec les bindings
    public string Addresses => DeliveryAddress ?? PickupAddress ?? "Address not available";
}
