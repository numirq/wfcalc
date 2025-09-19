from datetime import datetime
import calendar
from colorama import init, Fore

init(autoreset=True)

miesiace = {
    1: "styczeń", 2: "luty", 3: "marzec", 4: "kwiecień",
    5: "maj", 6: "czerwiec", 7: "lipiec", 8: "sierpień",
    9: "wrzesień", 10: "październik", 11: "listopad", 12: "grudzień"
}

def obecnosci_na_wf(miesiac, rok, odwolane_lekcje, dodatkowe_lekcje):
    czwartki = 0
    piatki = 0

    for dzien in range(1, calendar.monthrange(rok, miesiac)[1] + 1):
        if calendar.weekday(rok, miesiac, dzien) == 3:
            czwartki += 1
        elif calendar.weekday(rok, miesiac, dzien) == 4:
            piatki += 1

    punkty_czwartek = czwartki * 2
    punkty_piatek = piatki * 1
    total_punkty = punkty_czwartek + punkty_piatek - odwolane_lekcje + dodatkowe_lekcje

    total_punkty = max(total_punkty, 0)
    
    obecnosci_na_ocene_2_min = int(total_punkty * 0.35)
    obecnosci_na_ocene_3_min = int(total_punkty * 0.5)
    obecnosci_na_ocene_4_min = int(total_punkty * 0.7)
    obecnosci_na_ocenie_5_min = int(total_punkty * 0.86)
    obecnosci_na_ocenie_6_min = int(total_punkty * 0.98)

    return (obecnosci_na_ocene_2_min, 
            total_punkty, 
            obecnosci_na_ocene_3_min,  
            obecnosci_na_ocene_4_min,
            obecnosci_na_ocenie_5_min,   
            obecnosci_na_ocenie_6_min)

def main():
    dzisiaj = datetime.now()
    miesiac = dzisiaj.month
    rok = dzisiaj.year

    nazwa_miesiaca = miesiace[miesiac]
    print(f"miesiac: {nazwa_miesiaca.capitalize()}")

    while True:
        try:
            odwolane_lekcje = int(input("odwolane: "))
            if odwolane_lekcje < 0:
                print("ujemna")
                continue
            break
        except ValueError:
            print("wpisz normalna liczbe")

    while True:
        try:
            dodatkowe_lekcje = int(input("dodatkowe: "))
            if dodatkowe_lekcje < 0:
                print("ujemna")
                continue
            break
        except ValueError:
            print("wpisz normalna liczbe")

    (obecnosci_2_min, lekcje, 
     obecnosci_3_min, obecnosci_4_min, 
     obecnosci_5_min, obecnosci_6_min) = obecnosci_na_wf(miesiac, rok, odwolane_lekcje, dodatkowe_lekcje)

    print(f"na {Fore.GREEN}2{Fore.RESET} musisz mieć {Fore.GREEN}{obecnosci_2_min}{Fore.RESET} na {lekcje} obecności")
    print(f"na {Fore.GREEN}3{Fore.RESET} musisz mieć {Fore.GREEN}{obecnosci_3_min}{Fore.RESET} na {lekcje} obecności")
    print(f"na {Fore.GREEN}4{Fore.RESET} musisz mieć {Fore.GREEN}{obecnosci_4_min}{Fore.RESET} na {lekcje} obecności")
    print(f"na {Fore.GREEN}5{Fore.RESET} musisz mieć {Fore.GREEN}{obecnosci_5_min}{Fore.RESET} na {lekcje} obecności")
    print(f"na {Fore.GREEN}6{Fore.RESET} musisz mieć {Fore.GREEN}{obecnosci_6_min}{Fore.RESET} na {lekcje} obecności")

    input("enter")

if __name__ == "__main__":
    main()
