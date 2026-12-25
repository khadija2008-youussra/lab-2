def main() -> None:
  original = input("Entrez un mot ou une phrase : ")

  longueur = len(original)
  majuscules = original.upper()
  minuscules = original.lower()
  inverse = original[::-1]

  # Nettoyage pour le test de palindrome (espaces et casse ignorés)
  epure = "".join(ch.lower() for ch in original if ch.isalnum())
  est_palindrome = epure == epure[::-1] and len(epure) > 0

  print(f"Longueur : {longueur}")
  print(f"Majuscules : {majuscules}")
  print(f"Minuscules : {minuscules}")
  print(f"Inversée : {inverse}")
  print(f"Palindrome : {'Oui' if est_palindrome else 'Non'}")

  # Comparaison : conserver l'original vs réaffecter (création d'un nouvel objet str)
  id_avant = id(original)
  texte_modifie = original.strip().upper()
  print(f"Original conservé : '{original}' (id={id_avant})")
  print(f"Nouvelle chaîne   : '{texte_modifie}' (id={id(texte_modifie)})")


if __name__ == "__main__":
  main()