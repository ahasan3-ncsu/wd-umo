#!/usr/bin/fish

set tilts 120 130 150 190 340 350
set temps (seq 600 100 1200)

for i in $tilts
	for j in $temps
		cd xesub_{$i}at{$j}
		../../xe_linReg.py xe_msd.* &
		cd ../
	end
	wait
end
