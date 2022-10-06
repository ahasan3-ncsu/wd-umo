#!/usr/bin/fish

set tilts 120 130 150 190 340 350
set temps (seq 600 100 1200)

for i in $tilts
	for j in $temps
		cd 10mo_{$i}at{$j}
		#../../clfMsdLinReg.py buff_msd.* &
		#../../buff_xyz.py unwDump.* &
		../../xyzMsdLinReg.py buff_xyz.* &
		cd ../
	end
end
