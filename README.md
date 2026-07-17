## Bootstrap
# Create a virtual environment
```
python3 -m venv venv
```

# Activate the virtual environment
```
source venv/bin/activate
```

# Install dependencies
```
pip install -r requirements.txt
```

# Run migrations
```
python manage.py migrate
```

# Create an admin user
```
python manage.py createsuperuser
```

# Run the server
```
python manage.py runserver
```

## References
https://www.django-rest-framework.org/tutorial/quickstart/


## Frontend
https://github.com/abouthernan/quoter-frontend-v2/
https://github.com/abouthernan/quoter-frontend-v2/blob/main/src/services/index.js

## Useful links
https://qantto.io/demo
# Customizing the admin
https://github.com/django/django/tree/main/django/contrib/admin/templates/admin
# Google oauth login URL
http://localhost:8000/social-auth/login/google-oauth2/?next=/
