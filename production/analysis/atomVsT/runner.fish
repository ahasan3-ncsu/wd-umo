#!/usr/bin/fish

set temps (seq 600 100 1200)

for j in $temps
	mkdir -p 120at{$j}
	mv *_120at{$j}* 120at{$j}
end
