# two-pass file for posting, under 100 MB
R="-c:v libx264 -preset slow -b:v 5250k -maxrate 11M -bufsize 16M -profile:v high -level 4.2 -g 120 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
ffmpeg -v error -y -i out/master.mp4 $R -pass 1 -an -f null /dev/null && ffmpeg -v error -y -i out/master.mp4 $R -pass 2 -c:a copy -movflags +faststart out/k_shelter2.mp4
