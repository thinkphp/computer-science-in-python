import random


def grade(score):
    """Returnează calificativul unui scor la engleză (0-100)."""
    if score >= 90:
        return "Excelent"
    elif score >= 80:
        return "Bine"
    elif score >= 70:
        return "Mediu"
    elif score >= 60:
        return "Satisfăcător"
    else:
        return "Insuficient"


random.seed(2026)  # sămânță fixă, pentru ca rezultatul să poată fi reprodus

score = random.randint(0, 100)
print(f"Scor simulat la engleză: {score}")
print(f"Calificativ: {grade(score)}")

print("\nSimulare pentru 8 studenți:")
for i in range(1, 9):
    s = random.randint(40, 100)
    print(f"Student {i}: scor = {s:3d} -> {grade(s)}")
