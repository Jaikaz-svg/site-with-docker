from django import forms
from django.core.exceptions import ValidationError
from captcha.fields import CaptchaField
from .models import Category, Car


class AddPostForm(forms.ModelForm):
    is_published = forms.BooleanField(label="Опубликовано", initial=False)
    cat = forms.ModelChoiceField(queryset=Category.objects.all(), empty_label="Категория не выбрана", label="Категории")

    class Meta:
        model = Car
        fields = ['title', 'slug', 'content', 'photo', 'is_published', 'cat', 'tags']

        widgets = {
            'title': forms.TextInput()
        }

        labels = {'slug': 'URL'}

    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) > 50:
            raise ValidationError("Длина превышает 50 символов")
        return title

class UploadFileForm(forms.Form):
    file = forms.ImageField(label="Изображение")

class ContactForm(forms.Form):
    name = forms.CharField(label='Имя', max_length=255)
    email = forms.EmailField(label='Email')
    content = forms.CharField(widget=forms.Textarea(attrs={'cols': 60, 'rows': 10}))
    captcha = CaptchaField()