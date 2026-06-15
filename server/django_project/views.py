from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def login_user(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return JsonResponse({"username": username, "status": "Authenticated"}, status=200)
            else:
                return JsonResponse({"status": "Invalid credentials"}, status=401)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    return JsonResponse({"error": "Method not allowed"}, status=405)

@csrf_exempt
def logout_user(request):
    if request.method == 'POST' or request.method == 'GET':
        logout(request)
        return JsonResponse({"status": "Logged out"}, status=200)
    return JsonResponse({"error": "Method not allowed"}, status=405)

# --- MOCK DATA CHO APIS ---

MOCK_DEALERS = [
    {
        "id": 1,
        "name": "Toyota of Manhattan",
        "city": "New York",
        "state": "New York",
        "address": "640 W 58th St",
        "zip": "10019"
    },
    {
        "id": 2,
        "name": "Kansas City Chevrolet",
        "city": "Kansas City",
        "state": "Kansas",
        "address": "10401 Shawnee Mission Pkwy",
        "zip": "66203"
    }
]

MOCK_REVIEWS = [
    {
        "id": 101,
        "dealership": 1,
        "name": "Alice Johnson",
        "purchase": True,
        "review": "Excellent customer service and very transparent pricing!",
        "purchase_date": "02/14/2026",
        "car_make": "Toyota",
        "car_model": "Camry",
        "car_year": 2024
    },
    {
        "id": 102,
        "dealership": 1,
        "name": "Bob Smith",
        "purchase": False,
        "review": "Fantastic services, but waiting time was a bit long.",
        "purchase_date": "null",
        "car_make": "null",
        "car_model": "null",
        "car_year": "null"
    }
]

# --- FUNCTIONS CHO APIS (Đảm bảo đúng tên để urls.py import) ---

def get_all_dealers(request):
    if request.method == 'GET':
        return JsonResponse(MOCK_DEALERS, safe=False, status=200)
    return JsonResponse({"error": "Method not allowed"}, status=405)

def get_dealer_by_id(request, dealer_id):
    if request.method == 'GET':
        dealer = next((d for d in MOCK_DEALERS if d["id"] == dealer_id), None)
        if dealer:
            return JsonResponse(dealer, status=200)
        return JsonResponse({"error": "Dealer not found"}, status=404)
    return JsonResponse({"error": "Method not allowed"}, status=405)

def get_dealer_reviews(request, dealer_id):
    if request.method == 'GET':
        reviews = [r for r in MOCK_REVIEWS if r["dealership"] == dealer_id]
        return JsonResponse(reviews, safe=False, status=200)
    return JsonResponse({"error": "Method not allowed"}, status=405)

def get_dealers_by_state(request, state_name):
    if request.method == 'GET':
        dealers = [d for d in MOCK_DEALERS if d["state"].lower() == state_name.lower()]
        return JsonResponse(dealers, safe=False, status=200)
    return JsonResponse({"error": "Method not allowed"}, status=405)

def get_all_carmakes(request):
    if request.method == 'GET':
        mock_cars = [
            {"id": 1, "car_make": "Toyota", "car_model": "Camry", "type": "Sedan", "year": 2024},
            {"id": 2, "car_make": "Toyota", "car_model": "RAV4", "type": "SUV", "year": 2025},
            {"id": 3, "car_make": "Chevrolet", "car_model": "Silverado", "type": "Truck", "year": 2023},
            {"id": 4, "car_make": "Ford", "car_model": "Mustang", "type": "Coupe", "year": 2024}
        ]
        return JsonResponse(mock_cars, safe=False, status=200)
    return JsonResponse({"error": "Method not allowed"}, status=405)

@csrf_exempt
def analyze_review_sentiment(request):
    """Task 16: Phân tích cảm xúc của văn bản đánh giá"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            review_text = data.get('text', '')
            
            # Logic giả lập phân tích cảm xúc
            sentiment = "neutral"
            if "fantastic" in review_text.lower() or "excellent" in review_text.lower():
                sentiment = "positive"
            elif "bad" in review_text.lower() or "poor" in review_text.lower():
                sentiment = "negative"
                
            return JsonResponse({"sentiment": sentiment}, status=200)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    return JsonResponse({"error": "Method not allowed"}, status=405)