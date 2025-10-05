from django.db import models

# Create your models here.
class BannerArea(models.Model):
    title = models.CharField(max_length=100,default="")
    image = models.ImageField(upload_to='bannertop')
    deal = models.CharField(max_length=100,default="")
    sale = models.IntegerField()
    discount = models.IntegerField()
    link = models.CharField(max_length=100,default="")
    


    
    
def __str__(self):
    return self.title




