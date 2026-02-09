from django.urls import path
from . import views


urlpatterns = [
    path('', views.CarHome.as_view(), name='home'),
    path('about/', views.about, name='about'),
    path('add_page/', views.AddPage.as_view(), name='add_page'),
    path('contact/', views.ContactFormView.as_view(), name='contact'),
    #path('login/', views.login, name='login'),
    path('posts/<slug:post_slug>', views.ShowPost.as_view(), name='post'),
    path('category/<slug:cat_slug>', views.CarCategory.as_view(), name='category'),
    path('tag/<slug:tag_slug>', views.TagPostList.as_view(), name='tag'),
    path('edit/<slug:slug>/', views.UpdatePage.as_view(), name='edit_page'),
]
