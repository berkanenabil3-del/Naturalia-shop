from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _

class CustomerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(_('رقم الهاتف'), max_length=20, blank=True)
    address = models.CharField(_('العنوان'), max_length=250, blank=True)
    city = models.CharField(_('المدينة'), max_length=100, blank=True)
    postal_code = models.CharField(_('الرمز البريدي'), max_length=20, blank=True)

    def __str__(self):
        return f"Profile for {self.user.username}"

from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        CustomerProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
