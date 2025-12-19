"""
test_metriques.py - 3 fonctions pour tester les métriques
"""

import time
import random
from typing import List
from memory_profiler import profile 

# ============================================
# Fonction 1 : Complexité cyclomatique élevée
# ============================================

@profile
def fonction_complexe_mccabe(value: int) -> str:
    """Fonction avec complexité cyclomatique élevée (> 10)"""
    result = ""
    
    if value < 0:
        if value < -100:
            result = "Très négatif"
        elif value < -50:
            result = "Négatif fort"
        elif value < -10:
            result = "Négatif moyen"
        else:
            result = "Légèrement négatif"
    elif value == 0:
        result = "Zéro"
    elif value > 0:
        if value > 100:
            result = "Très positif"
        elif value > 50:
            if value > 75:
                result = "Extrêmement positif"
            else:
                result = "Très positif"
        elif value > 10:
            result = "Positif moyen"
        else:
            result = "Légèrement positif"
    
    for i in range(value if value > 0 else 1):
        if i % 2 == 0:
            result += f"_{i}"
        else:
            if i % 3 == 0:
                result += f"-{i}"
            else:
                result += f"*{i}"
    
    return result

# ============================================
# Fonction 2 : Complexité O(n²)
# ============================================

@profile
def fonction_quadratique(data: List[int]) -> List[int]:
    """Fonction avec complexité O(n²) - Quadratique"""
    duplicates = []
    
    # Double boucle = O(n²)
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i] == data[j]:
                if data[i] not in duplicates:
                    duplicates.append(data[i])
    
    return duplicates

# ============================================
# Fonction 3 : Complexité mixte O(n²) + conditions
# ============================================

@profile
def fonction_mixte(size: int) -> List[int]:
    """Fonction avec O(n²) et conditions complexes"""
    data = list(range(size))
    processed = []
    
    for i in range(len(data)):
        for j in range(i, len(data)):
            if data[i] + data[j] > size // 2:
                processed.append(data[i] * data[j])
            elif data[i] > data[j]:
                if data[i] % 2 == 0:
                    processed.append(data[i] + data[j])
                else:
                    processed.append(data[i] - data[j])
            else:
                if data[j] % 3 == 0:
                    processed.append(data[j] * 2)
                else:
                    processed.append(data[j])
    
    return processed

def main():
    """Fonction pour tester et déclencher le profilage"""
    print("Test profilage mémoire...")
    
    # Test fonction 1
    print("\n1. fonction_complexe_mccabe:")
    for v in [-150, -75, 0, 5, 120]:
        result = fonction_complexe_mccabe(v)
        print(f"  {v}: {result[:30]}...")
    
    # Test fonction 2
    print("\n2. fonction_quadratique:")
    data = [random.randint(1, 50) for _ in range(1000)]  # Augmenté à 1000 pour voir l'effet
    duplicates = fonction_quadratique(data)
    print(f"  Doublons trouvés: {len(duplicates)}")
    
    # Test fonction 3
    print("\n3. fonction_mixte:")
    for size in [100, 200]:
        result = fonction_mixte(size)
        print(f"  Taille {size}: {len(result)} résultats")

if __name__ == "__main__":
    main()