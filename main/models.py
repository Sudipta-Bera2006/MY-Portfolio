from django.db import models
from cloudinary_storage.storage import MediaCloudinaryStorage

# Create your models here.

class Contact(models.Model):

    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name





class Profile(models.Model):
    full_name = models.CharField(max_length=150, default="Your Name")
    professional_title = models.CharField(max_length=200, default="Student Developer")
    typing_roles = models.CharField(max_length=300, default="Web Developer, Python Developer, Student")
    short_intro = models.TextField(blank=True)
    about_heading = models.CharField(max_length=200, default="Passionate Student Developer")
    about_text = models.TextField(blank=True)
    about_text_2 = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=200, blank=True)
    education_summary = models.CharField(max_length=250, blank=True)
    profile_image = models.ImageField(upload_to="portfolio/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", storage=MediaCloudinaryStorage(), blank=True, null=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    passion_percentage = models.PositiveSmallIntegerField(default=100)
    passion_label = models.CharField(max_length=100, default="Passion for Learning")
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Personal Profile"
        verbose_name_plural = "Personal Profile"

    def __str__(self):
        return self.full_name


class Education(models.Model):
    qualification = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    duration = models.CharField(max_length=100, help_text="Example: 2024 - Present")
    description = models.TextField(blank=True)
    icon_class = models.CharField(max_length=80, default="bi-mortarboard")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "-id"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.qualification} - {self.institution}"


class SkillCategory(models.Model):
    title = models.CharField(max_length=120)
    description = models.CharField(max_length=250, blank=True)
    icon_class = models.CharField(max_length=80, default="bi-code-slash")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "title"]
        verbose_name = "Skill Category"
        verbose_name_plural = "Skill Categories"

    def __str__(self):
        return self.title


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=100)
    proficiency = models.PositiveSmallIntegerField(default=80, help_text="Enter a value from 0 to 100")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class Service(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    icon_class = models.CharField(max_length=80, default="bi-window")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title


class Project(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=150, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=500, help_text="Separate technologies with commas")
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "-id"]

    def __str__(self):
        return self.title

    def technology_list(self):
        return [item.strip() for item in self.technologies.split(",") if item.strip()]


class Certificate(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    issue_date = models.DateField(blank=True, null=True)
    certificate_image = models.ImageField(upload_to="certificates/", blank=True, null=True)
    certificate_url = models.URLField(blank=True)
    icon_class = models.CharField(max_length=80, default="bi-award")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "-issue_date", "-id"]
        verbose_name = "Certificate"
        verbose_name_plural = "Certificates"

    def __str__(self):
        return self.title


# class Contact(models.Model):
#     name = models.CharField(max_length=150)
#     email = models.EmailField()
#     subject = models.CharField(max_length=200)
#     message = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         ordering = ["-created_at"]

#     def __str__(self):
#         return f"{self.name} - {self.subject}"
