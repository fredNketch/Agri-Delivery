using Android.App;
using Android.Content.PM;
using Android.OS;
using Android.Views;
using Microsoft.Maui.Controls.PlatformConfiguration;
using Microsoft.Maui.Controls.PlatformConfiguration.AndroidSpecific;

namespace Agri_Delivery
{
    [Activity(Theme = "@style/Maui.SplashTheme", MainLauncher = true, LaunchMode = LaunchMode.SingleTop, ConfigurationChanges = ConfigChanges.ScreenSize | ConfigChanges.Orientation | ConfigChanges.UiMode | ConfigChanges.ScreenLayout | ConfigChanges.SmallestScreenSize | ConfigChanges.Density)]
    public class MainActivity : MauiAppCompatActivity
    {
        protected override void OnCreate(Bundle? savedInstanceState)
        {
            base.OnCreate(savedInstanceState);

            // Masquer les barres système (status bar et navigation bar)
            EnableEdgeToEdge();
            
            // Configurer la navigation gestuelle native Android
            ConfigureGestureNavigation();
        }

        private void EnableEdgeToEdge()
        {
            // Masquer les barres système pour un mode immersif
            // Utiliser SystemUiFlags pour toutes les versions (compatible avec Android 5.0+)
            Window.SetFlags(WindowManagerFlags.LayoutNoLimits, WindowManagerFlags.LayoutNoLimits);
            
            var decorView = Window.DecorView;
            var uiOptions = SystemUiFlags.LayoutStable |
                           SystemUiFlags.LayoutFullscreen |
                           SystemUiFlags.LayoutHideNavigation |
                           SystemUiFlags.HideNavigation |
                           SystemUiFlags.Fullscreen |
                           SystemUiFlags.ImmersiveSticky;
            decorView.SystemUiFlags = uiOptions;

            // Pour Android 11+ (API 30+), utiliser également SetDecorFitsSystemWindows
            if (Build.VERSION.SdkInt >= BuildVersionCodes.R)
            {
                Window.SetDecorFitsSystemWindows(false);
            }
        }

        private void ConfigureGestureNavigation()
        {
            // Activer la navigation gestuelle pour toute l'application
            Microsoft.Maui.Controls.Application.Current?.On<Microsoft.Maui.Controls.PlatformConfiguration.Android>()
                .UseWindowSoftInputModeAdjust(WindowSoftInputModeAdjust.Resize);
        }

        public override void OnWindowFocusChanged(bool hasFocus)
        {
            base.OnWindowFocusChanged(hasFocus);
            
            if (hasFocus)
            {
                // Maintenir les barres masquées quand la fenêtre reprend le focus
                EnableEdgeToEdge();
            }
        }

        protected override void OnResume()
        {
            base.OnResume();
            // Réappliquer le mode immersif après la reprise
            EnableEdgeToEdge();
        }
    }
}
