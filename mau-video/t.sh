r(){ v=$1;m=$2;o=$3;w=$4;h=$5;p=$6; f=sc.py; case $v in truoc|nghieng|quay|bienxe|phai) f=xe.py;; esac
XE=$8 OFF=$7 ../bvenv/bin/python $f -- 2 $m $v $PWD/r/$o.exr $w $p $h 2>&1 | grep -E "RENDER|Error|error|line"; PYTHONPATH=../work ../venv/bin/python ../work/post.py r/$o.exr r/$o.png $m; }
