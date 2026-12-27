# law cells: walk and lot goals, view from both ends; then 241 without the plain rivals
for gl in 0 1; do for c in "4 3 61 0.9" "4 3 121 0.9" "5 1 31 0.8" "5 1 61 0.8" "5 1 121 0.8" "5 2 61 0.9" "5 2 121 0.9" "5 3 61 0.9" "5 3 121 0.9"; do ./bigR $c 40 77 8000000 $gl 0; done; done
for c in "4 3 241 0.9" "5 2 241 0.9" "5 3 241 0.9"; do ./bigR $c 40 77 8000000 0 0 skip; done
