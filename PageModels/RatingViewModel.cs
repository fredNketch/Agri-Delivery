using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using Agri_Delivery.Models;
using Agri_Delivery.Services;

namespace Agri_Delivery.PageModels;

[QueryProperty(nameof(Delivery), "Delivery")]
public partial class RatingViewModel : ObservableObject
{
    private readonly IDeliveryService _deliveryService;

    [ObservableProperty]
    private Delivery delivery;

    [ObservableProperty]
    private int rating;

    [ObservableProperty]
    private string comment;

    public RatingViewModel(IDeliveryService deliveryService)
    {
        _deliveryService = deliveryService;
    }

    [RelayCommand]
    private void SetRating(int value)
    {
        Rating = value;
    }

    [RelayCommand]
    private async Task SubmitRatingAsync()
    {
        if (Delivery == null) return;
        await _deliveryService.RateDeliveryAsync(Delivery.Id, Rating, Comment);
        await Shell.Current.GoToAsync("clientdashboard");
    }
}
