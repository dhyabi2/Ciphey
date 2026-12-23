#!/bin/bash
# runs.sh BIN THREADS TIMEOUT N TEXT : how N searches of TEXT end
BIN=$1 T=$2 C=$3 N=$4 TEXT=$5
[ "$T" = 0 ] || export RAYON_NUM_THREADS=$T
for i in $(seq $N); do
  H=$(mktemp -d -p $TMPDIR); mkdir -p $H/.ciphey; cp $W/ciphey/benches/data/config.toml $H/.ciphey/
  s=$(date +%s%N)
  o=$(HOME=$H $BIN -d -c $C -t "$TEXT" </dev/null 2>&1 | tr '\n' ' ' | cut -c1-260)
  e=$(( ($(date +%s%N)-s)/1000000 ))
  [ $e -gt $(( C*1000-100 )) ] && t=slow || t=fast
  echo "$t | $o"; rm -rf $H
done | sed -E 's/[0-9.]+ (seconds|ms)/T/g' | sort | uniq -c | sort -rn
