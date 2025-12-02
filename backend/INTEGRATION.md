# Guide d'intégration - MAUI vers Backend Serverless

## Configuration de l'API

### 1. Mettre à jour les services MAUI

Créer un nouveau service `ApiService.cs` :

```csharp
using System.Net.Http.Json;
using System.Text.Json;

namespace Agri_Delivery.Services;

public interface IApiService
{
    Task<T> GetAsync<T>(string endpoint);
    Task<T> PostAsync<T>(string endpoint, object data);
    Task<T> PutAsync<T>(string endpoint, object data);
    void SetAuthToken(string token);
}

public class ApiService : IApiService
{
    private readonly HttpClient _httpClient;
    private string _authToken;

    private const string API_BASE_URL = "https://YOUR_API_GATEWAY_URL/prod";

    public ApiService()
    {
        _httpClient = new HttpClient
        {
            BaseAddress = new Uri(API_BASE_URL)
        };
    }

    public void SetAuthToken(string token)
    {
        _authToken = token;
        _httpClient.DefaultRequestHeaders.Authorization = 
            new System.Net.Http.Headers.AuthenticationHeaderValue("Bearer", token);
    }

    public async Task<T> GetAsync<T>(string endpoint)
    {
        var response = await _httpClient.GetAsync(endpoint);
        response.EnsureSuccessStatusCode();
        var json = await response.Content.ReadAsStringAsync();
        var result = JsonSerializer.Deserialize<ApiResponse<T>>(json);
        return result.Data;
    }

    public async Task<T> PostAsync<T>(string endpoint, object data)
    {
        var response = await _httpClient.PostAsJsonAsync(endpoint, data);
        response.EnsureSuccessStatusCode();
        var json = await response.Content.ReadAsStringAsync();
        var result = JsonSerializer.Deserialize<ApiResponse<T>>(json);
        return result.Data;
    }

    public async Task<T> PutAsync<T>(string endpoint, object data)
    {
        var response = await _httpClient.PutAsJsonAsync(endpoint, data);
        response.EnsureSuccessStatusCode();
        var json = await response.Content.ReadAsStringAsync();
        var result = JsonSerializer.Deserialize<ApiResponse<T>>(json);
        return result.Data;
    }
}

public class ApiResponse<T>
{
    public bool Success { get; set; }
    public T Data { get; set; }
    public string Message { get; set; }
    public string Error { get; set; }
}
```

### 2. Mettre à jour AuthService

```csharp
public class AuthService : IAuthService
{
    private readonly IApiService _apiService;
    private User _currentUser;
    private string _authToken;

    public AuthService(IApiService apiService)
    {
        _apiService = apiService;
    }

    public async Task<User> LoginAsync(string email, string password)
    {
        try
        {
            var response = await _apiService.PostAsync<LoginResponse>("/auth/login", new
            {
                email,
                password
            });

            _authToken = response.Token;
            _apiService.SetAuthToken(_authToken);
            _currentUser = response.User;
            
            return _currentUser;
        }
        catch (Exception ex)
        {
            // Gérer l'erreur
            return null;
        }
    }

    public async Task<User> RegisterAsync(string name, string email, string password, string role)
    {
        try
        {
            var response = await _apiService.PostAsync<LoginResponse>("/auth/register", new
            {
                name,
                email,
                password,
                role
            });

            _authToken = response.Token;
            _apiService.SetAuthToken(_authToken);
            _currentUser = response.User;
            
            return _currentUser;
        }
        catch (Exception ex)
        {
            return null;
        }
    }
}

public class LoginResponse
{
    public User User { get; set; }
    public string Token { get; set; }
}
```

### 3. Mettre à jour DeliveryService

```csharp
public class DeliveryService : IDeliveryService
{
    private readonly IApiService _apiService;

    public DeliveryService(IApiService apiService)
    {
        _apiService = apiService;
    }

    public async Task<List<Delivery>> GetDeliveriesForClientAsync(string clientId)
    {
        var response = await _apiService.GetAsync<DeliveriesResponse>("/deliveries/client");
        return response.ActiveDeliveries.Concat(response.PastDeliveries).ToList();
    }

    public async Task<List<Delivery>> GetDeliveriesForDriverAsync(string driverId)
    {
        var response = await _apiService.GetAsync<DeliveriesResponse>("/deliveries/driver?include_pending=true");
        return response.AssignedDeliveries;
    }

    public async Task<Delivery> GetDeliveryByIdAsync(string deliveryId)
    {
        return await _apiService.GetAsync<DeliveryResponse>($"/deliveries/{deliveryId}");
    }

    public async Task UpdateDeliveryStatusAsync(string deliveryId, string status)
    {
        await _apiService.PutAsync<DeliveryResponse>("/deliveries/update", new
        {
            delivery_id = deliveryId,
            status = status
        });
    }

    public async Task ConfirmDeliveryAsync(string deliveryId)
    {
        // D'abord uploader l'image
        var imageUrl = await UploadProofImage(deliveryId);
        
        // Puis confirmer
        await _apiService.PostAsync<DeliveryResponse>("/deliveries/confirm", new
        {
            delivery_id = deliveryId,
            proof_image_url = imageUrl
        });
    }

    private async Task<string> UploadProofImage(string deliveryId)
    {
        // Capturer l'image et la convertir en base64
        // Puis uploader via l'API
        var response = await _apiService.PostAsync<ImageUploadResponse>("/storage/upload", new
        {
            delivery_id = deliveryId,
            image_base64 = "base64_encoded_image",
            content_type = "image/jpeg"
        });
        
        return response.ImageUrl;
    }
}
```

### 4. Enregistrer les services dans MauiProgram.cs

```csharp
builder.Services.AddSingleton<IApiService, ApiService>();
builder.Services.AddSingleton<IAuthService, AuthService>();
builder.Services.AddSingleton<IDeliveryService, DeliveryService>();
```

## Variables d'environnement

Créer un fichier `appsettings.json` :

```json
{
  "ApiBaseUrl": "https://YOUR_API_GATEWAY_URL/prod"
}
```

## Gestion des erreurs

Ajouter une gestion d'erreur globale dans `ApiService` :

```csharp
private async Task<T> HandleRequestAsync<T>(Func<Task<HttpResponseMessage>> request)
{
    try
    {
        var response = await request();
        
        if (!response.IsSuccessStatusCode)
        {
            var errorContent = await response.Content.ReadAsStringAsync();
            throw new ApiException($"API Error: {response.StatusCode}", errorContent);
        }
        
        var json = await response.Content.ReadAsStringAsync();
        var result = JsonSerializer.Deserialize<ApiResponse<T>>(json);
        
        if (!result.Success)
        {
            throw new ApiException(result.Error ?? "Unknown error");
        }
        
        return result.Data;
    }
    catch (HttpRequestException ex)
    {
        throw new ApiException("Network error", ex);
    }
}
```

