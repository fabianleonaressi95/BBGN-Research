# BRIDGE-02 — Yijing, codici diagonal-coherent e anisotropia di Q6

**Stato complessivo:** `CONJECTURAL_BRIDGE`.

- `EXACT_CERTIFICATE`: identificazione dei 64 esagrammi con \\(\\mathbb F_2^6\\), decomposizione in due trigrammi, codice \\(C_A\\), duale, hull diagonale e simmetria di inversione delle sei coordinate, secondo Kim.
- `EXACT_CERTIFICATE`: commutazione antipodale del blocco vettoriale verificata razionalmente dal test esistente per il caso A e i parametri `EPS[0], MU[0]`.
- `EXACT_CERTIFICATE`: inerzie degli endpoint A/B `[7,6,6,7]`, certificate separatamente in BRIDGE-01.
- `NUMERIC`: valori degli autovalori vicini a zero riportati nell'analisi di lavoro; non sono ancora rigenerati da un test numerico versionato.
- `OPEN`: identificazione del modo critico con un sottospazio del codice di Kim, e interpretazione causale in termini di K'un.

## 1. Fonte e convenzioni

Jon-Lark Kim, *Extremal diagonal-coherent binary codes: shortened Hamming cores, deep holes, and 64 I-Ching hexagrams*, preprint caricato come `2610.33676v1`. I risultati specifici per sei coordinate sono nelle sezioni 4–5 (in particolare Proposizioni 4.5–4.6 e Corollario 4.7); la generalizzazione è nella sezione 6.

Fissiamo yin (=0), yang (=1), con le sei linee ordinate dal basso verso l'alto. Identifichiamo
\\[
q=(l_X,l_Y,l_Z\\mid r_X,r_Y,r_Z)\\in\\mathbb F_2^3\\oplus\\mathbb F_2^3.
\\]
Il primo trigramma è quello inferiore, il secondo quello superiore. La mappa è una biiezione fra i 64 esagrammi e \\(Q_6=\\mathbb F_2^6\\); l'assegnazione X,Y,Z alle tre posizioni è una convenzione di coordinate del progetto, non una proprietà dimostrata dall'articolo di Kim.

- K'un/Terra–Terra è (000\\mid000), l'origine.
- Ch'ien/Cielo–Cielo è (111\\mid111), il vertice antipodale.
- La complementarità (J(q)=q+(111\\mid111)) scambia ogni parola con il suo complemento bit-a-bit.

Attenzione: l'inversione dell'ordine delle sei linee \\(\\tau(q_0,\\ldots,q_5)=(q_5,\\ldots,q_0)\\) non è il semplice scambio dei due trigrammi. In coordinate a canali:
\\[
\\tau(L\\mid R)=(\\operatorname{rev}R\\mid\\operatorname{rev}L).
\\]

## 2. Il sottospazio diagonale e il codice dei quattro esagrammi

La diagonale dei trigrammi coincidenti è
\\[
\\Delta_3=\\{(u,u):u\\in\\mathbb F_2^3\\}.
\\]
Contiene otto esagrammi. Il codice
\\[
C_A=\\langle101101,011011,000111\\rangle
\\]
ha parametri \\([6,3,3]\\) e
\\[
C_A\\cap\\Delta_3
=H
=\\{(u,u):\\operatorname{wt}(u)\\equiv0\\pmod2\\}.
\\]
Pertanto l'intersezione contiene esattamente quattro esagrammi diagonali:
\\[
000\\mid000,\\quad
011\\mid011,\\quad
101\\mid101,\\quad
110\\mid110.
\\]
Nella nomenclatura dell'Yijing sono K'un, Xun, Li e Dui, con la convenzione di ordinamento dichiarata sopra.

Il duale è
\\[
C_A^\\perp
=\\langle101101,011011,111000\\rangle,
\\qquad C_A\\cap C_A^\\perp=H.
\\]
L'inversione delle sei coordinate soddisfa \\(\\tau(C_A)=C_A^\\perp\\). Kim dimostra inoltre che questi sono i due codici diagonal-coherent estremali di lunghezza sei. Il codice non è l'intero insieme dei 64 esagrammi: è un sottoinsieme di otto parole.

## 3. Deep holes e ruolo distinto di K'un e Ch'ien

Il codice (C_A) ha otto parole; i sei coset ottenuti aggiungendo i vettori unitari hanno complessivamente 48 parole; rimane un coset di otto deep holes:
\\[
\\mathbb F_2^6
=C_A\\;\\sqcup\\;
\\bigsqcup_{i=0}^{5}(C_A+e_i)
\\;\\sqcup\\;
(C_A+001001).
\\]
Le cardinalità sono (8+6\\cdot8+8=64). In particolare K'un (000000) appartiene a (C_A), mentre Ch'ien (111111) appartiene al coset dei deep holes, poiché (111111+001001=110110\\in C_A).

Questo fatto è combinatorio e di teoria dei codici. Non implica che K'un sia un autovettore, una modalità spettrale o un sito privilegiato della matrice d'inerzia.

## 4. Generalizzazione diagonal-coherent

Per (2m) coordinate Kim considera
\\[
\\iota(u)=(u,u),\\qquad
\\Delta_m=\\iota(\\mathbb F_2^m).
\\]
Per codici binari con distanza minima almeno 3 dimostra il limite
\\[
|C\\cap\\Delta_m|\\leq 2^{m-1},
\\]
con uguaglianza precisamente quando l'intersezione è l'immagine del codice di peso pari (E_m). Per la famiglia estremale di distanza 3, la ridondanza minima è
\\[
r_0(2m)=\\lceil\\log_2(2m+1)\\rceil,
\\]
e si ottengono codici \\([2m,2m-r_0(2m),3]\\). La forma normale della matrice di controllo è
\\[
M(A,\\eta)=
\\begin{pmatrix}A&A\\\\
\\eta&\\eta+\\mathbf1
\\end{pmatrix}.
\\]
La distanza è 4 esattamente quando le colonne di (A) formano un insieme sum-free; questo criterio non dipende da \\(\\eta\\). Per (m=3) si recupera il caso degli esagrammi.

