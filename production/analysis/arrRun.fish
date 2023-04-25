#!/usr/bin/fish

set tilts 120 130 150 190 340 350

for i in $tilts
	echo $i >> xenon.dat
	./arrXe.py xenon/xe_diff.xesub_{$i} >> xenon.dat
end
