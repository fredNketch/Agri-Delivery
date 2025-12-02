using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using Agri_Delivery.Services;
using Agri_Delivery.Models;
using System.Collections.ObjectModel;

namespace Agri_Delivery.PageModels;

public partial class ClientDashboardViewModel : ObservableObject
{
    private readonly IDeliveryService _deliveryService;
    private readonly IAuthService _authService;

    [ObservableProperty]
    private ObservableCollection<Delivery> activeDeliveries;

    [ObservableProperty]
    private ObservableCollection<Delivery> pastDeliveries;

    public ClientDashboardViewModel(IDeliveryService deliveryService, IAuthService authService)
    {
        _deliveryService = deliveryService;
        _authService = authService;
        ActiveDeliveries = new ObservableCollection<Delivery>();
        PastDeliveries = new ObservableCollection<Delivery>();
    }

    [RelayCommand]
    private async Task LoadDataAsync()
    {
        var user = _authService.GetCurrentUser();
        if (user == null) return;

        var deliveries = await _deliveryService.GetDeliveriesForClientAsync(user.Id);
        
        ActiveDeliveries.Clear();
        PastDeliveries.Clear();

        foreach (var d in deliveries)
        {
            if (d.Status == "Delivered")
                PastDeliveries.Add(d);
            else
                ActiveDeliveries.Add(d);
        }
    }

    [RelayCommand]
    private async Task TrackOrderAsync(Delivery delivery)
    {
        if (delivery == null) return;
        
        var navigationParameter = new Dictionary<string, object>
        {
            { "Delivery", delivery }
        };
        await Shell.Current.GoToAsync("map", navigationParameter);
    }

    // Alias pour compatibilité avec les bindings
    [RelayCommand]
    private async Task TrackDeliveryAsync(Delivery delivery) => await TrackOrderAsync(delivery);
}
