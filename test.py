import os

print("=== AGENT DE TRI DE CV ===\n")
print("🤖 Analyse automatique des CV en cours...\n")

dossier_cv = r"C:\Users\btiss\OneDrive\Desktop\my_agent"

# Liste tous les fichiers TXT
fichiers = [f for f in os.listdir(dossier_cv) if f.endswith('.txt')]

print(f"📁 {len(fichiers)} CV trouvés\n")

def noter_cv(contenu):
    """Note le CV selon les critères de l'offre d'emploi"""
    points = 0
    texte = contenu.lower()
    
    # Diplôme (Bac+3 ou Bac+5)
    if "bac+3" in texte or "licence" in texte or "bachelor" in texte or "bac+5" in texte or "master" in texte:
        points += 10
        print("  ✓ Diplôme accepté : +10")
    
    # Expérience (stage ou expérience professionnelle)
    if "stage" in texte or "stagiaire" in texte or "intern" in texte or "expérience" in texte:
        points += 5
        print("  ✓ Expérience : +5")
    
    # Compétences bureautiques
    if "word" in texte:
        points += 3
        print("  ✓ Word : +3")
    if "excel" in texte:
        points += 3
        print("  ✓ Excel : +3")
    if "powerpoint" in texte:
        points += 3
        print("  ✓ PowerPoint : +3")
    
    # Plateformes de recrutement
    if "linkedin" in texte:
        points += 2
        print("  ✓ LinkedIn : +2")
    if "indeed" in texte:
        points += 2
        print("  ✓ Indeed : +2")
    
    # Langues
    if "français" in texte or "french" in texte:
        points += 5
        print("  ✓ Français : +5")
    if "anglais" in texte or "english" in texte:
        points += 5
        print("  ✓ Anglais : +5")
    if "espagnol" in texte or "spanish" in texte:
        points += 3
        print("  ✓ Espagnol : +3")
    
    # Qualités
    if "organisation" in texte or "organization" in texte:
        points += 2
        print("  ✓ Organisation : +2")
    if "équipe" in texte or "team" in texte or "esprit d'équipe" in texte:
        points += 2
        print("  ✓ Esprit d'équipe : +2")
    if "dynamisme" in texte:
        points += 2
        print("  ✓ Dynamisme : +2")
    if "confidentialité" in texte or "confidentiality" in texte:
        points += 2
        print("  ✓ Confidentialité : +2")
    
    return points

# Lire et noter chaque CV
resultats = []

for fichier in fichiers:
    chemin = os.path.join(dossier_cv, fichier)
    with open(chemin, "r", encoding="utf-8") as f:
        contenu = f.read()
    
    nom = fichier.replace(".txt", "")
    print(f"\n📄 Analyse de : {nom}")
    score = noter_cv(contenu)
    resultats.append((nom, score))
    print(f"   📊 SCORE : {score} points")

# Classement final
print("\n" + "="*60)
print("🏆 CLASSEMENT FINAL DES CANDIDATS")
print("="*60)

resultats_tries = sorted(resultats, key=lambda x: x[1], reverse=True)

for i, (nom, score) in enumerate(resultats_tries, 1):
    if score >= 40:
        decision = "✅ RETENU pour entretien"
    elif score >= 25:
        decision = "⚠️ À garder en réserve"
    else:
        decision = "❌ NON retenu"
    print(f"{i:2}. {nom:25} : {score:3} points → {decision}")

print("\n" + "="*60)
print(f"📊 Statistiques : {len([s for _, s in resultats if s >= 40])} CV retenus sur {len(resultats)}")