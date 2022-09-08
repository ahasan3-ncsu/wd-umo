#!/usr/bin/fish

set comps 0.0 0.16 0.22 0.25 1.0
set temps (seq 600 100 1200)

for i in $comps
	../diffuCal.py nogb_{$i}*/clf_slopes.* &
	echo {$i} tilt done
end
