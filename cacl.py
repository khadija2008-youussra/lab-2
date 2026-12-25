def main() -> None:
  try:
    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le second nombre : "))
  except ValueError:
    print("Erreur : veuillez entrer des nombres valides.")
    return

  print("Opérations disponibles : +, -, *, /")
  op = input("Choisissez un opérateur : ").strip()

  if op == "+":
    res = a + b
  elif op == "-":
    res = a - b
  elif op == "*":
    res = a * b
  elif op == "/":
    if b == 0:
      print("Erreur : division par zéro impossible.")
      return
    res = a / b
  else:
    print(f"Erreur : opérateur '{op}' invalide.")
    return

  print(f"{a} {op} {b} = {res}")


if __name__ == "__main__":
  main()