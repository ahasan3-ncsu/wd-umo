#!/usr/bin/fish

set tilts 120 130 150 190 340 350
set temps (seq 600 100 1200)

for i in $tilts
    for j in $temps
        ./c1.py 10mo_{$i}at{$j}/buff_xyz*
    end
end
