#!/usr/bin/fish

set tilts 110 230
set temps (seq 600 100 1200)

for i in $tilts
	for j in $temps
		cd twist_{$i}at{$j}
		#../../unwrapper.py dumpRun.* &
		#../../sqdi_dump.py unwDump.* &
		#../../buffer.py unwDump.* &
		../../clfMsdLinReg.py buff_msd.* &
		cd ../
	end
	wait
end
