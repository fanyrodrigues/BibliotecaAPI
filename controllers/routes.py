from flask import render_template, request, url_for, redirect
from models.database import db
import urllib
import json
import requests


def init_app(app):

    @app.route('/')
    def home():
        return render_template('index.html')

    @app.route('/books', methods=['GET'])
    @app.route('/books/<string:query>', methods=['GET'])
    def books(query=None):
        # Se query não for passada na URL, pega do GET (?q=barbie)
        if not query:
            query = request.args.get('q', 'harry potter')
        
        # Requisição para Google Books API
        url = f'https://www.googleapis.com/books/v1/volumes?q={query}'
        response = requests.get(url)
        data = response.json()

        books_list = []
        for item in data.get('items', []):
            info = item.get('volumeInfo', {})
            books_list.append({
                'title': info.get('title'),
                'authors': info.get('authors', []),
                'publishedDate': info.get('publishedDate'),
                'description': info.get('description', '')[:200],
                'thumbnail': info.get('imageLinks', {}).get('thumbnail', '')
            })
        
        return render_template('index.html', books=books_list, query=query)
