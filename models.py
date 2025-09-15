from django.db import models
from django.contrib.auth.models import User
from PIL import Image



# Extending User Model Using a One-To-One Link
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    avatar = models.ImageField(default='default.jpg', upload_to='profile_images')
    bio = models.TextField()

    def __str__(self):
        return self.user.username

    # resizing images
    def save(self, *args, **kwargs):
        super().save()

        img = Image.open(self.avatar.path)

        if img.height > 100 or img.width > 100:
            new_img = (100, 100)
            img.thumbnail(new_img)
            img.save(self.avatar.path)


class Solar_Prediction(models.Model):
    distance_to_solar_noon=models.FloatField()
    temperature= models.FloatField()
    wind_direction= models.FloatField()
    wind_speed=models.FloatField()
    sky_cover= models.FloatField()
    visibility=models.FloatField()
    humidity=models.FloatField()
    average_wind_speed_period=models.FloatField()
    average_pressure_period= models.FloatField()
    power_generated=models.FloatField()

    def __str__(self):
        return f'Prediction on {self.power_generated}'
    
class Radiation_Prediction(models.Model):
    Radiation=models.FloatField()
    Temperature=models.FloatField()
    Pressure=models.FloatField()
    Humidity=models.FloatField()
    WindDirection_Degrees=models.FloatField()
    Speed=models.FloatField()

    def __str__(self):
        return f"Transformer {self.Radiation}"
   