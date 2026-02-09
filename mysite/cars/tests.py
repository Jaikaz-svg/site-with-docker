from django.test import TestCase
from django.urls import reverse
from http import HTTPStatus

from cars.models import Car


# Create your tests here.
class GetPagesTestCase(TestCase):
    fixtures = ['cars_car.json', 'cars_category.json', 'cars_tagpost.json']

    def test_mainpage(self):
        path = reverse('home')
        response = self.client.get(path)
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertIn('cars/index.html', response.template_name)
        self.assertEqual(response.context_data['title'], 'Главная страница')

    def test_redirect_addpage(self):
        path = reverse('add_page')
        redirect_uri = reverse('users:login') + '?next=' + path
        response = self.client.get(path)
        self.assertEqual(response.status_code, HTTPStatus.FOUND)
        self.assertRedirects(response, redirect_uri)

    def test_data_mainpage(self):
        w = Car.published.all().select_related('cat')
        path = reverse('home')
        response = self.client.get(path)
        self.assertQuerySetEqual(response.context_data['posts'], w[:3])
        
    def test_paginate_mainpage(self):
        path = reverse('home')
        page = 2
        paginate_by = 3
        response = self.client.get(path + f'?page={page}')
        w = Car.published.all().select_related('cat')
        self.assertQuerySetEqual(response.context_data['posts'], w[(page-1)*paginate_by:page*paginate_by])

    def test_content_post(self):
        w = Car.published.get(pk=1)
        path = reverse('post', args=[w.slug])
        response = self.client.get(path)
        self.assertEqual(w.content, response.context_data['post'].content)