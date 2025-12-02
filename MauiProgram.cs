using CommunityToolkit.Maui;
using Microsoft.Extensions.Logging;
using Syncfusion.Maui.Toolkit.Hosting;
using Agri_Delivery.Services;
using Agri_Delivery.PageModels;
using Agri_Delivery.Pages;

namespace Agri_Delivery
{
    public static class MauiProgram
    {
        public static MauiApp CreateMauiApp()
        {
            var builder = MauiApp.CreateBuilder();
            builder
                .UseMauiApp<App>()
                .UseMauiMaps() // Added UseMauiMaps()
                .UseMauiCommunityToolkit()
                .ConfigureSyncfusionToolkit()
                .ConfigureMauiHandlers(handlers =>
                {
#if IOS || MACCATALYST
    				handlers.AddHandler<Microsoft.Maui.Controls.CollectionView, Microsoft.Maui.Controls.Handlers.Items2.CollectionViewHandler2>();
#endif
                })
                .ConfigureFonts(fonts =>
                {
                    fonts.AddFont("OpenSans-Regular.ttf", "OpenSansRegular");
                    fonts.AddFont("OpenSans-Semibold.ttf", "OpenSansSemibold");
                    fonts.AddFont("SegoeUI-Semibold.ttf", "SegoeSemibold");
                    fonts.AddFont("FluentSystemIcons-Regular.ttf", FluentUI.FontFamily);
                });

#if DEBUG
    		builder.Logging.AddDebug();
    		builder.Services.AddLogging(configure => configure.AddDebug());
#endif

            builder.Services.AddSingleton<IAuthService, AuthService>();
            builder.Services.AddSingleton<IDeliveryService, DeliveryService>();

            builder.Services.AddTransient<LoginViewModel>();
            builder.Services.AddTransient<LoginPage>();

            builder.Services.AddTransient<RegisterViewModel>();
            builder.Services.AddTransient<RegisterPage>();

            builder.Services.AddTransient<ClientDashboardViewModel>();
            builder.Services.AddTransient<ClientDashboardPage>();

            builder.Services.AddTransient<DeliveryMapViewModel>();
            builder.Services.AddTransient<DeliveryMapPage>();

            builder.Services.AddTransient<DriverListViewModel>();
            builder.Services.AddTransient<DriverListPage>();

            builder.Services.AddTransient<DriverNavigationViewModel>();
            builder.Services.AddTransient<DriverNavigationPage>();

            builder.Services.AddTransient<DeliveryConfirmationViewModel>();
            builder.Services.AddTransient<DeliveryConfirmationPage>();

            builder.Services.AddTransient<RatingViewModel>();
            builder.Services.AddTransient<RatingPage>();

            return builder.Build();
        }
    }
}
