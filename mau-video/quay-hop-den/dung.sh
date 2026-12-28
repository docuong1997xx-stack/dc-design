. ./t.sh
W="1080 1920 16"; P="2830 1920 12"
(r A1 tat a01 $W; r A1 dem a02 $W; r A2 dem a03 $W; r C1 dem a13 $W)&
(r A3 dem a04 $W; r A4 dem a05 $W; r A5 ngay a06 $W; r D1 dem a14 $W)&
(r A5 dem a07 $W; r B3 dem a08 $W; r B1 tat a09 $W; r B1 dem a10 $W)&
(r st ngay a15 $W; r pan dem a11 $P; r pan2 dem a12 $P)& wait; touch xong
