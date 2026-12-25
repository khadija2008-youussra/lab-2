def celsius_vers_autres(c: float) -> tuple[float, float]:
  f = c * 9 / 5 + 32
  k = c + 273.15
  return f, k


def fahrenheit_vers_autres(f: float) -> tuple[float, float]:
  c = (f - 32) * 5 / 9
  k = c + 273.15
  return c, k


def main() -> None:
  print("Sens de conversion :")
  print("1 - Celsius vers Fahrenheit et Kelvin")
  print("2 - Fahrenheit vers Celsius et Kelvin")
  choix = input("Votre choix (1/2) : ").strip()

  try:
    if choix == "1":
      c = float(input("Température en Celsius : "))
      f, k = celsius_vers_autres(c)
      print(f"{c}°C = {f:.2f}°F = {k:.2f}K")
    elif choix == "2":
      f = float(input("Température en Fahrenheit : "))
      c, k = fahrenheit_vers_autres(f)
      print(f"{c:.2f}°C = {f}°F = {k:.2f}K")
    else:
      print("Choix invalide.")
  except ValueError:
    print("Erreur : veuillez saisir une valeur numérique valide.")


if __name__ == "__main__":
  main()