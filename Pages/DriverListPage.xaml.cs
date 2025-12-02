using Agri_Delivery.PageModels;

namespace Agri_Delivery.Pages;

public partial class DriverListPage : ContentPage
{
	private readonly DriverListViewModel _viewModel;

	public DriverListPage(DriverListViewModel viewModel)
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
