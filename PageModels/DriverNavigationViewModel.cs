using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using Agri_Delivery.Models;
using Agri_Delivery.Services;
using Microsoft.Maui.ApplicationModel.Communication;

namespace Agri_Delivery.PageModels;

[QueryProperty(nameof(Delivery), "Delivery")]
public partial class DriverNavigationViewModel : ObservableObject
{
    private readonly IDeliveryService _deliveryService;

    [ObservableProperty]
    private Delivery delivery;

    [ObservableProperty]
    private string statusMessage;

    public DriverNavigationViewModel(IDeliveryService deliveryService)
    {
        _deliveryService = deliveryService;
    }

    partial void OnDeliveryChanged(Delivery value)
    {
        if (value != null)
        {
            StatusMessage = $"Navigating to: {value.DeliveryAddress}";
        }
    }

    [RelayCommand]
    private async Task StartDeliveryAsync()
    {
        if (Delivery == null) return;
        await _deliveryService.UpdateDeliveryStatusAsync(Delivery.Id, "InTransit");
        StatusMessage = "Status: In Transit";
        // Simulate location updates here if needed
    }

    [RelayCommand]
    private async Task CallClientAsync()
    {
        if (Delivery == null) return;
        // Simuler un appel téléphonique
        if (PhoneDialer.Default.IsSupported)
        {
            PhoneDialer.Default.Open(Delivery.ClientPhone ?? "");
        }
    }

    [RelayCommand]
    private async Task MarkArrivedAsync()
    {
        if (Delivery == null) return;
        await _deliveryService.UpdateDeliveryStatusAsync(Delivery.Id, "Arrived");
        StatusMessage = "Status: Arrived at destination";
    }

    [RelayCommand]
    private async Task NavigateToConfirmationAsync()
    {
        if (Delivery == null) return;
        var navigationParameter = new Dictionary<string, object>
        {
            { "Delivery", Delivery }
        };
        await Shell.Current.GoToAsync("confirmation", navigationParameter);
    }
}
