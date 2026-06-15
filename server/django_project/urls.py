from django.contrib import admin
from django.urls import path
from .views import (
    login_user, logout_user, get_all_dealers, 
    get_dealer_by_id, get_dealer_reviews, 
    get_dealers_by_state, get_all_carmakes,
    analyze_review_sentiment # <-- Đảm bảo dòng này ĐÃ CÓ ở phần import
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/login/', login_user, name='login_user'),
    path('api/logout/', logout_user, name='logout_user'),
    path('api/dealers/', get_all_dealers, name='get_all_dealers'),
    path('api/dealers/<int:dealer_id>/', get_dealer_by_id, name='get_dealer_by_id'),
    path('api/reviews/dealer/<int:dealer_id>/', get_dealer_reviews, name='get_dealer_reviews'),
    path('api/dealers/state/<str:state_name>/', get_dealers_by_state, name='get_dealers_by_state'),
    path('api/cars/', get_all_carmakes, name='get_all_carmakes'),
    path('api/sentiment/', analyze_review_sentiment, name='analyze_review_sentiment'),
]