. ./t.sh
W="1080 1920 7"
a(){ r nghieng dem a01 $W 1 B; r nghieng dem a02 $W "" B; r truoc ngay a03 $W "" C; r quay dem a04 $W "" B; r bienxe dem a05 $W "" C; r dv dem a14 $W; r pan ngay a11 2430 1728 6; }
b(){ r phai ngay a06 $W "" C; r phai dem a07 $W "" C; r truoc dem a08 $W "" B; r dc dem a09 $W 1; r dc dem a10 $W; r logo dem a13 $W; r nghieng ngay a15 $W "" C; }
c(){ r pan dem a12 2430 1728 6; }
a & b & c & wait; echo DONE
