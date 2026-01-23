# Import du module regex pour la validation des formats de chaînes
import re

# Liste de dossiers médicaux de patients pour tests
medical_records = [
    {
        'patient_id': 'P1001',
        'age': 34,
        'gender': 'Female',
        'diagnosis': 'Hypertension',
        'medications': ['Lisinopril'],
        'last_visit_id': 'V2301',
    },
    {
        'patient_id': 'p1002',
        'age': 47,
        'gender': 'male',
        'diagnosis': 'Type 2 Diabetes',
        'medications': ['Metformin', 'Insulin'],
        'last_visit_id': 'v2302',
    },
    {
        'patient_id': 'P1003',
        'age': 29,
        'gender': 'female',
        'diagnosis': 'Asthma',
        'medications': ['Albuterol'],
        'last_visit_id': 'v2303',
    },
    {
        'patient_id': 'p1004',
        'age': 56,
        'gender': 'Male',
        'diagnosis': 'Chronic Back Pain',
        'medications': ['Ibuprofen', 'Physical Therapy'],
        'last_visit_id': 'V2304',
    }
]


def find_invalid_records(
    patient_id, age, gender, diagnosis, medications, last_visit_id
):
    """
    Vérifie la validité des champs d'un dossier médical.
    
    Args:
        patient_id: Identifiant du patient (format: P suivi de chiffres)
        age: Âge du patient (doit être >= 18)
        gender: Sexe du patient ('male' ou 'female')
        diagnosis: Diagnostic médical (chaîne ou None)
        medications: Liste des médicaments (liste de chaînes)
        last_visit_id: Identifiant de la dernière visite (format: V suivi de chiffres)
    
    Returns:
        Liste des clés ayant des valeurs invalides
    """
    # Dictionnaire des contraintes de validation pour chaque champ
    constraints = {
        # Vérification: patient_id doit être une chaîne format 'P' + chiffres (insensible à la casse)
        'patient_id': isinstance(patient_id, str)
        and re.fullmatch('p\d+', patient_id, re.IGNORECASE),
        # Vérification: age doit être un entier >= 18
        'age': isinstance(age, int) and age >= 18,
        # Vérification: gender doit être 'male' ou 'female' (insensible à la casse)
        'gender': isinstance(gender, str) and gender.lower() in ('male', 'female'),
        # Vérification: diagnosis doit être une chaîne ou None
        'diagnosis': isinstance(diagnosis, str) or diagnosis is None,
        # Vérification: medications doit être une liste contenant uniquement des chaînes
        'medications': isinstance(medications, list)
        and all([isinstance(i, str) for i in medications]),
        # Vérification: last_visit_id doit être une chaîne format 'V' + chiffres (insensible à la casse)
        'last_visit_id': isinstance(last_visit_id, str)
        and re.fullmatch('v\d+', last_visit_id, re.IGNORECASE)
    }

    # Retourne la liste des clés qui ne satisfont pas leurs contraintes
    return [key for key, value in constraints.items() if not value]


def validate(data):
    """
    Valide une collection de dossiers médicaux.
    
    Args:
        data: Collection (liste ou tuple) de dictionnaires de dossiers médicaux
    
    Returns:
        True si toutes les données sont valides, False sinon
    """
    # Vérifie que data est une liste ou un tuple
    is_sequence = isinstance(data, (list, tuple))

    if not is_sequence:
        print('Invalid format: expected a list or tuple.')
        return False
        
    # Flag pour suivre si des données invalides sont trouvées
    is_invalid = False
    # Ensemble des clés attendues dans chaque dossier médical
    key_set = set(
        ['patient_id', 'age', 'gender', 'diagnosis', 'medications', 'last_visit_id']
    )

    # Parcourt chaque élément avec son index
    for index, dictionary in enumerate(data):
        # Vérifie que l'élément est un dictionnaire
        if not isinstance(dictionary, dict):
            print(f'Invalid format: expected a dictionary at position {index}.')
            is_invalid = True
            continue

        # Vérifie que le dictionnaire a exactement les clés attendues (ni plus, ni moins)
        if set(dictionary.keys()) != key_set:
            print(
                f'Invalid format: {dictionary} at position {index} has missing and/or invalid keys.'
            )
            is_invalid = True
            continue

        # Vérifie la validité des valeurs de chaque champ
        invalid_records = find_invalid_records(**dictionary)
        for key in invalid_records:
            print(f"Unexpected format '{key}: {dictionary[key]}' at position {index}.")
            is_invalid = True        
    
    # Affiche le résultat final de la validation
    if is_invalid:
        return False
    print('Valid format.')
    return True

# Exécution de la validation sur les dossiers médicaux de test
validate(medical_records)