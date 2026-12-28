from django.db import models

class User(models.AbstractUser):
    """
    Custom User model that extends the default Django AbstractUser.
    Additional fields can be added here as needed.
    """
    username = None  # Override the username field to make it optional
    email = models.EmailField(unique=True)  # Use email as the unique identifier
    password = models.CharField(max_length=128)
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=255, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)  # Date of Birth field
    user_type = models.CharField(max_length=50, choices=[('admin', 'Admin'), ('user', 'User'), ('seller', 'Seller')], default='user')

    USERNAME_FIELD = 'email'  # Log in with email instead of username
    REQUIRED_FIELDS = ['name','user_type']  # Extra fields requested by createsuperuser

    def __str__(self):
        return self.email
