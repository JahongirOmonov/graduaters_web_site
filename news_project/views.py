from django.shortcuts import render, get_object_or_404
from .models import News, Category, Contacts
from .forms import ContactForm
from django.http import HttpResponse
from django.views.generic import TemplateView


def all_news(request):
    all_news = News.objects.filter(status=News.Status.Published)
    context = {
        'news':all_news
    }
    return render(request, 'news/all.html', context)

def detail(request, id):
    new = get_object_or_404(News, id=id, status=News.Status.Published)
    context = {
        'new':new
    }
    return render(request, 'news/one.html', context)

def home_page_view(request):
    
    categories = Category.objects.all()
    for category in categories:
        if category.name.lower()=="sport":
            cat_name = category.id
        if category.name.lower()=="jahon":
            cat_jahon=category.id
        if category.name.lower()=="technology":
            cat_technology=category.id
    news = News.objects.filter(status=News.Status.Published)[:6]
    thelast_sport_news = News.objects.select_related("category").filter(status=News.Status.Published, category=cat_name).order_by("-published_at")[0]
    sport_news = News.objects.select_related("category").filter(status=News.Status.Published, category=cat_name).order_by("-published_at")[1:]
    thelast_jahon_news = News.objects.select_related("category").filter(status=News.Status.Published, category=cat_jahon).order_by("-published_at")[0]
    jahon_news = News.objects.select_related("category").filter(status=News.Status.Published, category=cat_jahon).order_by("-published_at")[1:]
    thelast_technology_news = News.objects.select_related("category").filter(status=News.Status.Published, category=cat_technology).order_by("-published_at")[0]
    technology_news = News.objects.select_related("category").filter(status=News.Status.Published, category=cat_technology).order_by("-published_at")[1:]
    thelast_uzbek_news = News.objects.select_related("category").filter(status=News.Status.Published, category=1).order_by("-published_at")[0]
    uzbek_news = News.objects.select_related("category").filter(status=News.Status.Published, category=1).order_by("-published_at")[1:]

    print(sport_news)
    
    context = {
        'categories':categories,
        'news':news,
        'thelast_sport_news':thelast_sport_news,
        'sport_news':sport_news,
        'jahon_news':jahon_news,
        'thelast_jahon_news':thelast_jahon_news,
        'thelast_technology_news':thelast_technology_news,
        'technology_news':technology_news,
        'thelast_uzbek_news':thelast_uzbek_news,
        'uzbek_news':uzbek_news,


    }
    return render(request, 'news/home.html', context)

# def contact_us(request):
#     form = ContactForm(request.POST or None)
#     if request.method == "POST" and form.is_valid():
#         form.save()
#         return HttpResponse("Ma'lumotlaringiz muvaffaqiyatli yuborildi, rahmat!\n\n<a href='/'>ASOSIY SAHIFA</a>")
#     context = {
#         'form':form
#     }
#     return render(request, 'news/contact.html', context)

class contact_us(TemplateView):
    template_name = 'news/contact.html'

    def get(self, request, *args, **kwargs):
        form = ContactForm()
        context = {
            'form':format
        }
        return render(request, 'news/contact.html', context)
    
    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if request.method=="POST" and form.is_valid():
            form.save()
            return HttpResponse("Ma'lumotlaringiz muvaffaqiyatli yuborildi, rahmat!\n\n<a href='/'>ASOSIY SAHIFA</a>")
        context = {
            'form':form
        }
        return render(request, 'news/contact.html', context)
    


def categories_list(request):
    categories = Category.objects.all()
    context = {
        'categories':categories
    }
    return render(request, 'news/categories.html', context)

def category_news(request, name):
    category = get_object_or_404(Category, name__iexact=name)
    category_news = News.objects.all().filter(category__name__iexact = category )
    categories = Category.objects.all()
    context = {
        'category':category,
        'category_news':category_news,
        'categories':categories
    }
    return render(request, 'news/category_news.html', context)


def for_base_html(request):
    categories = Category.objects.all()
    news = News.objects.all()
    context = {
        "categories":categories,
        'news':news
    }

    return render(request, 'news/base.html', context)
    




