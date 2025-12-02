using Agri_Delivery.PageModels;
using Microsoft.Maui.Controls.Maps;
using Microsoft.Maui.Maps;

namespace Agri_Delivery.Pages;

public partial class DriverNavigationPage : ContentPage
{
	private readonly DriverNavigationViewModel _viewModel;

	public DriverNavigationPage(DriverNavigationViewModel viewModel)
	{
		InitializeComponent();
		BindingContext = viewModel;
		_viewModel = viewModel;
	}

	protected override void OnAppearing()
	{
		base.OnAppearing();
		
		// Center map on destination (example)
		var destination = new Location(14.7167, -17.4677); // Dakar area
		var mapSpan = MapSpan.FromCenterAndRadius(destination, Distance.FromKilometers(2));
		NavigationMap.MoveToRegion(mapSpan);
		
		// Add destination pin
		var pin = new Pin
		{
			Label = "Destination",
			Location = destination,
			Type = PinType.Place
		};
		NavigationMap.Pins.Add(pin);
	}
}
