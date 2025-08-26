from django.shortcuts import render
from django.http import HttpResponse
from .models import Passenger
import pandas as pd
from .analytics import TitanicAnalyzer

def dashboard(request):
    passengers = Passenger.objects.all()
    
    # Si aucun passager n'existe, retourner un contexte simple
    if not passengers.exists():
        context = {
            'total_passengers': 0,
            'survival_rate': 0,
            'avg_age': 0,
            'passengers': [],
            'chart': None
        }
        return render(request, 'dashboard.html', context)
    
    # Conversion en DataFrame pour l'analyse
    data = pd.DataFrame.from_records(passengers.values())
    
    # Calcul des statistiques de base
    survival_rate = data['survived'].mean() * 100 if not data.empty else 0
    avg_age = data['age'].mean() if not data.empty and 'age' in data.columns else 0
    total_passengers = len(data)
    
    context = {
        'survival_rate': round(survival_rate, 2),
        'avg_age': round(avg_age, 1),
        'total_passengers': total_passengers,
        'passengers': passengers[:10],
        'chart': None  # Vous pourrez ajouter les graphiques plus tard
    }
    
    return render(request, 'dashboard.html', context)

def passenger_list(request):
    passengers = Passenger.objects.all()
    return render(request, 'passenger_list.html', {'passengers': passengers})

def advanced_analysis(request):
    passengers = Passenger.objects.all()
    
    if passengers.exists() and passengers.count() >= 10:
        data = pd.DataFrame.from_records(passengers.values())
        analyzer = TitanicAnalyzer(data)
        accuracy = analyzer.train_model()
        importance = analyzer.feature_importance()
        
        context = {
            'accuracy': round(accuracy * 100, 2),
            'feature_importance': importance.to_dict('records') if not importance.empty else [],
            'has_data': True
        }
    else:
        context = {
            'accuracy': 0, 
            'feature_importance': [],
            'has_data': False,
            'message': 'Pas assez de données pour l\'analyse. Minimum 10 passagers requis.'
        }
    
    return render(request, 'advanced_analysis.html', context)