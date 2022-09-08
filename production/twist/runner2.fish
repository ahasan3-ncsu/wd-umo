#!/usr/bin/fish

set tilts 110 230
set temps (seq 600 100 1200)

for i in $tilts
	../diffuCal.py twist_{$i}*/clf_slopes.* &
	echo {$i} tilt done
end
