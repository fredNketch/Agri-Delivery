using Agri_Delivery.PageModels;

namespace Agri_Delivery.Pages;

public partial class RegisterPage : ContentPage
{
	private readonly RegisterViewModel _viewModel;
	
	public RegisterPage(RegisterViewModel viewModel)
	{
		InitializeComponent();
		BindingContext = viewModel;
		_viewModel = viewModel;
		
		// Set default role to Client
		_viewModel.SelectedRole = "Client";
		UpdateRoleSelection();
	}

	private void OnClientTapped(object sender, EventArgs e)
	{
		_viewModel.SelectedRole = "Client";
		UpdateRoleSelection();
	}

	private void OnDriverTapped(object sender, EventArgs e)
	{
		_viewModel.SelectedRole = "Driver";
		UpdateRoleSelection();
	}

	private void UpdateRoleSelection()
	{
		if (_viewModel.SelectedRole == "Client")
		{
			ClientBorder.BackgroundColor = Color.FromArgb("#E6F7FF");
			ClientBorder.Stroke = Color.FromArgb("#5C913B");
			ClientBorder.StrokeThickness = 2;
			
			DriverBorder.BackgroundColor = Color.FromArgb("#F0F4F8");
			DriverBorder.Stroke = Color.FromArgb("#CBD5E0");
			DriverBorder.StrokeThickness = 1;
		}
		else
		{
			DriverBorder.BackgroundColor = Color.FromArgb("#FFF3E6");
			DriverBorder.Stroke = Color.FromArgb("#FF8C42");
			DriverBorder.StrokeThickness = 2;
			
			ClientBorder.BackgroundColor = Color.FromArgb("#F0F4F8");
			ClientBorder.Stroke = Color.FromArgb("#CBD5E0");
			ClientBorder.StrokeThickness = 1;
		}
	}
}
