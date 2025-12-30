from django.db import models
from uuid import uuid4
from django.utils.text import slugify
import datetime
import os

def custom_filename (instance, filename):
    # Extract extension
    ext = filename.split('.')[-1]

    # Create a readable base name from the product name
    name = slugify(instance.name)

    # Add a unique ID to avoid collisions
    unique_id = uuid4().hex[:8]

    # Final filename: productname-uniqueid.jpg
    final_filename = f"{name}-{unique_id}.{ext}"

    # Store inside media/store/products/
    return os.path.join("Store", "Products", final_filename)

# Create your models here.
class Product(models.Model):
    name = models.TextField(max_length=1024)
    price = models.FloatField()
    image = models.ImageField(upload_to=custom_filename)
    created = models.DateTimeField(default=datetime.datetime.now(), editable= False)
    updated = models.DateTimeField(auto_now=True)