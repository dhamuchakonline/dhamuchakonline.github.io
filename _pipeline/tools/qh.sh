#!/bin/bash
# prepend job: qh.sh name subject n
case "$2" in eng) set -- $1 english;; hin) set -- $1 hindi;; math) set -- $1 maths;; sci) set -- $1 science;; sst) set -- $1 social;; san) set -- $1 sanskrit;; bio) set -- $1 biology;; chem) set -- $1 chemistry;; eco) set -- $1 economics;; bus) set -- $1 business;; geo) set -- $1 geography;; his) set -- $1 history;; phy) set -- $1 physics;; pol) set -- $1 polsci;; esac  # साइट की लंबी कुंजी
N=$(echo $1 | sed -E "s/.*ch([0-9]+)$/\1/"); set -- $1 $2 $N
P=/home/claude/dco/_pipeline; V=/home/claude/videos
cp $P/scripts/$1.py $V/scripts/ && python3 $P/chk.py $1 && rm -f $V/log_$1.txt && flock $V/jobs.lock bash -c "grep -v '^$1 ' $V/jobs.txt > $V/j.tmp; { echo '$1 $2 $3'; cat $V/j.tmp; } > $V/jobs.txt"
