"""
Models for the content generator app.
"""
from django.db import models


class ContentRequest(models.Model):
    """
    Track content generation requests for analytics.
    Optional - useful for understanding popular categories.
    """
    category = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.category} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"


class Download(models.Model):
    """
    Track downloads (for future Stripe integration).
    """
    category = models.CharField(max_length=50)
    format = models.CharField(max_length=10, choices=[('pdf', 'PDF'), ('csv', 'CSV')])
    created_at = models.DateTimeField(auto_now_add=True)
    stripe_session_id = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.category} {self.format.upper()} - {self.created_at.strftime('%Y-%m-%d')}"
