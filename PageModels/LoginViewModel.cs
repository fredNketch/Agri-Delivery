using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using Agri_Delivery.Services;
using Agri_Delivery.Models;
using Microsoft.Maui.Controls;

namespace Agri_Delivery.PageModels;

public partial class LoginViewModel : ObservableObject
{
    private readonly IAuthService _authService;

    [ObservableProperty]
    private string email;

    [ObservableProperty]
    private string password;

    [ObservableProperty]
    private string errorMessage;

    public bool HasError => !string.IsNullOrWhiteSpace(ErrorMessage);

    public LoginViewModel(IAuthService authService)
    {
        _authService = authService;
    }

    partial void OnErrorMessageChanged(string value)
    {
        OnPropertyChanged(nameof(HasError));
    }

    [RelayCommand]
    private async Task LoginAsync()
    {
        try
        {
            ErrorMessage = string.Empty;
            if (string.IsNullOrWhiteSpace(Email) || string.IsNullOrWhiteSpace(Password))
            {
                ErrorMessage = "Veuillez remplir tous les champs.";
                return;
            }

            var user = await _authService.LoginAsync(Email, Password);
            if (user != null)
            {
                // Navigate based on role
                try
                {
                    // Utiliser une route relative (sans //) car les routes globales ne peuvent pas être la seule page sur la pile
                    string route = user.Role == "Client" ? "clientdashboard" : "driverlist";
                    
                    if (Shell.Current != null)
                    {
                        await Shell.Current.GoToAsync(route);
                    }
                    else
                    {
                        ErrorMessage = "Shell.Current est null";
                    }
                }
                catch (Exception navEx)
                {
                    ErrorMessage = $"Erreur de navigation: {navEx.GetType().Name} - {navEx.Message}";
                }
            }
            else
            {
                ErrorMessage = "Identifiants invalides.";
            }
        }
        catch (Exception ex)
        {
            ErrorMessage = $"Erreur: {ex.Message}";
        }
    }

    [RelayCommand]
    private async Task GoToRegisterAsync()
    {
        await Shell.Current.GoToAsync("register");
    }

    // Alias pour compatibilité avec les bindings
    [RelayCommand]
    private async Task NavigateToRegisterAsync() => await GoToRegisterAsync();
}
