#!/usr/bin/env bash
# Short check of the integer theorems (a few seconds on 8 cores). Needs gcc with OpenMP and awk.
# usage: checks/run_checks.sh [largest A for the complete table, default 40] [largest T for the last check, default 32]
set -euo pipefail
cd "$(dirname "$0")"
N=${1:-40}; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
for f in table near_extremal zielinski_conjecture; do gcc -O2 -fopenmp $f.c -o "$T/$f"; done
"$T/table" "$N" > "$T/table.csv"
awk -F, -v N="$N" '
  function max(x,y){return x>y?x:y}
  { A=$1;B=$2;C=$3;T=$4;d=$6; if(d>D[A])D[A]=d
    if(T<=A){ e=(C==2&&B>=T&&T>=3&&T%2==1); if(d>T+e||(e&&d!=T+1)){print "FAIL Theorem 2:",$0;bad=1} } }
  END { for(A=3;A<=N;A++){ f=max(2*int((A+1)/2),2*int((2*A-4)/3)); if(D[A]!=f){print "FAIL Theorem 1: A =",A,D[A],f;bad=1} }
    print NR, "triples (B,C,T), A <=", N, bad?"FAILED":"all agree with Theorems 1 and 2"; exit bad }' "$T/table.csv"
"$T/near_extremal" 99 101 4
"$T/zielinski_conjecture" 3 20 | sort -t= -k2n | tail -3
echo "Theorem on the total amount T: largest distance if A < T, and over all capacities"
gcc -O2 -fopenmp reviewer/total/bf.c -o "$T/bf"
"$T/bf" 1 1 3 "${2:-32}" > "$T/total.txt"
awk 'function max(x,y){return x>y?x:y}
  { split($1,p,/[=\/]/); T=p[2]; match($0,/A<T: max [0-9]+/); a=substr($0,RSTART+9,RLENGTH-9)+0
    match($0,/A>=T: max [0-9]+/); b=substr($0,RSTART+10,RLENGTH-10)+0
    f=2*int(T/2)-2; if(T<=5)f=T-1; else if(T==6||T==7)f=5; else if(T==9)f=7
    if(a!=f||max(a,b)!=2*int((T+1)/2)){print "FAIL:",$0;bad=1} n++ }
  END { print n, "values of T", (bad||!n)?"FAILED":"all agree with the theorem and its corollary"; exit (bad||!n) }' "$T/total.txt"
