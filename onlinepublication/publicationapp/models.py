from django.db import models

# Create your models here.
import random


# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()

    class Meta:
        db_table = 'contact'


class Admin(models.Model):
    email = models.EmailField()
    password = models.CharField(max_length=100)

    class Meta:
        db_table = 'admin'


class Notifications(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=500)
    date_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "Notifications"


class Customer(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=1000)
    mobile = models.BigIntegerField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    pincode = models.IntegerField()
    image = models.ImageField(upload_to='customers/', null=True, blank=True)
    status = models.CharField(max_length=100, default="pending")

    class Meta:
        db_table = 'customer'


class PasswordResetOTP(models.Model):
    user = models.OneToOneField(Customer, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def generate_otp(self):
        self.otp = str(random.randint(100000, 999999))
        self.save()

    class Meta:
        db_table = 'PasswordResetOtp'


class ResearchArea(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'ResearchArea'


from django.db import models
from .models import Customer

class Publication(models.Model):
    customer_email = models.EmailField()
    paper_title = models.CharField(max_length=200)
    abstract = models.TextField()
    keywords = models.CharField(max_length=300)
    research_area = models.ForeignKey(ResearchArea, on_delete=models.CASCADE)
    paper_file = models.FileField(upload_to='papers/')
    status = models.CharField(max_length=20, default='New')
    plagiarism_status = models.CharField(max_length=100, default='Not Checked')
    plagiarism_percentage = models.FloatField(default=0)        # ← ADD THIS
    plagiarism_sources = models.TextField(null=True, blank=True)
    reject_reason = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'Publication'

class PublicationLike(models.Model):
    publication = models.ForeignKey(Publication, on_delete=models.CASCADE, related_name='likes')
    customer_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('publication', 'customer_email')  # one like per user per paper


class PublicationComment(models.Model):
    publication = models.ForeignKey(Publication, on_delete=models.CASCADE, related_name='comments')
    customer_email = models.EmailField()
    comment_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_email} on {self.publication.paper_title}"



from django.utils import timezone

class Article(models.Model):
    customer_email = models.EmailField()
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='article_images/')
    keywords = models.CharField(max_length=255)
    created_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, default='New')  # ← ADD THIS
    reject_reason = models.TextField(null=True, blank=True)  # ← ADD THIS
    certificate_generated = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class ArticleComment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')
    customer_email = models.EmailField()
    comment_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_email} on {self.article.title}"