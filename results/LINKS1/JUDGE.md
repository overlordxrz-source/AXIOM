# What a judge does with each passage
Each card holds the title of a scientific paper and one to three sentences of its abstract. The authors say that something is equivalent, identical, analogous or mapped to something else. Judge only what the passage itself says or plainly implies. "No" is a full answer and often the right one.

|name|value|
|---|---|
|`card`|number of the card, as text|
|`a`, `b`|the two things that are put side by side, in a few words each ("" if there are not two)|
|`field_a`, `field_b`|one of: physics, chemistry, biology and medicine, brain and mind, ecology, earth and climate, engineering, economics and finance, social science, computing, mathematics, statistics, other|
|`fields`|2 = really different fields; 1 = two clearly different areas inside one field, or one side is pure mathematics or statistics; 0 = the same subject told in two ways, or only one thing|
|`own`|1 if **each** side is a thing or problem people study for its own sake, with questions of its own. 0 if one side is just the mathematical model, method or notation *for* the other|
|`claim`|`same`: the authors say that equations, relations or problems are the same or turn into each other exactly (also "in the limit", "under these conditions"). `similar`: alike, analogous, comparable, without saying that the relations are the same. `borrowed`: a method or picture is taken over. `none`: no such claim|
|`shared`|if `claim` is `same`: what the shared build is, in at most ten words, without names of things of either field ("" otherwise)|
|`sure`|.5 to 1|

A shared build may be called an analogy by the authors: if they say that the *equations or relations* agree, it is `same`. Work alone; do not look anything up.
