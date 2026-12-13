#!/bin/bash
# repo में जा चुके वीडियो की local कॉपी और out_ का अस्थायी सामान हटाओ (चल रहे जॉब छोड़कर)
cd /home/claude/videos
for f in *_web.mp4; do [ -f "$f" ] || continue; b=${f%_web.mp4}; c=${b%%_*}; r=${b#*_}; subj=${r%_ch*}; nn=${r##*_ch}
 case $nn in ''|*[!0-9]*) continue;; esac; num=$(printf "%02d" $((10#$nn))); ok=0
 for p in "/home/claude/class-*/$subj/ch$num.mp4" "/home/claude/class-*/c12_$subj/ch$num.mp4" "/home/claude/dco/videos/$c/$subj/ch$num.mp4"; do compgen -G "$p" >/dev/null && ok=1; done
 [ $ok = 1 ] && rm -f "$f"; done
act=$(ps aux | grep -oE "out_[a-z0-9_]+" | sort -u)
for d in out_*; do [ -d "$d" ] || continue; echo "$act" | grep -qx "$d" && continue; find "$d" -type f \( -name '*.wav' -o -name '*.png' -o -name '*.mp4' \) -delete; done
