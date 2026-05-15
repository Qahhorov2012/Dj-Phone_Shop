from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden
from .models import Phone, Category
from .forms import PhoneForm, CategoryForm
from django.shortcuts import render, get_object_or_404, redirect
from .models import Phone, Review

def phone_detail(request, id):
    phone = get_object_or_404(Phone, id=id)

    if request.method == "POST":
        name = request.POST.get("name")
        rating = request.POST.get("rating")
        comment = request.POST.get("comment")

        if name and rating and comment:
            Review.objects.create(
                phone=phone,
                name=name,
                rating=rating,
                comment=comment
            )
            return redirect('phone_detail', id=phone.id)

    reviews = phone.reviews.all().order_by('-created_at')

    return render(request, 'detail.html', {
        'phone': phone,
        'reviews': reviews
    })



def home(request):
    query = request.GET.get('q', '')
    if query:
        phones = Phone.objects.filter(name__icontains=query)
    else:
        phones = Phone.objects.all()

    return render(request, 'home.html', {
        'phones': phones,
        'query': query
    })


# Phone batafsil – barcha foydalanuvchi ko‘radi

def phone_detail(request, pk):
    phone = get_object_or_404(Phone, id=pk)
    return render(request, 'phone_detail.html', {'phone': phone})

# Phone qo‘shish – faqat admin
def phone_add(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("Sizga ruxsat yo‘q")

    if request.method == 'POST':
        form = PhoneForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PhoneForm()
    return render(request, 'phone_add.html', {'form': form})

# Category qo‘shish – faqat admin
def category_add(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("Sizga ruxsat yo‘q")

    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'category_add.html', {'form': form})

# Phone update – faqat admin
def phone_update(request, pk):
    if not request.user.is_staff:
        return HttpResponseForbidden("Sizga ruxsat yo‘q")

    phone = get_object_or_404(Phone, id=pk)
    if request.method == 'POST':
        form = PhoneForm(request.POST, request.FILES, instance=phone)
        if form.is_valid():
            form.save()
            return redirect('phone_detail', pk=phone.id)
    else:
        form = PhoneForm(instance=phone)
    return render(request, 'phone_update.html', {'form': form, 'phone': phone})

# Phone delete – faqat admin + confirm
def phone_delete(request, pk):
    if not request.user.is_staff:
        return HttpResponseForbidden("Sizga ruxsat yo‘q")

    phone = get_object_or_404(Phone, id=pk)
    if request.method == 'POST':
        phone.delete()
        return redirect('home')
    return render(request, 'phone_confirm_delete.html', {'phone': phone})
