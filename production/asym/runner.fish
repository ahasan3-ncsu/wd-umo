#!/usr/bin/fish

set tilts 110 130 190 350
set temps (seq 600 100 1200)

for i in $tilts
	for j in $temps
		cd asym_{$i}at{$j}
		../../clfMsdLinReg.py buff_msd.* &
		#pwd
		cd ../
	end
end
