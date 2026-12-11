# Two native nine-colour donors with five sites that cannot be singletons

Agent B. These 16-site constructions retain the labelled 11-site (K_6\vee C_5) Sulanke donor. New vertices were placed on actual faces rather than identifying copies after the fact. Both graphs are biplanar and exactly nine-chromatic. They are building blocks, not ten-colour witnesses.

- **16/75 (39+36):** put a true five-clique outside the old eleven sites; each new vertex meets a three-site cover of the five independent rim pairs.
- **16/80 (40+40):** place a separate centre adjacent to five old clique sites and a three-site rim cover. The other four new sites form a clique, connect to the remaining old clique site, and choose rim contacts so no missed rim site is shared with the centre. This trades the old-to-new and new-to-new contacts rather than putting the entire second bank against the same rim aperture.

Both labelled graphs have independence number at most two. In an ordinary nine-colouring of either graph there are exactly two singleton classes. The old eleven sites already use all nine hues (the (K_6) and (C_5) are completely joined), so **none of the five added sites can be a singleton**. This gives a native alternative to the 17-site donors where the singleton can be exposed anywhere. The exact possible singleton-site pairs number **45** and **40**, respectively. The receiver problem is now to use the five sites that always repeat another hue, instead of demanding access to every singleton site in a factor-critical body.

`python3 verify.py` checks both edge partitions by rotation face walks, the literal old join, the alpha-two condition, proper nine-words, and every singleton-site pair by exact perfect matching of its complement. No solver dependency.
