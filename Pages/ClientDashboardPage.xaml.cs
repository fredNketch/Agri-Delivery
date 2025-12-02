using Agri_Delivery.PageModels;

namespace Agri_Delivery.Pages;

public partial class ClientDashboardPage : ContentPage
{
	private readonly ClientDashboardViewModel _viewModel;

	public ClientDashboardPage(ClientDashboardViewModel viewModel)
	{
		InitializeComponent();
		BindingContext = viewModel;
		_viewModel = viewModel;
	}

	protected override void OnAppearing()
	{
		base.OnAppearing();
		_viewModel.LoadDataCommand.Execute(null);
	}
}
