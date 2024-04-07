#!/usr/bin/fish

set tilts 110 130 190 350

for i in $tilts
    ./temp_agg.py dir_diff.{$i}* &
    echo {$i} tilt done
end
