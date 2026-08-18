# Python Recursion Best Practices

See repository koondab levinud vead rekursiivsete funktsioonide kirjutamisel Pythonis ja nende korrektseid lahendusi. 

Eesmärk on harjutada rekursiooni loogikat ja vältida tüüpilisi "lõputu tsükli" või ebaefektiivse koodi probleeme.

## Sisukord
1. **Missing Base Case** - Kuidas peatada rekursiooni.
2. **Incorrect Base Case** - Peatamistingimuste õige haldamine.
3. **No Progress** - Kuidas jõuda samm-sammult baasjuhuni.
4. **Too Many Recursive Calls** - Optimeerimine läbi memoization'i.
5. **Wrong Return Statement** - Funktsiooni väljundi tagastamine.

## Pro Tips
- Defineeri alati selge baasjuht (base case).
- Veendu, et iga järgnev kutse viib sind baasjuhule lähemale.
- Kasuta keeruliste rekursioonide puhul memoization'it.
- Suurte sisendite korral eelista iteratsiooni (tsükleid), et vältida *recursion limit*'it.
