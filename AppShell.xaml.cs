using Agri_Delivery.Pages;
using Microsoft.Maui.Controls;

namespace Agri_Delivery;

public partial class AppShell : Shell
{
	public AppShell()
	{
		InitializeComponent();

        // Enregistrer TOUTES les routes explicitement
        // C'est la seule façon de garantir qu'elles soient accessibles avec //route
        Routing.RegisterRoute("login", typeof(LoginPage));
        Routing.RegisterRoute("register", typeof(RegisterPage));
        Routing.RegisterRoute("clientdashboard", typeof(ClientDashboardPage));
        Routing.RegisterRoute("driverlist", typeof(DriverListPage));
        
        // Routes pour les pages modales/secondaires
        Routing.RegisterRoute("map", typeof(DeliveryMapPage));
        Routing.RegisterRoute("navigation", typeof(DriverNavigationPage));
        Routing.RegisterRoute("confirmation", typeof(DeliveryConfirmationPage));
        Routing.RegisterRoute("rating", typeof(RatingPage));

        // Masquer la barre de navigation par défaut sur toutes les pages
        Shell.SetNavBarIsVisible(this, false);
    }
}
