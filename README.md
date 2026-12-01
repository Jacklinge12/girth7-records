# New lower bounds for ex(n; {C3, C4, C5, C6}) (graphs of girth ≥ 7), 90 ≤ n ≤ 200

**Problem.** ex(n; {C3,…,C6}) is the largest number of edges in a graph on n vertices with no cycle of length 3, 4, 5 or 6, i.e. of girth at least 7 (Turán-type extremal number; Lazebnik–Wang, Garnick et al., Abajo–Balbuena–Diánez, Marshall). Exact values are known only for small n (Afzaly–McKay give exact values up to n = 52 and lower bounds to n = 56 at <https://users.cecs.anu.edu.au/~bdm/data/extremal.html>). For larger n only lower bounds from explicit graphs are known.

**Previous best known values.** The most recent compilation we found is the table of K. Marshall, *Extremal networks and connectivity*, PhD thesis, University of Newcastle (Australia), 2011, Appendix B, Table B.3 ("Summary of known values of ex(n;6)", n ≤ 200), which combines the earlier constructions of Garnick–Kwong–Lazebnik, Abajo–Balbuena–Diánez (2010, all n ≤ 300) and Marshall's own GAP-algorithm results. Thesis: <https://openresearch.newcastle.edu.au/articles/thesis/Extremal_networks_and_connectivity/29001785>. We found no later improvement (searches December 2026).

**New bounds.** For each order n listed below we give an explicit graph of girth exactly 7 with more edges than the previous lower bound (n = 160, 162–165 and 170–178 are not improved):

| n | old | new | | n | old | new | | n | old | new |
|---|---|---|---|---|---|---|---|---|---|---|
| 90 | 184 | **187** | | 123 | 278 | **283** | | 156 | 391 | **401** |
| 91 | 186 | **189** | | 124 | 281 | **286** | | 157 | 395 | **402** |
| 92 | 188 | **191** | | 125 | 284 | **289** | | 158 | 399 | **404** |
| 93 | 190 | **194** | | 126 | 287 | **293** | | 159 | 403 | **406** |
| 94 | 193 | **196** | | 127 | 291 | **296** | | 161 | 409 | **410** |
| 95 | 196 | **199** | | 128 | 294 | **299** | | 166 | 419 | **420** |
| 96 | 198 | **202** | | 129 | 297 | **303** | | 167 | 421 | **422** |
| 97 | 201 | **205** | | 130 | 301 | **306** | | 168 | 423 | **424** |
| 98 | 204 | **208** | | 131 | 305 | **309** | | 169 | 425 | **427** |
| 99 | 206 | **211** | | 132 | 308 | **313** | | 179 | 445 | **447** |
| 100 | 209 | **214** | | 133 | 311 | **316** | | 180 | 447 | **450** |
| 101 | 212 | **217** | | 134 | 314 | **319** | | 181 | 449 | **453** |
| 102 | 214 | **220** | | 135 | 317 | **323** | | 182 | 451 | **457** |
| 103 | 217 | **223** | | 136 | 320 | **326** | | 183 | 453 | **461** |
| 104 | 220 | **226** | | 137 | 323 | **329** | | 184 | 455 | **464** |
| 105 | 223 | **229** | | 138 | 327 | **333** | | 185 | 458 | **467** |
| 106 | 225 | **232** | | 139 | 330 | **336** | | 186 | 460 | **471** |
| 107 | 228 | **235** | | 140 | 333 | **340** | | 187 | 462 | **474** |
| 108 | 231 | **237** | | 141 | 337 | **344** | | 188 | 464 | **477** |
| 109 | 234 | **240** | | 142 | 340 | **347** | | 189 | 467 | **481** |
| 110 | 237 | **243** | | 143 | 344 | **350** | | 190 | 469 | **485** |
| 111 | 240 | **246** | | 144 | 348 | **354** | | 191 | 471 | **488** |
| 112 | 243 | **248** | | 145 | 352 | **358** | | 192 | 473 | **492** |
| 113 | 246 | **252** | | 146 | 355 | **361** | | 193 | 475 | **496** |
| 114 | 249 | **255** | | 147 | 359 | **365** | | 194 | 478 | **499** |
| 115 | 252 | **258** | | 148 | 363 | **369** | | 195 | 482 | **502** |
| 116 | 255 | **261** | | 149 | 367 | **372** | | 196 | 485 | **506** |
| 117 | 258 | **263** | | 150 | 371 | **376** | | 197 | 489 | **510** |
| 118 | 261 | **267** | | 151 | 375 | **380** | | 198 | 492 | **513** |
| 119 | 265 | **270** | | 152 | 380 | **384** | | 199 | 496 | **517** |
| 120 | 268 | **273** | | 153 | 382 | **388** | | 200 | 499 | **521** |
| 121 | 271 | **277** | | 154 | 384 | **392** | |  | |  |
| 122 | 274 | **279** | | 155 | 387 | **396** | |  | |  |

## Files
- `graphs_girth7.txt` — one graph per line: `n m graph6`.
- `verify.py` — standard library only, about a minute. For every graph it checks that the graph6 string decodes to n vertices and exactly m edges, and that for every edge uv there is no u–v path of length ≤ 5 avoiding uv (so no cycle of length ≤ 6). It prints old vs new for each n.

## How they were found
Computer search run by an AI coding agent (Claude). Start: the incidence graph of the generalized quadrangle W(4) (170 vertices, 425 edges, girth 8) for n ≤ 169, and of W(5) (312 vertices, 936 edges, girth 8) for n = 179–200. "Down run": repeatedly delete a minimum-degree vertex, then run a local search that (a) re-inserts a random vertex joined to a maximum set of vertices pairwise at distance ≥ 5 (exact maximum clique), and (b) greedily adds every edge joining two vertices at distance ≥ 6; the best graph per order is kept. Because girth 7 (not 8) is required, the search adds edges that create 7-cycles, so the graphs are not bipartite and are not simply subgraphs of W(4).

Verified with two independent programs: a breadth-first-search girth computation (all girths = 7) and `verify.py` (edge-by-edge path check); the search program also re-checks girth before writing each graph.
