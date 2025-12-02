using Agri_Delivery.PageModels;

namespace Agri_Delivery.Pages;

public partial class RatingPage : ContentPage
{
	private readonly RatingViewModel _viewModel;
	private readonly Label[] _stars;

	public RatingPage(RatingViewModel viewModel)
	{
		InitializeComponent();
		BindingContext = viewModel;
		_viewModel = viewModel;
		
		_stars = new[] { Star1, Star2, Star3, Star4, Star5 };
	}

	private void OnStar1Tapped(object sender, EventArgs e) => SetRating(1);
	private void OnStar2Tapped(object sender, EventArgs e) => SetRating(2);
	private void OnStar3Tapped(object sender, EventArgs e) => SetRating(3);
	private void OnStar4Tapped(object sender, EventArgs e) => SetRating(4);
	private void OnStar5Tapped(object sender, EventArgs e) => SetRating(5);

	private void SetRating(int rating)
	{
		_viewModel.Rating = rating;
		
		for (int i = 0; i < _stars.Length; i++)
		{
			_stars[i].Opacity = i < rating ? 1.0 : 0.3;
		}
	}
}
