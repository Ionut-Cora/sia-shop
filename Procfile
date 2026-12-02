release: python manage.py migrate
web: gunicorn sia_shop.wsgi:application --bind 0.0.0.0:$PORT --access-logfile - --error-logfile -