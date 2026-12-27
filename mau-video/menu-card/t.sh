r(){ ../bvenv/bin/python mk.py -- 2 ngay $1 $PWD/r/$2.exr $3 $5 $4 2>&1 | grep -E "RENDER|Error|error|line"; PYTHONPATH=../work ../venv/bin/python ../work/post.py r/$2.exr r/$2.png ngay; }
