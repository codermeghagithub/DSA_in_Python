 # **algo of Krushkal
#  MST-KRUSKAL(G, w)

# 1. A = {}

# 2. For each vertex v in G.V
#        MAKE-SET(v)

# 3. Sort all edges of G.E
#    in non-decreasing order of weight.

# 4. For each edge (u, v) in sorted order

#        If FIND-SET(u) != FIND-SET(v)

#             A = A ∪ {(u, v)}

#             UNION(u, v)

#        If |A| == |V| - 1
#             break -->

# 5. Return A