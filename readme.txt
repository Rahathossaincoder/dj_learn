To start mysql in terminal:
    mysql -u root -p
Installing these:
    pip install django djangorestframework mysqlclient djangorestframework-simplejwt python-dotenv
password mysql:
    ALTER USER 'root'@'localhost' IDENTIFIED BY 'NewPass@01773513342';
Installing mysql:
    pip install mysqlclient
configure mysql in settings.py:
    +------------------------------------------------------+
    | DATABASES = {                                        |
    |     'default': {                                     |
    |         'ENGINE': 'django.db.backends.mysql',        |
    |         'NAME': 'taskmanager',      # Your database  |
    |         'USER': 'root',             # MySQL username |
    |         'PASSWORD': 'yourpassword', # MySQL password |
    |         'HOST': 'localhost',        # Or 127.0.0.1   |
    |         'PORT': '3306',             # MySQL port     |
    |     }                                                |
    | }                                                    |
    +------------------------------------------------------+
after writing models:
    
    # Create migration file
    python manage.py makemigrations tasks

    # Apply migration to MySQL
    python manage.py migrate tasks

    # Check in MySQL: table should be created
