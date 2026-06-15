import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Cấu hình bảo mật cơ bản cho môi trường Development
SECRET_KEY = 'django-insecure-capstone-project-secret-key-replace-this-later'
DEBUG = True
ALLOWED_HOSTS = ['*']

# Định nghĩa các ứng dụng trong hệ thống
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',        # Phục vụ xây dựng API dạng REST
    'corsheaders',           # Cho phép React kết nối không bị chặn CORS
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware', # Đặt trên cùng để xử lý CORS
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'django_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Cấu hình đường dẫn để nhận diện các file tĩnh ở Phase 1
        'DIRS': [os.path.join(BASE_DIR, 'frontend', 'static')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'django_project.wsgi.application'

# Cấu hình Database SQLite mặc định
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Đường dẫn quản lý Static file (HTML, CSS, JS tĩnh)
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'frontend', 'static'),
]

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Cho phép React chạy ở các cổng khác truy cập API
CORS_ALLOW_ALL_ORIGINS = True