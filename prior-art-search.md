# Prior-art search: longest shortest solution of the three-jug puzzle (December 2026)

Question: Stan Wagon, Problem of the Week 1204 (23 March 2015), "Are there any cases that are worse than (4/3)(A-2)?"

Searched: Wagon's page and archive; the web in English, German and Russian; Stack Exchange (5 sites); OpenAlex (24 queries); arXiv; OEIS;
the registry lefttosolve2/open-math-agents on GitHub; the contents list of Velleman-Wagon, Bicycle or Unicycle? (2020).

Closest earlier work
- Wagon 2015: the question, the family (6k+2, 6k+1, 4k+1) of W. Jarnicki, computations of R. Pratt and Jarnicki, no general proof.
- P. Zielinski 2015: sketch for T = A with the bound A+1. Our Theorem 2 proves and extends it. This is credited.
- Hegde-Kulamarva 2023 (arXiv 2308.13868): state graph of three jugs, no bound for the length.
- Frei-Rossmanith-Wehner, Jaeger-Lehtilae: a different puzzle (pouring doubles the content).

No proof of an upper bound for all T and no answer to the question was found.

Limits: Google Books did not answer (error 429), the index of Bicycle or Unicycle? was not seen, private work of the people named by Wagon is unknown to us.
Before submission it would be sensible to ask Stan Wagon whether the question was answered later.

## Second check, 23 December 2026

- Fresh web searches, arXiv (8 queries) and a new reading of Wagon's page, Zielinski's notes and Hegde-Kulamarva v4: no proof of an upper bound for all T, no answer to the question.
- Found an omission in our paper: Zielinski's notes (section 6) conjecture d <= W+3 for any amount of water W <= (A+B+C)/2. Now credited. We do not prove it for W > A. checks/zielinski_conjecture.c: for all A <= 26 the distance is at most W+1.
- Not checked: OpenAlex refused this time (error 429); https://vamshij.com/books/wagon/ (solutions to Wagon's problems) could not be reached; the book Bicycle or Unicycle? was not seen.

## Third check, 23 December 2026: Zielinski's conjecture d <= W+3

The paper now proves it for whole litres (Theorem 4 and Corollary 1), with the better bound W+1; for real contents it is false.
- Searched for an earlier proof: the registry of open-math-agents, Stack Exchange, the web, zbMATH, Crossref, arXiv. None found.
- New citation: McDiarmid and Ramirez Alfonsin, Sharing jugs of wine, Discrete Math. 125 (1994) 279-287. Only the abstract could be read (the publisher's page refused); according to it the paper treats A = B+C with the largest jug full.
