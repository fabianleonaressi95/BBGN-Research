# GEOM-BB-08 — Annotated bibliography

This bibliography supports the mathematical background of the dossier. A citation establishes provenance, not independent verification of a BBGN claim.

## A. Archimedean polygon bounds and classical geometry

1. **Archimedes**, *Measurement of a Circle*, Proposition 3 (96-gon upper and lower bounds for pi).  
   T. L. Heath translation, pp. 91–98: https://people.math.harvard.edu/archive/archimedes09/pdf/Heath-DC.pdf  
   Also see the critical-text/translation overview: https://geometor.github.io/archimedes/measurement_of_a_circle/index.html  
   **Archimedes**, *On the Sphere and Cylinder*, Book I, Props. 3–6 (construction of inscribed and circumscribed polygons): https://abel.math.harvard.edu/archive/archimedes09/pdf/Heath_Archimedes_Book_1.pdf  
   Use: exhaustion, inscribed/circumscribed polygon bounds, and the historical origin of two-sided geometric estimates. The dossier's n=6,7,8 formulas are modern trigonometric expressions of the same perimeter comparison.

2. **OpenStax**, *Contemporary Mathematics*, §10.4, “Polygons, Perimeter, and Circumference”.  
   https://openstax.org/books/contemporary-mathematics/pages/10-4-polygons-perimeter-and-circumference  
   Use: accessible modern account of the inscribed/circumscribed perimeter inequalities and successive polygon refinement. Background only; the primary source remains Archimedes.

## B. Bipyramids, prisms, antiprisms and polyhedral transformations

3. **“Prism based structural forms”**, *Engineering Structures* 23(1) (2001), 12–21. DOI: https://doi.org/10.1016/S0141-0296(00)00017-1  
   Use: prism/antiprism families, their geometric properties, vertex figures, duals, and structural transformations. Useful for distinguishing a prism from an antiprism rather than treating them as the same carrier.

4. **D. M. Y. Sommerville**, “Isohedral and Isogonal Generalizations of the Regular Polyhedra,” *Proceedings of the Royal Society of Edinburgh* 52 (1933), 251–263. DOI: https://doi.org/10.1017/S0370164600019520  
   Use: truncation and reciprocal/dual constructions for polyhedra, including double-pyramidal families. Historical mathematical source.

5. **EPFL Graph Search**, “Bipyramid”.  
   https://graphsearch.epfl.ch/en/concept/4153  
   Use: concise combinatorial definition: an n-gonal bipyramid has n+2 vertices, 3n edges and 2n triangular faces; the regular right bipyramid is dual to the n-gonal prism. Treat as a reference summary, not as the primary research source.

6. **“The topology of coordination polyhedra and their rearrangements”**, *Polyhedron* 13(13) (1994), 2005–2016. DOI: https://doi.org/10.1016/S0277-5387(00)83483-X  
   Use: coordination-polyhedron transformations and rearrangements; relevant as a comparative vocabulary for polyhedral changes, not as a proof of the BBGN transformations.

7. **Christina Duffield, Daniel Freese, William Holt, Matthias Weber et al.**, “Periodic Polyhedra in Spaces of Constant Curvature,” *Discrete & Computational Geometry* 76 (2026), 91–120.  
   https://link.springer.com/article/10.1007/s00454-025-00764-z  
   Use: recent constructions assembling prisms and antiprisms in constant-curvature settings. Comparative context for repeated polyhedral attachment; not directly a theorem about the finite B6,B7,B8 family.

8. **John H. Conway, Heidi Burgiel & Chaim Goodman-Strauss**, *The Symmetries of Things*, A K Peters/CRC Press, 2008.  
   Use: symmetry and polyhedral transformation language. The repository should specify the exact operator (dual, truncation, rectification/ambo, snub, etc.) rather than use “transformation” generically.

## C. Simplicial transformations and triangulated spheres

9. **U. Pachner**, “PL homeomorphic manifolds are equivalent by elementary shellings,” *European Journal of Combinatorics* 12 (1991), 129–145.  
   Use: Pachner/bistellar moves and equivalence of triangulations of the same PL manifold. The dossier's local edge stellar subdivision is a direct combinatorial construction; general claims about arbitrary triangulations require Pachner's theorem and its hypotheses.

10. **“Separation index of graphs and stacked 2-spheres”**, *Journal of Combinatorial Theory, Series B* (2016).  
    https://www.sciencedirect.com/science/article/pii/S0097316515000886  
    Use: explicit description of 2D bistellar 0-, 1- and 2-moves and their preservation of the underlying triangulated surface.

11. **Benjamin A. Burton**, “The Pachner graph of 2-spheres” (preprint).  
    https://www.maths.usyd.edu.au/u/pubs/publist/preprints/2019/burton-17.pdf  
    Use: definitions of stellar subdivisions, 2–2 edge flips, and the Pachner graph of triangulated 2-spheres.

