using Agri_Delivery.PageModels;

namespace Agri_Delivery.Pages;

public partial class DeliveryConfirmationPage : ContentPage
{
	public DeliveryConfirmationPage(DeliveryConfirmationViewModel viewModel)
	{
		InitializeComponent();
		BindingContext = viewModel;
	}

	private async void OnBackClicked(object sender, EventArgs e)
	{
		await Shell.Current.GoToAsync("..");
	}
}
