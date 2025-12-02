using Agri_Delivery.Models;

namespace Agri_Delivery.Services;

public interface IAuthService
{
    Task<User> LoginAsync(string email, string password);
    Task<User> RegisterAsync(string name, string email, string password, string role);
    User GetCurrentUser();
    void Logout();
}

public class AuthService : IAuthService
{
    private User _currentUser;
    private List<User> _users = new List<User>();

    public AuthService()
    {
        // Seed some users
        _users.Add(new User { Id = "1", Name = "Client One", Email = "client@test.com", Role = "Client", PasswordHash = "password" });
        _users.Add(new User { Id = "2", Name = "Driver One", Email = "driver@test.com", Role = "Driver", PasswordHash = "password" });
    }

    public async Task<User> LoginAsync(string email, string password)
    {
        await Task.Delay(500); // Simulate network
        var user = _users.FirstOrDefault(u => u.Email == email && u.PasswordHash == password);
        if (user != null)
        {
            _currentUser = user;
        }
        return user;
    }

    public async Task<User> RegisterAsync(string name, string email, string password, string role)
    {
        await Task.Delay(500);
        var user = new User
        {
            Id = Guid.NewGuid().ToString(),
            Name = name,
            Email = email,
            PasswordHash = password,
            Role = role
        };
        _users.Add(user);
        _currentUser = user;
        return user;
    }

    public User GetCurrentUser()
    {
        return _currentUser;
    }

    public void Logout()
    {
        _currentUser = null;
    }
}
