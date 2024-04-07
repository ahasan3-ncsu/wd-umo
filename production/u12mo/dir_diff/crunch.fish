#!/usr/bin/fish

set tilts 120 130 150 190 340 350

for i in $tilts
    ./temp_agg.py dir_diff.{$i}* &
    echo {$i} tilt done
end
