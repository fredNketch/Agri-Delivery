using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using Agri_Delivery.Models;
using Agri_Delivery.Services;
using Microsoft.Maui.ApplicationModel.Communication;

namespace Agri_Delivery.PageModels;

[QueryProperty(nameof(Delivery), "Delivery")]
public partial class DeliveryMapViewModel : ObservableObject
{
    private readonly IDeliveryService _deliveryService;

    [ObservableProperty]
    private Delivery delivery;

    [ObservableProperty]
    private string statusMessage;

    [ObservableProperty]
    private double driverLatitude;

    [ObservableProperty]
    private double driverLongitude;

    [ObservableProperty]
    private string currentLocation;

    public DeliveryMapViewModel(IDeliveryService deliveryService)
    {
        _deliveryService = deliveryService;
    }

    partial void OnDeliveryChanged(Delivery value)
    {
        if (value != null)
        {
            StatusMessage = $"Status: {value.Status}";
            CurrentLocation = value.CurrentLocation ?? "Location not available";
            // Parse location for demo
            if (!string.IsNullOrEmpty(value.CurrentLocation))
            {
                var parts = value.CurrentLocation.Split(',');
                if (parts.Length == 2 && double.TryParse(parts[0], out double lat) && double.TryParse(parts[1], out double lon))
                {
                    DriverLatitude = lat;
                    DriverLongitude = lon;
                }
            }
        }
    }

    [RelayCommand]
    private async Task RefreshLocationAsync()
    {
        if (Delivery == null) return;
        var updatedDelivery = await _deliveryService.GetDeliveryByIdAsync(Delivery.Id);
        Delivery = updatedDelivery;
    }

    [RelayCommand]
    private async Task ContactDriverAsync()
    {
        if (Delivery == null) return;
        // Simuler un appel téléphonique au livreur
        if (PhoneDialer.Default.IsSupported)
        {
            PhoneDialer.Default.Open(Delivery.DriverPhone ?? "");
        }
    }
}
