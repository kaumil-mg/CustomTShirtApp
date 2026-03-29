from django.db import models
from django.conf import settings
import uuid

class Design(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='designs')
    title = models.CharField(max_length=255, blank=True)
    image_url = models.URLField(blank=True, null=True)
    ai_generated = models.BooleanField(default=False)
    properties = models.JSONField(default=dict, help_text="Canvas state JSON from Fabric.js")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or f"Design {self.id}"
