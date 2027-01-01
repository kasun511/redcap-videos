# get.sh tar outdir
rm -rf /tmp/gx; mkdir -p /tmp/gx t_$1; tar xf "/mnt/user-data/uploads/reel project/blender_ac/_to_delete/$1.tar" -C /tmp/gx; mv /tmp/gx/t/*.jpg t_$1/; ls t_$1 | wc -l
