# from django.shortcuts import render, redirect
# from django.contrib import messages

# from .forms import ContactForm


# # Create your views here.
# def home(request):

#     if request.method == 'POST':

#         form = ContactForm(request.POST)

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'Your message has been sent successfully!'
#             )

#             return redirect('home')

#         else:

#             messages.error(
#                 request,
#                 'Please check your details and try again.'
#             )

#     else:

#         form = ContactForm()

#     context = {
#         'form': form
#     }

#     return render(request, 'main/index.html', context)


from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactForm
from .models import Profile, Education, SkillCategory, Service, Project, Certificate


def home(request):
    profile = Profile.objects.filter(is_active=True).first()
    education = Education.objects.filter(is_active=True)
    skill_categories = SkillCategory.objects.filter(is_active=True).prefetch_related("skills")
    services = Service.objects.filter(is_active=True)
    projects = Project.objects.filter(is_active=True)
    certificates = Certificate.objects.filter(is_active=True)

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect("home")
    else:
        form = ContactForm()

    context = {
        "profile": profile,
        "education": education,
        "skill_categories": skill_categories,
        "services": services,
        "projects": projects,
        "certificates": certificates,
        "form": form,
    }
    return render(request, "main/index.html", context)
