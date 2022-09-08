#!/usr/bin/fish

set tilts 120 130 150 190 340 350
set temps (seq 600 100 1200)

for i in $tilts
	../xe_diffCal.py xesub_{$i}*/xe_slopes.* &
	echo {$i} tilt done
end
