using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using Agri_Delivery.Services;

namespace Agri_Delivery.PageModels;

public partial class RegisterViewModel : ObservableObject
{
    private readonly IAuthService _authService;

    [ObservableProperty]
    private string name;

    [ObservableProperty]
    private string email;

    [ObservableProperty]
    private string password;

    [ObservableProperty]
    private string role = "Client"; // Default

    [ObservableProperty]
    private string selectedRole = "Client";

    [ObservableProperty]
    private string errorMessage;

    public bool HasError => !string.IsNullOrWhiteSpace(ErrorMessage);

    public List<string> Roles { get; } = new List<string> { "Client", "Driver" };

    partial void OnSelectedRoleChanged(string value)
    {
        Role = value;
    }

    partial void OnErrorMessageChanged(string value)
    {
        OnPropertyChanged(nameof(HasError));
    }

    public RegisterViewModel(IAuthService authService)
    {
        _authService = authService;
    }

    [RelayCommand]
    private async Task RegisterAsync()
    {
        ErrorMessage = string.Empty;
        if (string.IsNullOrWhiteSpace(Name) || string.IsNullOrWhiteSpace(Email) || string.IsNullOrWhiteSpace(Password))
        {
            ErrorMessage = "Please fill all fields.";
            return;
        }

        var user = await _authService.RegisterAsync(Name, Email, Password, Role);
        if (user != null)
        {
             if (user.Role == "Client")
            {
                await Shell.Current.GoToAsync("clientdashboard");
            }
            else if (user.Role == "Driver")
            {
                await Shell.Current.GoToAsync("driverlist");
            }
        }
        else
        {
            ErrorMessage = "Registration failed.";
        }
    }

    [RelayCommand]
    private async Task GoToLoginAsync()
    {
        await Shell.Current.GoToAsync("login");
    }

    // Alias pour compatibilité avec les bindings
    [RelayCommand]
    private async Task NavigateToLoginAsync() => await GoToLoginAsync();
}
