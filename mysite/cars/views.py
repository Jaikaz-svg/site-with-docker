from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.paginator import Paginator
from django.http import HttpResponse, HttpResponseNotFound, Http404, HttpResponseRedirect

from django.shortcuts import render, redirect, get_object_or_404
from django.template.loader import render_to_string
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.generic import TemplateView, ListView, DetailView, FormView, CreateView, UpdateView

from cars.forms import AddPostForm, UploadFileForm, ContactForm
from cars.models import Car, Category, TagPost, UploadFiles
from cars.utils import DataMixin

# Create your views here.
class CarHome(DataMixin, ListView):
    template_name = 'cars/index.html'
    context_object_name = 'posts'
    title_page = 'Главная страница'
    cat_selected = 0

    def get_queryset(self):
        return Car.published.all().select_related('cat')

@login_required
def about(request):
    contact_list = Car.published.all()
    paginator = Paginator(contact_list, 3)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'cars/about.html', {'title': 'О сайте', 'page_obj': page_obj})


class AddPage(PermissionRequiredMixin, LoginRequiredMixin, DataMixin, CreateView):
    form_class = AddPostForm
    template_name = 'cars/addpage.html'
    success_url = reverse_lazy('home')
    title_page = "Добавление статьи"
    permission_required = 'cars.add_car'

    def form_valid(self, form):
        w = form.save(commit=False)
        w.author = self.request.user

        return super().form_valid(form)

class UpdatePage(PermissionRequiredMixin, DataMixin, UpdateView):
    model = Car
    fields = ['title', 'content', 'photo', 'is_published', 'cat']
    template_name = 'cars/addpage.html'
    success_url = reverse_lazy('home')
    title_page = 'Редактирование статьи'
    permission_required = 'cars/change_car'

class ContactFormView(LoginRequiredMixin, DataMixin, FormView):
    form_class = ContactForm
    template_name = 'cars/contact.html'
    success_url = reverse_lazy('home')
    title_page = "Обратная связь"

    def form_valid(self, form):
        print(form.cleaned_data)
        return super().form_valid(form)


class ShowPost(DataMixin, DetailView):
    model = Car
    template_name = 'cars/post.html'
    slug_url_kwarg = 'post_slug'
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return self.get_mixin_context(context, title=context['post'].title)

    def get_object(self, queryset=None):
        return get_object_or_404(Car.published, slug=self.kwargs[self.slug_url_kwarg])


class CarCategory(DataMixin, ListView):
    template_name = 'cars/index.html'
    context_object_name = 'posts'
    allow_empty = False

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cat = context['posts'][0].cat
        return self.get_mixin_context(context, titel='Категория -' + cat.name, cat_selected=cat.id)

    def get_queryset(self):
        return Car.published.filter(cat__slug=self.kwargs['cat_slug']).select_related('cat')


class TagPostList(DataMixin, ListView):
    template_name = 'cars/index.html'
    context_object_name = 'posts'
    allow_empty = False

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag = TagPost.objects.get(slug=self.kwargs['tag_slug'])
        return self.get_mixin_context(context, title='Тег: ' + tag.tag)

    def get_queryset(self):
        return Car.published.filter(tags__slug=self.kwargs['tag_slug']).select_related('cat')

def page_not_found(request, exception):
    return HttpResponseNotFound("Страница не найдена")