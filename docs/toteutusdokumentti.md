# Toteutusdokumentti

## Ohjelman yleisrakenne

Ohjelmassa on toteutettuna seuraavat komponentit:

`main.py`: 
Vastaa koko ohjelman toiminnasta eri komponenttien välillä. Sisältää komentorivikäyttöliittymän. Käyttöliittymässä on valikko, jossa käyttäjä valitsee joko avainparin luomisen, viestin salaamisen tai sen purkamisen.

`generator.py`:
Koostuu kahdesta eri funktiosta: `primegen` ja `keygen`. `primegen`-funktio luo alkuluvut, joita käytetään `keygen`-funktion toimesta julkisen ja yksityisen avaimen generoinnissa. 

`sieve_of_eratosthenes.py`:
`sieve` toteuttaa Eratostheneen seulan, joka generoi pienimmät alkuluvut. Näitä tarvitaan, jotta ei-alkulukuisuuden tunnistaminen `primegen`-funktiossa olisi tehokkaampaa.

`rsa.py`:
Koostuu salauksen ja purkamisen toteuttavista funktioista `encrypt` ja `decrypt`. Nämä sisältävät RSA:n keskeisimmät salaus- ja purkufunktiot. Funktioissa käytetään Pythoniin sisäänrakennettua modulaarista potenssiinkorotusta `pow`.

`miller_rabin.py`:
`miller_rabin` toteuttaa Miller–Rabinin probabilistisen alkulukutestin. Testiä käytetään selvittämään, onko `primegen`-funktion luoma alkulukuehdokas alkuluku. Algoritmi esittää luvun `n - 1` muodossa `2^r * s`, missä `s` on oltava pariton. Tämän jälkeen alkulukuehdokasta testataan satunnaisesti valittujen kantalukujen ja modulaarisen potenssiinkorotuksen avulla. Jos jokin testikierroksista osoittaa luvun olevan komposiittiluku, algoritmi hylkää ehdokkaan. Testi suorittaa 40 kierrosta, jos ehdokasta ei hylätä millään kierroksella. 40 kierroksen jälkeen algoritmi hyväksyy alkulukuehdokkaan alkuluvuksi, mitä se on erittäin suurella todennäköisyydellä. Todennäköisyys komposiittiluvun virheelliselle hyväksymiselle (false positive) on korkeintaan 4^-40.

## Saavutetut aika- ja tilavaativuudet

- **Miller–Rabin:** Aikavaativuus O(t log³ n), Tilavaativuus O(log n)
- **Eratostheneen seula:** Aikavaativuus O(n log log n), Tilavaativuus O(n)
- **RSA-salaus:** Aikavaativuus O(k² log e), Tilavaativuus O(k)
- **RSA-dekryptaus:** Aikavaativuus O(k² log d), Tilavaativuus O(k)

## Työn mahdolliset puutteet ja parannusehdotukset

Ohjelma ei ole missään nimessä täydellinen RSA-salausalgoritmi, jota voisi oikeasti hyödyntää. Tärkein syy tälle on, ettei ohjelmassa ei ole toteutettu paddingia (täyte), eli OAEP:ta. Ilman OAEP:ta, joka hyödyntää satunnaisuutta ja kaksikierroksista Feistel-verkkoa, ohjelma toimii deterministisesti, eli se tuottaa samalle tekstille samalla avaimella aina saman ciphertextin. Siksi se ei sovellu käyttöön. Toisekseen ohjelmassa voi salata vain lyhyitä syötteitä kerrallaan, koska salattavaa syötettä vastaavan kokonaisluvun on oltava modulusta pienempi.

Ohjelmassa on komentorivikäyttöliittymä, joka on selkeä ja riittävä projektia ajatellen, mutta hieman kömpelö, koska se edellyttää suurten kokonaislukujen copypastaamista terminaalissa.

## Laajojen kielimallien käyttö

Työn tekemisen tukena on käytetty läpi projektin ChatGPT:n GPT-6.2-mallia. Projektin alussa suunnitellessani ohjelman raameja ja komponentteja pyysin vahvistusta ideoilleni ja ehdotuksia ohjelman vaiheittaiselle toteuttamiselle, jotta varmistuisin siitä, etten ole ajautumassa väärille raiteille. Olen pyytänyt kehitysehdotuksia etenkin yksikkötesteille, sekä hyödyntänyt tekoälyä joskus myös bugien löytämisessä. Lisäksi olen pyytänyt tekoälyä selittämään joitakin projektissa tarvittavia algoritmeja. Tässä olen huomannut tekoälyn olevan usein parempi kuin löytämäni tekstilähde.

## Lähteet

- [Brainwave - The RSA Encryption Algorithm](https://youtu.be/hm8s6FAc4pg)
- [João Pedro Schmitt - Cryptography Algorithm RSA](https://joaoschmitt.wordpress.com/2018/09/17/cryptography-algorithm-rsa/)
- [Ben Lynn - Number Theory: Primality Tests (Stanford University)](https://crypto.stanford.edu/pbc/notes/numbertheory/millerrabin.html)
- [Purplemind - How To Find Massive Primes in Seconds](https://www.youtube.com/watch?v=tBzaMfV94uA)
- [GeeksforGeeks - Sieve of Eratosthenes](https://www.geeksforgeeks.org/dsa/sieve-of-eratosthenes/)
- [CP-Algorithms - Sieve of Eratosthenes](https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html)
- [Menezes, van Oorschot & Vanstone - Handbook of Applied Cryptography, luvut 2, 4 ja 8](https://cacr.uwaterloo.ca/hac/)

