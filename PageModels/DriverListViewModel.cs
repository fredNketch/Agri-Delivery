using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using Agri_Delivery.Services;
using Agri_Delivery.Models;
using System.Collections.ObjectModel;

namespace Agri_Delivery.PageModels;

public partial class DriverListViewModel : ObservableObject
{
    private readonly IDeliveryService _deliveryService;
    private readonly IAuthService _authService;

    [ObservableProperty]
    private ObservableCollection<Delivery> availableDeliveries;

    // Propriété de compatibilité pour les bindings
    public ObservableCollection<Delivery> Deliveries => AvailableDeliveries;

    public DriverListViewModel(IDeliveryService deliveryService, IAuthService authService)
    {
        _deliveryService = deliveryService;
        _authService = authService;
        AvailableDeliveries = new ObservableCollection<Delivery>();
    }

    [RelayCommand]
    private async Task LoadDataAsync()
    {
        var user = _authService.GetCurrentUser();
        if (user == null) return;

        var deliveries = await _deliveryService.GetDeliveriesForDriverAsync(user.Id);
        AvailableDeliveries.Clear();
        foreach (var d in deliveries)
        {
            if (d.Status != "Delivered")
            {
                AvailableDeliveries.Add(d);
            }
        }
    }

    [RelayCommand]
    private async Task SelectDeliveryAsync(Delivery delivery)
    {
        if (delivery == null) return;

        var navigationParameter = new Dictionary<string, object>
        {
            { "Delivery", delivery }
        };
        await Shell.Current.GoToAsync("navigation", navigationParameter);
    }

    // Alias pour compatibilité avec les bindings
    [RelayCommand]
    private async Task StartDeliveryAsync(Delivery delivery) => await SelectDeliveryAsync(delivery);
}
