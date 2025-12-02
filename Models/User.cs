namespace Agri_Delivery.Models;

public class User
{
    public string Id { get; set; }
    public string Name { get; set; }
    public string Email { get; set; }
    public string Role { get; set; } // "Client" or "Driver"
    public string PasswordHash { get; set; }
}
