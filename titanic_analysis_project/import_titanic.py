import os
import django
import pandas as pd

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'titanic_analysis_project.settings')
django.setup()

from titanic_app.models import Passenger

def import_titanic_data():
    # Données réelles des passagers du Titanic (50 premiers)
    data = [
        # 10 passagers de 1ère classe
        {
            'passenger_id': 1, 'survived': 1, 'pclass': 1,
            'name': 'Allen, Miss. Elisabeth Walton', 'sex': 'female',
            'age': 29, 'sibsp': 0, 'parch': 0,
            'ticket': '24160', 'fare': 211.34,
            'cabin': 'B5', 'embarked': 'S'
        },
        {
            'passenger_id': 2, 'survived': 1, 'pclass': 1,
            'name': 'Allison, Master. Hudson Trevor', 'sex': 'male',
            'age': 0.92, 'sibsp': 1, 'parch': 2,
            'ticket': '113781', 'fare': 151.55,
            'cabin': 'C22 C26', 'embarked': 'S'
        },
        {
            'passenger_id': 3, 'survived': 0, 'pclass': 1,
            'name': 'Allison, Mr. Hudson Joshua Creighton', 'sex': 'male',
            'age': 30, 'sibsp': 1, 'parch': 2,
            'ticket': '113781', 'fare': 151.55,
            'cabin': 'C22 C26', 'embarked': 'S'
        },
        {
            'passenger_id': 4, 'survived': 0, 'pclass': 1,
            'name': 'Anderson, Mr. Harry', 'sex': 'male',
            'age': 48, 'sibsp': 0, 'parch': 0,
            'ticket': '19952', 'fare': 26.55,
            'cabin': 'E12', 'embarked': 'S'
        },
        {
            'passenger_id': 5, 'survived': 1, 'pclass': 1,
            'name': 'Andrews, Miss. Kornelia Theodosia', 'sex': 'female',
            'age': 63, 'sibsp': 1, 'parch': 0,
            'ticket': '13502', 'fare': 77.96,
            'cabin': 'D7', 'embarked': 'S'
        },
        {
            'passenger_id': 6, 'survived': 0, 'pclass': 1,
            'name': 'Andrews, Mr. Thomas Jr', 'sex': 'male',
            'age': 39, 'sibsp': 0, 'parch': 0,
            'ticket': '112050', 'fare': 0.0,
            'cabin': 'A36', 'embarked': 'S'
        },
        {
            'passenger_id': 7, 'survived': 1, 'pclass': 1,
            'name': 'Appleton, Mrs. Edward Dale (Charlotte Lamson)', 'sex': 'female',
            'age': 53, 'sibsp': 2, 'parch': 0,
            'ticket': '11769', 'fare': 51.48,
            'cabin': 'C101', 'embarked': 'S'
        },
        {
            'passenger_id': 8, 'survived': 1, 'pclass': 1,
            'name': 'Artagaveytia, Mr. Ramon', 'sex': 'male',
            'age': 71, 'sibsp': 0, 'parch': 0,
            'ticket': 'PC 17609', 'fare': 49.5,
            'cabin': None, 'embarked': 'C'
        },
        {
            'passenger_id': 9, 'survived': 0, 'pclass': 1,
            'name': 'Astor, Col. John Jacob', 'sex': 'male',
            'age': 47, 'sibsp': 1, 'parch': 0,
            'ticket': 'PC 17757', 'fare': 227.53,
            'cabin': 'C62 C64', 'embarked': 'C'
        },
        {
            'passenger_id': 10, 'survived': 1, 'pclass': 1,
            'name': 'Aubart, Mme. Leontine Pauline', 'sex': 'female',
            'age': 24, 'sibsp': 0, 'parch': 0,
            'ticket': 'PC 17477', 'fare': 69.3,
            'cabin': 'B35', 'embarked': 'C'
        },

        # 15 passagers de 2ème classe
        {
            'passenger_id': 11, 'survived': 1, 'pclass': 2,
            'name': 'Abelson, Mrs. Samuel (Hannah Wizosky)', 'sex': 'female',
            'age': 28, 'sibsp': 1, 'parch': 0,
            'ticket': 'P/PP 3381', 'fare': 24.0,
            'cabin': None, 'embarked': 'C'
        },
        {
            'passenger_id': 12, 'survived': 0, 'pclass': 2,
            'name': 'Aldworth, Mr. Charles Augustus', 'sex': 'male',
            'age': 30, 'sibsp': 0, 'parch': 0,
            'ticket': '248744', 'fare': 13.0,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 13, 'survived': 1, 'pclass': 2,
            'name': 'Andrew, Mr. Edgardo Samuel', 'sex': 'male',
            'age': 18, 'sibsp': 0, 'parch': 0,
            'ticket': '231945', 'fare': 11.5,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 14, 'survived': 1, 'pclass': 2,
            'name': 'Andrew, Miss. Edna', 'sex': 'female',
            'age': 18, 'sibsp': 0, 'parch': 0,
            'ticket': '231945', 'fare': 11.5,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 15, 'survived': 0, 'pclass': 2,
            'name': 'Angle, Mr. William A', 'sex': 'male',
            'age': 34, 'sibsp': 1, 'parch': 0,
            'ticket': '226875', 'fare': 26.0,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 16, 'survived': 0, 'pclass': 2,
            'name': 'Ashby, Mr. John', 'sex': 'male',
            'age': 57, 'sibsp': 0, 'parch': 0,
            'ticket': '244346', 'fare': 13.0,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 17, 'survived': 1, 'pclass': 2,
            'name': 'Bailey, Mr. Percy Andrew', 'sex': 'male',
            'age': 18, 'sibsp': 0, 'parch': 0,
            'ticket': '29108', 'fare': 11.5,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 18, 'survived': 0, 'pclass': 2,
            'name': 'Baimbrigge, Mr. Charles Robert', 'sex': 'male',
            'age': 23, 'sibsp': 0, 'parch': 0,
            'ticket': 'C.A. 31030', 'fare': 10.5,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 19, 'survived': 1, 'pclass': 2,
            'name': 'Ball, Mrs. (Ada E Hall)', 'sex': 'female',
            'age': 36, 'sibsp': 0, 'parch': 0,
            'ticket': '28551', 'fare': 13.0,
            'cabin': 'D', 'embarked': 'S'
        },
        {
            'passenger_id': 20, 'survived': 1, 'pclass': 2,
            'name': 'Banfield, Mr. Frederick James', 'sex': 'male',
            'age': 28, 'sibsp': 0, 'parch': 0,
            'ticket': 'C.A./SOTON 34068', 'fare': 10.5,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 21, 'survived': 0, 'pclass': 2,
            'name': 'Bateman, Rev. Robert James', 'sex': 'male',
            'age': 51, 'sibsp': 0, 'parch': 0,
            'ticket': 'S.O.P. 1166', 'fare': 12.53,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 22, 'survived': 1, 'pclass': 2,
            'name': 'Beane, Mr. Edward', 'sex': 'male',
            'age': 32, 'sibsp': 1, 'parch': 0,
            'ticket': '2908', 'fare': 26.0,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 23, 'survived': 1, 'pclass': 2,
            'name': 'Beane, Mrs. Edward (Ethel Clarke)', 'sex': 'female',
            'age': 19, 'sibsp': 1, 'parch': 0,
            'ticket': '2908', 'fare': 26.0,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 24, 'survived': 1, 'pclass': 2,
            'name': 'Beauchamp, Mr. Henry James', 'sex': 'male',
            'age': 28, 'sibsp': 0, 'parch': 0,
            'ticket': '244358', 'fare': 26.0,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 25, 'survived': 0, 'pclass': 2,
            'name': 'Becker, Master. Richard F', 'sex': 'male',
            'age': 1, 'sibsp': 2, 'parch': 1,
            'ticket': '230136', 'fare': 39.0,
            'cabin': 'F4', 'embarked': 'S'
        },

        # 25 passagers de 3ème classe
        {
            'passenger_id': 26, 'survived': 1, 'pclass': 3,
            'name': 'Abelseth, Miss. Karen Marie', 'sex': 'female',
            'age': 16, 'sibsp': 0, 'parch': 0,
            'ticket': '348125', 'fare': 7.65,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 27, 'survived': 0, 'pclass': 3,
            'name': 'Abelseth, Mr. Olaus Jorgensen', 'sex': 'male',
            'age': 25, 'sibsp': 0, 'parch': 0,
            'ticket': '348122', 'fare': 7.65,
            'cabin': 'F G63', 'embarked': 'S'
        },
        {
            'passenger_id': 28, 'survived': 1, 'pclass': 3,
            'name': 'Abrahamsson, Mr. Abraham August Johannes', 'sex': 'male',
            'age': 20, 'sibsp': 0, 'parch': 0,
            'ticket': 'SOTON/O2 3101284', 'fare': 7.93,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 29, 'survived': 0, 'pclass': 3,
            'name': 'Adahl, Mr. Mauritz Nils Martin', 'sex': 'male',
            'age': 30, 'sibsp': 0, 'parch': 0,
            'ticket': 'C 7076', 'fare': 7.25,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 30, 'survived': 0, 'pclass': 3,
            'name': 'Adams, Mr. John', 'sex': 'male',
            'age': 26, 'sibsp': 0, 'parch': 0,
            'ticket': '341826', 'fare': 8.05,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 31, 'survived': 1, 'pclass': 3,
            'name': 'Ahlin, Mrs. Johan (Johanna Persdotter Larsson)', 'sex': 'female',
            'age': 40, 'sibsp': 1, 'parch': 0,
            'ticket': '7546', 'fare': 9.48,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 32, 'survived': 0, 'pclass': 3,
            'name': 'Aks, Mrs. Sam (Leah Rosen)', 'sex': 'female',
            'age': 18, 'sibsp': 0, 'parch': 1,
            'ticket': '392091', 'fare': 9.35,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 33, 'survived': 1, 'pclass': 3,
            'name': 'Albimona, Mr. Nassef Cassem', 'sex': 'male',
            'age': 26, 'sibsp': 0, 'parch': 0,
            'ticket': '2699', 'fare': 18.79,
            'cabin': None, 'embarked': 'C'
        },
        {
            'passenger_id': 34, 'survived': 0, 'pclass': 3,
            'name': 'Alexander, Mr. William', 'sex': 'male',
            'age': 26, 'sibsp': 0, 'parch': 0,
            'ticket': '3474', 'fare': 7.89,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 35, 'survived': 0, 'pclass': 3,
            'name': 'Alhomaki, Mr. Ilmari Rudolf', 'sex': 'male',
            'age': 20, 'sibsp': 0, 'parch': 0,
            'ticket': 'SOTON/O2 3101287', 'fare': 7.93,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 36, 'survived': 0, 'pclass': 3,
            'name': 'Ali, Mr. Ahmed', 'sex': 'male',
            'age': 24, 'sibsp': 0, 'parch': 0,
            'ticket': 'SOTON/O.Q. 3101311', 'fare': 7.05,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 37, 'survived': 1, 'pclass': 3,
            'name': 'Ali, Mr. William', 'sex': 'male',
            'age': 25, 'sibsp': 0, 'parch': 0,
            'ticket': 'SOTON/O.Q. 3101312', 'fare': 7.05,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 38, 'survived': 0, 'pclass': 3,
            'name': 'Allen, Mr. William Henry', 'sex': 'male',
            'age': 35, 'sibsp': 0, 'parch': 0,
            'ticket': '373450', 'fare': 8.05,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 39, 'survived': 0, 'pclass': 3,
            'name': 'Allum, Mr. Owen George', 'sex': 'male',
            'age': 18, 'sibsp': 0, 'parch': 0,
            'ticket': '2223', 'fare': 8.3,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 40, 'survived': 1, 'pclass': 3,
            'name': 'Andersen, Mr. Albert Karvin', 'sex': 'male',
            'age': 32, 'sibsp': 0, 'parch': 0,
            'ticket': 'C 4001', 'fare': 22.53,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 41, 'survived': 0, 'pclass': 3,
            'name': 'Andersen-Jensen, Miss. Carla Christine Nielsine', 'sex': 'female',
            'age': 19, 'sibsp': 1, 'parch': 0,
            'ticket': '350046', 'fare': 7.85,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 42, 'survived': 1, 'pclass': 3,
            'name': 'Andersson, Master. Sigvard Harald Elias', 'sex': 'male',
            'age': 4, 'sibsp': 4, 'parch': 2,
            'ticket': '347082', 'fare': 31.28,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 43, 'survived': 1, 'pclass': 3,
            'name': 'Andersson, Miss. Ebba Iris Alfrida', 'sex': 'female',
            'age': 6, 'sibsp': 4, 'parch': 2,
            'ticket': '347082', 'fare': 31.28,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 44, 'survived': 0, 'pclass': 3,
            'name': 'Andersson, Miss. Ellis Anna Maria', 'sex': 'female',
            'age': 2, 'sibsp': 4, 'parch': 2,
            'ticket': '347082', 'fare': 31.28,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 45, 'survived': 0, 'pclass': 3,
            'name': 'Andersson, Miss. Erna Alexandra', 'sex': 'female',
            'age': 17, 'sibsp': 4, 'parch': 2,
            'ticket': '347082', 'fare': 31.28,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 46, 'survived': 0, 'pclass': 3,
            'name': 'Andersson, Miss. Sigrid Elisabeth', 'sex': 'female',
            'age': 11, 'sibsp': 4, 'parch': 2,
            'ticket': '347082', 'fare': 31.28,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 47, 'survived': 0, 'pclass': 3,
            'name': 'Andersson, Mr. Anders Johan', 'sex': 'male',
            'age': 39, 'sibsp': 1, 'parch': 5,
            'ticket': '347082', 'fare': 31.28,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 48, 'survived': 0, 'pclass': 3,
            'name': 'Andreasson, Mr. Paul Edvin', 'sex': 'male',
            'age': 20, 'sibsp': 0, 'parch': 0,
            'ticket': '347466', 'fare': 7.85,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 49, 'survived': 0, 'pclass': 3,
            'name': 'Angheloff, Mr. Minko', 'sex': 'male',
            'age': 26, 'sibsp': 0, 'parch': 0,
            'ticket': '349202', 'fare': 7.9,
            'cabin': None, 'embarked': 'S'
        },
        {
            'passenger_id': 50, 'survived': 1, 'pclass': 3,
            'name': 'Arnold-Franchi, Mrs. Josef (Josefine Franchi)', 'sex': 'female',
            'age': 18, 'sibsp': 1, 'parch': 0,
            'ticket': '349237', 'fare': 17.8,
            'cabin': None, 'embarked': 'S'
        }
    ]
    
    # Vider la table existante
    Passenger.objects.all().delete()
    
    # Importer les données
    for passenger_data in data:
        Passenger.objects.create(**passenger_data)
    
    print(f"✅ {len(data)} passagers du Titanic importés avec succès !")
    print("📊 Répartition :")
    print(f"   - 1ère classe: {len([p for p in data if p['pclass'] == 1])}")
    print(f"   - 2ème classe: {len([p for p in data if p['pclass'] == 2])}")
    print(f"   - 3ème classe: {len([p for p in data if p['pclass'] == 3])}")
    print(f"   - Survivants: {len([p for p in data if p['survived'] == 1])}")
    print(f"   - Décédés: {len([p for p in data if p['survived'] == 0])}")

if __name__ == "__main__":
    import_titanic_data()