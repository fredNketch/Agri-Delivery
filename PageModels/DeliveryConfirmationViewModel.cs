using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using Agri_Delivery.Models;
using Agri_Delivery.Services;

namespace Agri_Delivery.PageModels;

[QueryProperty(nameof(Delivery), "Delivery")]
public partial class DeliveryConfirmationViewModel : ObservableObject
{
    private readonly IDeliveryService _deliveryService;

    [ObservableProperty]
    private Delivery delivery;

    [ObservableProperty]
    private ImageSource proofImage;

    public bool HasProofImage => ProofImage != null;

    public bool ShowPlaceholder => !HasProofImage;

    public DeliveryConfirmationViewModel(IDeliveryService deliveryService)
    {
        _deliveryService = deliveryService;
    }

    partial void OnProofImageChanged(ImageSource value)
    {
        OnPropertyChanged(nameof(HasProofImage));
        OnPropertyChanged(nameof(ShowPlaceholder));
    }

    [RelayCommand]
    private async Task CapturePhotoAsync()
    {
        if (MediaPicker.Default.IsCaptureSupported)
        {
            FileResult photo = await MediaPicker.Default.CapturePhotoAsync();
            if (photo != null)
            {
                // save the file into local storage
                string localFilePath = Path.Combine(FileSystem.CacheDirectory, photo.FileName);
                using Stream sourceStream = await photo.OpenReadAsync();
                using FileStream localFileStream = File.OpenWrite(localFilePath);
                await sourceStream.CopyToAsync(localFileStream);

                ProofImage = ImageSource.FromFile(localFilePath);
            }
        }
    }

    [RelayCommand]
    private async Task ConfirmDeliveryAsync()
    {
        if (Delivery == null) return;
        await _deliveryService.ConfirmDeliveryAsync(Delivery.Id);
        await Shell.Current.GoToAsync("driverlist");
    }
}
