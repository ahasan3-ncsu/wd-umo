#!/usr/bin/fish

set tilts 110 130 190 350
set temps (seq 600 100 1200)

for i in $tilts
    for j in $temps
        ./c1.py asym_{$i}at{$j}/buff_xyz*
    end
end
