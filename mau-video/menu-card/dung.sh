. ./t.sh
W="1080 1920 8"
(r quan a01 $W; r ban a03 $W; r sanh2 a08 $W)& (r sanh a02 $W; r card a05 $W; r card2 a07 $W)& (r quan2 a04 $W; r days a06 $W)& wait; echo DONE
