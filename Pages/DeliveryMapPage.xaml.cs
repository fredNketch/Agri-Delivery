using Agri_Delivery.PageModels;
using Microsoft.Maui.Controls.Maps;
using Microsoft.Maui.Maps;

namespace Agri_Delivery.Pages;

public partial class DeliveryMapPage : ContentPage
{
	private readonly DeliveryMapViewModel _viewModel;

	public DeliveryMapPage(DeliveryMapViewModel viewModel)
	{
		InitializeComponent();
		BindingContext = viewModel;
		_viewModel = viewModel;
	}

	protected override void OnAppearing()
	{
		base.OnAppearing();
		
		// Center map on delivery location (example coordinates)
		if (_viewModel.Delivery != null)
		{
			// Default to a location - in real app, parse from delivery address
			var centerLocation = new Location(14.6937, -17.4441); // Dakar, Senegal
			var mapSpan = MapSpan.FromCenterAndRadius(centerLocation, Distance.FromKilometers(5));
			DeliveryMap.MoveToRegion(mapSpan);
			
			// Add pins for pickup and delivery
			var pickupPin = new Pin
			{
				Label = "Point de collecte",
				Location = new Location(14.6937, -17.4441),
				Type = PinType.Place
			};
			DeliveryMap.Pins.Add(pickupPin);
			
			var deliveryPin = new Pin
			{
				Label = "Destination",
				Location = new Location(14.7167, -17.4677),
				Type = PinType.Place
			};
			DeliveryMap.Pins.Add(deliveryPin);
		}
	}

	private async void OnBackClicked(object sender, EventArgs e)
	{
		await Shell.Current.GoToAsync("..");
	}
}
