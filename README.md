# Status zamówienia

Strona, na której kupujący sprawdza status swojego zamówienia (link z maila od sprzedającego).

- Sama strona nie zawiera żadnych danych. Po losowym kluczu z linku (`?t=…`) pobiera gotowy, bezpieczny skrót statusu przez publiczną funkcję `order_status` w Supabase.
- Klucz `sb_publishable_…` jest kluczem publicznym (do użytku w przeglądarce). Daje dostęp tylko do tej funkcji; wszystkie tabele mają włączone RLS.
- W skrócie nie ma danych osobowych, kodu odbioru, cen ani informacji o dostawcy.
