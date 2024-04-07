#!/usr/bin/fish

set tilts 110 230
set temps (seq 600 100 1200)

for i in $tilts
    for j in $temps
        ./c1.py twist_{$i}at{$j}/buff_xyz*
    end
end
