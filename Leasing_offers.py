class LizingPonuda:
    def __init__(self, ime_na_ponuda, cena, ucestvo, godishna_kamata, meseci):
        if meseci <= 0:
            raise ValueError("Бројот на месеци мора да биде поголем од 0.")
        if ucestvo > cena:
            raise ValueError("Учество не може да биде поголемо од цената.")

        self.ime = ime_na_ponuda
        self.cena = cena
        self.ucestvo = ucestvo
        self.godishna_kamata = godishna_kamata
        self.meseci = meseci

    def mesechna_rata(self):
        # Износ што останува за отплата (без учество)
        iznos_ostanat = self.cena - self.ucestvo

        # Камата за една година
        kamata_za_1_godina = (iznos_ostanat * self.godishna_kamata) / 100

        # Месечна камата
        mesecna_kamata = kamata_za_1_godina / 12

        # Месечна рата
        rata = mesecna_kamata + (iznos_ostanat / self.meseci)
        return rata

    def vkupen_troshok(self):
        return self.mesechna_rata() * self.meseci + self.ucestvo

    def summary(self):
        return {
            "Понуда": self.ime,
            "Месечна рата (€)": round(self.mesechna_rata(), 4),
            "Вкупен трошок (€)": round(self.vkupen_troshok(), 4)
        }


# Внес на повеќе понуди
ponudi = []

while True:
    try:
        broj_ponudi = int(input("Колку лизинг понуди ќе внесеш? "))
        if broj_ponudi <= 0:
            print("Мора да внесете број поголем од 0.")
            continue
        break
    except ValueError:
        print("Мора да внесете цел број!")

for i in range(broj_ponudi):
    print(f"\nПодатоци за понуда {i + 1}:")
    while True:
        try:
            ime = input("Име на понудата: ")
            cena = float(input("Цена (во €): "))
            ucestvo = float(input("Учество (во €): "))
            kamata = float(input("Годишна камата (%): "))
            meseci = int(input("Број на рати (месеци): "))

            ponuda = LizingPonuda(ime, cena, ucestvo, kamata, meseci)
            ponudi.append(ponuda)
            break  # излез од while ако се успешно внесени податоците

        except ValueError as e:
            print(f"Грешка: {e}. Обидете се повторно.\n")


# Приказ на резултати(Споредба на понудите):
print("\n\n--- СПОРЕДБА НА ЛИЗИНГ ПОНУДИ ---")
print("\n    Приказ на месечните плаќања и вкупниот трошок:")
for p in ponudi:
    rezultat = p.summary()
    print(f"\nПонуда: {rezultat['Понуда']}")
    print(f"  Месечна рата: {rezultat['Месечна рата (€)']} €")
    print(f"  Вкупен трошок: {rezultat['Вкупен трошок (€)']} €")