# Toteutusdokumentti

## Ohjelman yleisrakenne

Ohjelmassa on seuraavat komponentit:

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

## suorituskyky- ja O-analyysivertailu

## Työn mahdolliset puutteet ja parannusehdotukset

## Laajojen kielimallien käyttö

Työn tekemisen tukena on käytetty läpi projektin ChatGPT:tä. Projektin alussa suunnitellessani ohjelman raameja ja komponentteja pyysin vahvistusta ideoilleni ja ehdotuksia ohjelman vaiheittaiselle toteuttamiselle, jotta varmistuisin siitä, etten ole ajautumassa väärille raiteille. Olen pyytänyt kehitysehdotuksia etenkin yksikkötesteille, sekä hyödyntänyt sitä joskus myös bugien löytämisessä. Lisäksi olen komentanut tekoälyä selittämään joitakin projektissa käytettyjä matemaattisia algoritmeja. Tässä olen huomannut tekoälyn olevan usein parempi kuin löytämäni tekstilähde.

## Lähteet

Aika- ja tilavaativuuksiin: 
[sieve-of-eratosthenes](https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html)
[Handbook of Applied Cryptography, luvut 2, 4, 8](https://cacr.uwaterloo.ca/hac/)

