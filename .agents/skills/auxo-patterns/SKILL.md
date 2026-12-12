---
name: auxo-patterns
description: Explore customer segments, PCA, clustering or a network of relationships when no known answer exists. Test whether the apparent structure is useful.
---

# Patterns · Could the representation be creating the result?

Begin with what would make two cases meaningfully similar or a connection important. Build one row per intended case or one edge per intended relationship. Compare the representation with a few actual pairs. Exclude identifiers, inspect missingness and check whether exposure time alone explains the pattern.

## Groups and dimensions

Choose units and transformations deliberately. Compare scaled and original features. A variable measured in cents can dominate one measured in years. For correlated numeric features, inspect principal component loadings and the fraction of variation kept. High variation can reflect noise.

Compare a simple rule with candidate groupings. K-means favors compact groups. Try a density method for irregular shapes with noise, or a hierarchy for nested groups. Compare several settings, seeds and subsets. Inspect group sizes, original units and boundary cases alongside a separation score. Compare assignments on overlapping cases using a label-independent measure such as adjusted Rand index. Avoid treating islands on a two-dimensional embedding as proof of real groups.

## Connections

Define nodes, direction, time window and what a weight means. Decide how to treat repeats, self-links, isolated nodes and separate components. For direct reach count distinct neighbors. For potential bridges compare betweenness and what disconnects if a node is removed. Shortest paths need distances. A high interaction count may instead mean a strong, close tie.

Check how findings change if you vary the window or exclude one unusually active case. State which conclusions survived and whether they help a real decision. With weak structure, describe a continuum or uncertainty instead of assigning permanent labels.
