<<<<<<< HEAD
# Zoo Garden - System Zarządzania Ogrodem Zoologicznym

## 1. Opis projektu
System Zoo Garden to intuicyjne narzędzie przeznaczone dla dyrekcji oraz pracowników nowoczesnych ogrodów zoologicznych, które automatyzuje codzienne procesy administracyjne i opiekę nad zwierzętami. Rozwiązuje on problem rozproszonych danych, pozwalając na cyfrowe monitorowanie stanu zdrowia podopiecznych, planowanie harmonogramów karmienia oraz sprawne zarządzanie kadrą pracowniczą w jednym miejscu. Dzięki systemowi użytkownik może szybko zweryfikować dostępność miejsca na wybiegach, przypisać odpowiednich specjalistów do konkretnych sekcji oraz generować raporty dotyczące funkcjonowania całego obiektu.

## 2. Autorzy i podział pracy

| Imię i Nazwisko | Zakres odpowiedzialności |
| :--- | :--- |
| **Osoba 1** | Do uzupełnienia |
| **Osoba 2** | Do uzupełnienia |
| **Osoba 3** | Do uzupełnienia|

## 3. Lista klas z opisami

| Klasa | Rola w systemie | Atrybuty i metody |
| :--- | :--- | :--- |
| `Animal` | Abstrakcyjna klasa bazowa (ABC) dla wszystkich zwierząt. | `_id`, `_name`, `health`, `make_sound()` |
| `Mammal` | Klasa pośrednia dla ssaków; definiuje specyficzne cechy jak kolor futra. | `fur_color`, `give_birth()`, `diet()` |
| `Lion` | Konkretny gatunek ssaka; posiada unikalny atrybut grzywy. | `mane`, `make_sound()` |
| `Employee` | Abstrakcyjna klasa bazowa dla personelu. | `name`, `salary`, `work()`, `role()` |
| `Zookeeper` | Pracownik odpowiedzialny za opiekę i karmienie na wybiegach. | `assigned_enclosure`, `feed_animals()` |
| `Enclosure` | Reprezentuje wybieg; zarządza listą zwierząt i limitami pojemności. | `name`, `capacity`, `add_animal()` |
| `Zoo` | Klasa główna zarządzająca wybiegami i pracownikami. | `enclosures`, `employees`, `report()` |

## 4. Relacje między klasami

W systemie zastosowano cztery główne typy powiązań, aby wiernie oddać strukturę ogrodu zoologicznego:

| Relacja | Opis powiązania | Skutek usunięcia obiektu nadrzędnego |
| :--- | :--- | :--- |
| **Zoo ◆–– Enclosure** (Kompozycja) | Wybiegi są integralną częścią konkretnego zoo. | Usunięcie obiektu `Zoo` trwale usuwa wszystkie przypisane do niego obiekty `Enclosure`. |
| **Enclosure ◇–– Animal** (Agregacja) | Wybieg grupuje zwierzęta, ale nie jest ich właścicielem na wyłączność. | Usunięcie wybiegu nie niszczy obiektów `Animal` (mogą zostać przeniesione). |
| **Zoo ◇–– Employee** (Agregacja) | Zoo zatrudnia pracowników, ale pracownik istnieje jako niezależny byt. | Usunięcie obiektu `Zoo` nie usuwa obiektów `Employee`. |
| **Zookeeper –– Enclosure** (Asocjacja) | Opiekun jest przypisany do wybiegu, aby wykonywać tam pracę. | Relacja jest luźna; usunięcie wybiegu powoduje jedynie ustawienie pola opiekuna na `None`. |

## 5. Planowane funkcjonalności

System będzie wspierał następujące operacje biznesowe:
* **Zarządzanie wybiegami**: Tworzenie wybiegów o określonej pojemności i nazwie.
* **Rejestracja zwierząt**: Dodawanie zwierząt do wybiegów z automatycznym sprawdzaniem limitu miejsc (`EnclosureFullError`).
* **Monitorowanie zdrowia**: Dynamiczna zmiana atrybutu `health` z automatycznym ograniczaniem wartości do przedziału 0–100.
* **Obsługa personelu**: Zatrudnianie pracowników różnych specjalizacji i przypisywanie opiekunów do konkretnych sekcji.
* **System karmienia**: Masowe karmienie wszystkich zwierząt na wybiegu (`feed_all()`) oraz prowadzenie grafiku karmienia.
* **Raportowanie**: Generowanie zbiorczego raportu o stanie wszystkich zwierząt, ich zdrowiu oraz kosztach utrzymania.

## 6. User Stories

1. **Jako opiekun zwierząt** chcę dodać nowego lwa do wybiegu "Sawanna", żeby system automatycznie sprawdził, czy jest tam jeszcze wolne miejsce i nie dopuścił do przerybienia (wyjątek `EnclosureFullError`).
2. **Jako weterynarz** chcę zaktualizować poziom zdrowia słonia po badaniu, żeby system dopilnował, by wartość ta nie przekroczyła 100% ani nie spadła poniżej 0% (mechanizm clamping).
3. **Jako dyrektor zoo** chcę wygenerować raport finansowy i stanowy, żeby dowiedzieć się, ile łącznie wydaję na pensje pracowników oraz jakie jest zagęszczenie zwierząt w każdej sekcji.

## 7. Mechanizmy OOP

| Mechanizm | Lokalizacja w projekcie | Opis zastosowania |
| :--- | :--- | :--- |
| **Klasa Abstrakcyjna (ABC)** | `Animal`, `Employee` | Wymuszają implementację metod `make_sound()`, `diet()` oraz `work()`. |
| **Hermetyzacja (@property)** | Klasa `Animal` | Prywatne atrybuty `_name` oraz `_health` z walidacją w setterach. |
| **Atrybuty klasy** | `Animal._next_id` | Współdzielony licznik do automatycznego generowania unikalnych ID. |
| **Polimorfizm** | Metoda `make_sound()` | Ta sama metoda wywoływana na liście różnych podklas (Lew, Słoń, Orzeł). |
| **Przeciążanie operatorów** | `Enclosure`, `Zoo` | Implementacja `__len__`, `__contains__` oraz `__getitem__`. |
| **Wyjątki** | `exceptions.py` | Hierarchia `ZooError` -> `EnclosureFullError` do obsługi błędów logiki. |
| **Kompozycja** | Klasa `Zoo` | Relacja "ma-a" z wybiegami; wybiegi nie istnieją bez obiektu Zoo. |

---
## Historia zmian
* **2026-03-28**: Wersja inicjalna projektu. Przygotowanie pełnej specyfikacji README.md zgodnie z wymaganiami Etapu 1.
=======

User Story 1

As a zookeeper
I want to assign animals to enclosures
So that animals are kept in appropriate habitats

User Story 2

As a veterinarian
I want to access the list of animals
So that I can monitor their health


User Story 3

As a guide
I want to view enclosures
So that I can show them to visitors
>>>>>>> upstream/main
