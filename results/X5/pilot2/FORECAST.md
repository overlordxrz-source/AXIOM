# X5 pilot 2 forecasts (before running; exploratory, same throwaway bodies 9105/9106, target 9401)

`free`: symbols are free vectors, as before. `state`: each symbol is one number, a turn of the wheel, seen through the frozen encoder; it cannot leave the circle.
* a (.55) free: wrong mlp relations (half, quarter) stay ≥ .30 below undo-mlp (.932) on x−y, mean.
* b (.75) free: at least one wrong relation reaches ≥ .60 on −(x+y), so free symbols cannot test a relation's meaning there.
* c (.40) state: the best of three starts reaches ≥ .90 on x+y for both bodies. Fear: frequencies get stuck with so few numbers.
* d (.35) state + undo ≥ .60 on x−y and −(x+y), mean.
* e (.93) state: none and half ≤ .20 on both. This is algebra for an exact body.
* f (.30) state with three separate symbol sets ≥ .60 on x−y or the isotope, mean.
* g (.90) the same stays ≤ .20 on D24. Z2×Z24 may reach about .50 through its Z24 part.
Decision: if c or d holds, X5 is built on `state` symbols, where a correspondence means "this symbol is this position of the wheel". If both miss and a holds, X5 uses free symbols on x−y only. If all three miss, stop.
