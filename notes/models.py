from django.db import models

class Notes(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    description = models.TextField(null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "notes"

    def __str__(self):
        return self.title