Questi teoremi sono risultati sui codici binari; non forniscono, da soli, una decomposizione spettrale delle matrici di PR #12.

## 5. Ponte con il fascio vettoriale di PR #12

La costruzione del repository usa la metrica completa
\\[
H(\\varepsilon)=\\operatorname{diag}(1+\\varepsilon,1-\\varepsilon,1,1).
\\]
La prima coordinata è il blocco scalare; le ultime tre sono le coordinate della fibra vettoriale. Di conseguenza la metrica ristretta alla fibra vettoriale è proprio
\\[
H_{\\rm vec}(\\varepsilon)
=\\operatorname{diag}(1-\\varepsilon,1,1).
\\]
Non c'è contraddizione fra le due espressioni: la prima è la matrice completa (4\\times4), la seconda è il suo blocco vettoriale (3\\times3).

Con (B_p) che rappresenta l'inclusione delle fibre locali nelle coordinate ((X,Y,Z)), il proiettore locale è
\\[
\\Pi_X^{(p)}=B_p^T(e_Xe_X^T)B_p.
\\]
Sul solo blocco vettoriale il fascio è quindi
\\[
M_{\\rm vec}(\\varepsilon,\\mu)
=M_{\\rm vec}(0,\\mu)
-\\varepsilon\\left(
D_{1,\\rm vec}^T\\Pi_X^{(2)}D_{1,\\rm vec}
-\\mu\\Pi_X^{(1)}
\\right).
\\]
Questa è la perturbazione anisotropa lungo X (Est–Ovest) descritta nella formulazione di lavoro. La certificazione d'inerzia degli endpoint in BRIDGE-01 verifica il conteggio degli autovalori negativi, non identifica da sola il modo critico con una classe di esagrammi.

## 6. Simmetria antipodale del blocco vettoriale

L'involuzione sui vertici (J(v)=(1-v_0,\\ldots,1-v_5)) manda ogni simplesso nella sua immagine antipodale e conserva il supporto (I(\\sigma)). La permutazione indotta sulle coordinate locali del blocco vettoriale commuta con il pencil nella verifica esatta implementata nel test `test_antipodal_J_commutation_exact_over_Q):
\\[
J M_{\\rm vec}(\\varepsilon,\\mu)J^T
=M_{\\rm vec}(\\varepsilon,\\mu),\\qquad J^2=I.
\\]
Per la Famiglia A, la permutazione accoppia le 1128 coordinate vettoriali in 564 coppie, da cui le dimensioni 564+564 dei due settori propri. Il test attualmente versionato verifica esattamente il caso `A_VECS, EPS[0], MU[0]`; l'estensione automatica a entrambi i parametri e alla Famiglia B resta da aggiungere prima di dichiarare la copertura CI universale.

## 7. Spettro: risultati e limiti

Gli endpoint esatti di BRIDGE-01 sono:
| Endpoint | \\(n_-\\) | Stato |
|---|---:|---|
| A_left | 7 | `EXACT_CERTIFICATE` |
| A_right | 6 | `EXACT_CERTIFICATE` |
| B_left | 6 | `EXACT_CERTIFICATE` |
| B_right | 7 | `EXACT_CERTIFICATE` |

I valori riportati nell'analisi numerica per A_left e A_right sono \\(\\lambda_7\\approx-1.033\\cdot10^{-5}\\) e \\(\\lambda_7\\approx+9.8\\cdot10^{-7}\\), rispettivamente; per \\(\\varepsilon=0,\\mu=\\mu_{left}\\) sono riportati sei autovalori negativi e margini numerici lontani da zero. Questi valori sono `NUMERIC`, non sono riprodotti dal test CI corrente e devono essere accompagnati da script, tolleranze, residui e vettori normalizzati prima di essere trattati come certificati.

Non è stata dimostrata una localizzazione del modo critico su K'un. Le percentuali di energia per settori \\(L,R\\) o per tipi di spigolo non sono considerate certificate in questo dossier finché non viene archiviato il vettore numerico, insieme alla convenzione di norma e alla procedura di aggregazione.

## 8. Cosa resta da dimostrare

1. Costruire e testare esplicitamente la rappresentazione dei due codici (C_A,C_A^\\perp) nelle coordinate ordinate del repository, incluse le mappe di trigramma e l'inversione \\(\\tau\\).
2. Calcolare i blocchi (J=+1) e (J=-1) e verificare in quale settore cade il modo responsabile del salto d'inerzia.
3. Produrre il vettore critico e verificare se le sue componenti hanno una relazione con \\(C_A\\), \\(C_A^\\perp\\), (H\\) o i coset di deep holes.
4. Distinguere la simmetria antipodale (J) dalla diagonalità dei trigrammi \\(L=R\\): sono due involuzioni/strutture differenti.
5. Solo dopo questi test valutare se il linguaggio dell'Yijing offre una descrizione strutturale utile della rottura anisotropa. L'eventuale nesso causale con K'un resta `OPEN`.

**Conclusione:** la corrispondenza (Q_6leftrightarrow) 64 esagrammi e il codice diagonal-coherent di Kim forniscono una struttura binaria esatta da confrontare con il fascio vettoriale. Non dimostrano che K'un causi l'attraversamento di \\(\\lambda_7\\).
