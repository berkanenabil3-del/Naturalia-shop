from django.db import models
from django.utils.translation import gettext_lazy as _

class ContactMessage(models.Model):
    name = models.CharField(_('الاسم'), max_length=100)
    email = models.EmailField(_('البريد الإلكتروني'))
    subject = models.CharField(_('الموضوع'), max_length=200)
    message = models.TextField(_('الرسالة'))
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('رسالة تواصل')
        verbose_name_plural = _('رسائل التواصل')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"

class StoreSettings(models.Model):
    store_name = models.CharField(_('اسم المتجر'), max_length=100, default="NATURALIA")
    logo = models.ImageField(_('شعار المتجر'), upload_to='store/', blank=True, null=True)
    primary_color = models.CharField(_('اللون الأساسي'), max_length=20, default="#3e7d4a", help_text="مثال: #3e7d4a")
    secondary_color = models.CharField(_('اللون الثانوي'), max_length=20, default="#2c5c36", help_text="مثال: #2c5c36")
    
    # معلومات التواصل
    contact_email = models.EmailField(_('بريد التواصل'), default="contact@naturalia.dz")
    phone_number = models.CharField(_('رقم الهاتف'), max_length=20, blank=True, null=True)
    address = models.TextField(_('العنوان'), blank=True, null=True)
    
    # روابط السوشيال ميديا
    facebook_url = models.URLField(_('رابط فيسبوك'), blank=True, null=True)
    instagram_url = models.URLField(_('رابط إنستغرام'), blank=True, null=True)
    twitter_url = models.URLField(_('رابط تويتر'), blank=True, null=True)
    
    class Meta:
        verbose_name = _('إعدادات المتجر')
        verbose_name_plural = _('إعدادات المتجر')

    def __str__(self):
        return self.store_name

    def save(self, *args, **kwargs):
        # Ensure only one setting object exists
        self.pk = 1
        super(StoreSettings, self).save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj
