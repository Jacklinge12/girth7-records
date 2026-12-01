"""Verify the graphs in graphs_girth7.txt: each line "n m graph6".
Checks: graph6 decodes to n vertices and exactly m edges, and the graph has girth >= 7,
i.e. no cycle of length < 7. Method: for every edge uv, a breadth-first search from u in G - uv
must not reach v within 7 - 2 steps (a shorter u-v path plus the edge uv would be a short cycle).
Standard library only. Prints old (K. Marshall 2011 table) vs new for each n.
"""
import sys
OLD = {57: 106, 58: 108, 59: 110, 60: 112, 61: 115, 62: 118, 63: 121, 86: 176, 87: 178, 88: 180, 89: 182, 90: 184, 91: 186, 92: 188, 93: 190, 94: 193, 95: 196, 96: 198, 97: 201, 98: 204, 99: 206, 100: 209, 101: 212, 102: 214, 103: 217, 104: 220, 105: 223, 106: 225, 107: 228, 108: 231, 109: 234, 110: 237, 111: 240, 112: 243, 113: 246, 114: 249, 115: 252, 116: 255, 117: 258, 118: 261, 119: 265, 120: 268, 121: 271, 122: 274, 123: 278, 124: 281, 125: 284, 126: 287, 127: 291, 128: 294, 129: 297, 130: 301, 131: 305, 132: 308, 133: 311, 134: 314, 135: 317, 136: 320, 137: 323, 138: 327, 139: 330, 140: 333, 141: 337, 142: 340, 143: 344, 144: 348, 145: 352, 146: 355, 147: 359, 148: 363, 149: 367, 150: 371, 151: 375, 152: 380, 153: 382, 154: 384, 155: 387, 156: 391, 157: 395, 158: 399, 159: 403, 161: 409, 162: 411, 163: 413, 164: 415, 165: 417, 166: 419, 167: 421, 168: 423, 169: 425, 170: 427, 171: 429, 172: 431, 173: 433, 174: 435, 175: 437, 176: 439, 177: 441, 178: 443, 179: 445, 180: 447, 181: 449, 182: 451, 183: 453, 184: 455, 185: 458, 186: 460, 187: 462, 188: 464, 189: 467, 190: 469, 191: 471, 192: 473, 193: 475, 194: 478, 195: 482, 196: 485, 197: 489, 198: 492, 199: 496, 200: 499, 201: 503, 202: 506, 203: 510, 204: 513, 205: 517, 206: 520, 207: 524, 208: 527, 209: 531, 210: 535, 211: 539, 212: 543, 213: 546, 214: 550, 215: 554, 216: 558, 217: 561, 218: 565, 219: 569, 220: 573, 221: 577, 222: 581, 223: 585, 224: 588, 225: 592, 226: 596, 227: 600, 228: 604, 229: 608, 230: 612, 231: 616, 232: 620, 233: 624, 234: 628, 235: 632, 236: 636, 237: 640, 238: 644, 239: 648, 240: 652, 241: 656, 242: 660, 243: 664, 244: 668, 245: 672, 246: 676, 247: 680, 248: 684, 249: 688, 250: 693, 251: 697, 252: 701, 253: 705, 254: 709, 255: 714, 256: 718, 257: 722, 258: 726, 259: 730, 260: 734, 261: 738, 262: 742, 263: 746, 264: 751, 265: 755, 266: 759, 267: 763, 268: 768, 269: 772, 270: 776, 271: 781, 272: 785, 273: 789, 274: 794, 275: 798, 276: 802, 277: 807, 278: 811, 279: 816, 280: 820, 281: 825, 282: 829, 283: 833, 284: 838, 285: 843, 286: 847, 287: 851, 288: 856, 289: 861, 290: 865, 291: 870, 292: 875, 293: 879}

def g6decode(s):
    d = [ord(c) - 63 for c in s.strip()]
    if d[0] < 63: n, p = d[0], 1
    else: n, p = (d[1] << 12) | (d[2] << 6) | d[3], 4
    bits = [(x >> k) & 1 for x in d[p:] for k in range(5, -1, -1)]
    E = []; i = 0
    for j in range(1, n):
        for a in range(j):
            if bits[i]: E.append((a, j))
            i += 1
    return n, E

def short_cycle_through_edge(adj, u, v, limit):
    # is there a u-v path of length <= limit avoiding edge uv?
    dist = {u: 0}; frontier = [u]
    for d in range(1, limit + 1):
        nxt = []
        for x in frontier:
            for y in adj[x]:
                if (x == u and y == v) or (x == v and y == u): continue
                if y not in dist:
                    if y == v: return True
                    dist[y] = d; nxt.append(y)
        frontier = nxt
    return False

G = 7
ok = True
for line in open('graphs_girth7.txt'):
    if line.startswith('#') or not line.strip(): continue
    n, m, s = line.split(); n = int(n); m = int(m)
    nn, E = g6decode(s)
    assert nn == n, (n, nn)
    assert len(E) == m, (n, m, len(E))
    adj = [set() for _ in range(n)]
    for a, b in E: adj[a].add(b); adj[b].add(a)
    bad = any(short_cycle_through_edge(adj, a, b, G - 2) for a, b in E)
    status = 'OK' if not bad else 'FAIL'
    ok &= not bad
    print(f'n={n}: {m} edges, girth>={G}: {status}   (previous best known {OLD[n]}, +{m - OLD[n]})')
print('ALL OK' if ok else 'SOME FAILED')