## D. Graph Laplacians and spectral theory

12. **Robert Grone, Russell Merris & V. S. Sunder**, “The Laplacian Spectrum of a Graph,” *SIAM Journal on Matrix Analysis and Applications* (1989). DOI: https://doi.org/10.1137/0611016  
    Use: graph Laplacian L=D-A, spectral structure and the effect of graph modifications.

13. **D. M. Cvetković, M. Doob & H. Sachs**, *Spectra of Graphs: Theory and Application*, 3rd revised edition, Johann Ambrosius Barth, 1995.  
    Use: general spectral graph theory. The explicit bipyramid characteristic polynomial in GEOM-BB-08 is derived directly from the cycle Fourier modes and the two apex modes; it is not attributed to this source.

## E. Dirichlet forms, Mosco convergence and graph-to-continuum limits

14. **U. Mosco**, “Convergence of convex sets and of solutions of variational inequalities,” *Advances in Mathematics* 3(4) (1969), 510–585.  
    Use: foundational variational convergence framework underlying the liminf/recovery pattern.

15. **Kazuhiro Kuwae & Takashi Shioya**, “Convergence of spectral structures: a functional analytic theory and its applications to Schrödinger operators,” *Communications in Analysis and Geometry* 11(4) (2003), 599–673.  
    Use: generalized Mosco convergence on varying Hilbert spaces and its relation to strong resolvent and semigroup convergence.

16. **Michael Hinz & Alexander Teplyaev**, “Closability, regularity, and approximation by graphs for separable bilinear forms,” *Journal of Mathematical Sciences* 219 (2016), 807–820.  
    https://m.mathnet.ru/php/archive.phtml?jrnid=znsl&option_lang=eng&paperid=6240&wshow=paper  
    Use: approximation of Dirichlet forms by essentially discrete graph energy forms in the Mosco/strong-resolvent sense.

17. **Jeff Calder & Nicolás García Trillos**, “Improved spectral convergence rates for graph Laplacians on epsilon-graphs and k-NN graphs,” *Applied and Computational Harmonic Analysis* 60 (2022), 123–175. DOI: https://doi.org/10.1016/j.acha.2022.02.004  
    Use: convergence rates for graph Laplacians approximating weighted Laplace–Beltrami operators, including numerical experiments on the sphere.

18. **Leon Bungert & Dejan Slepčev**, “Convergence of graph Dirichlet energies and graph Laplacians on intersecting manifolds of varying dimensions,” *Calculus of Variations and Partial Differential Equations* 65 (2026), article 259.  
    https://link.springer.com/article/10.1007/s00526-026-03414-1  
    Use: recent Gamma-convergence of graph Dirichlet energies and spectral convergence on unions of intersecting manifolds. Relevant for the general graph-to-continuum programme; not a direct proof for the BBGN carriers.

19. **Hichem BelHadjAli, Ali BenAmor, Christian Seifert & Amina Thabet**, “On the construction and convergence of traces of forms,” *Journal of Functional Analysis* 277(5) (2019), 1334–1361. DOI: https://doi.org/10.1016/j.jfa.2019.05.017  
    Use: monotone convergence of quadratic forms and implications for Mosco convergence of traces.

## F. Existing BBGN source work to be imported with provenance

20. theorem PR #1981 — Poincaré–Dirichlet–Green–Kubo bridge on Q6:  
    https://github.com/fabianleonaressi95/theorem/pull/1981

21. theorem PR #647 — exact Q6 two-factor Green–Kubo audit:  
    https://github.com/fabianleonaressi95/theorem/pull/647

22. theorem PR #419 — Jitterbug Neumann–Dirichlet response and Q6 Green–Kubo gradients:  
    https://github.com/fabianleonaressi95/theorem/pull/419

23. theorem PR #422 — Q6–Jitterbug quotient and microscopic Green–Kubo stress bridge:  
    https://github.com/fabianleonaressi95/theorem/pull/422

24. theorem PR #1678 — T295, Shape Power and Fano–Dirichlet convergence audit:  
    https://github.com/fabianleonaressi95/theorem/pull/1678

25. theorem PR #1498 — T144, Vesica–Q6 Dirichlet energy and Laplacian commutator:  
    https://github.com/fabianleonaressi95/theorem/pull/1498

26. theorem PR #1500 — T145, Vesica-compressed Q6 Laplacian:  
    https://github.com/fabianleonaressi95/theorem/pull/1500

## Literature-use policy

- Primary and peer-reviewed sources take priority.
- A paper about graph Laplacian convergence does not automatically establish convergence for a fixed Q6 graph or for B_n.
- A polyhedral transformation preserving topology need not preserve edge lengths, Laplacian spectra, Dirichlet energies or inertia.
- Each imported theorem must be accompanied by its exact hypotheses and source location.
- Bibliographic inclusion does not upgrade a BBGN claim from OPEN or NUMERIC to PROVED.
