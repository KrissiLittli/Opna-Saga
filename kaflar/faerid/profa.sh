#!/bin/sh
# SPDX-License-Identifier: MIT
set -eu
umask 077
work=$(mktemp -d "${TMPDIR:-/tmp}/faeri.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
trap 'exit 2' HUP INT TERM
"${CC:-cc}" -std=c17 -Wall -Wextra -Werror -pedantic -O2 faeri.c -o "$work/faeri"
cd "$work"
header='id	heimild	fotur	skurdur	athugasemd	slod'
first='a	Próf A	einn	ovist	Óvíst	https://example.org/a'
second='b	Próf B	badir	ja	Sést	https://example.org/b'
third='c	Próf C	einn	onefndur	Þriðja dæmi	https://example.org/c'
printf '%s\n' "$header" "$first" "$second" "$third" > sample.tsv
cp sample.tsv original.tsv
count=0
expect() {
    status=0
    wanted=$1
    shift
    ./faeri "$@" > out 2> err || status=$?
    if [ "$status" -ne "$wanted" ]; then
        printf 'Fékk %s, bjóst við %s. %s\n' "$status" "$wanted" "$*" >&2
        cat err >&2
        exit 1
    fi
    if [ "$wanted" -eq 2 ]; then test -s err; else test ! -s err; fi
    count=$((count + 1))
}
rows() {
    printf '%s\n' "$header" "$@" > expected
    cmp expected out
}
expect 0 sample.tsv
cmp original.tsv out
expect 0 sample.tsv fotur=einn
rows "$first" "$third"
expect 0 sample.tsv skurdur=ovist fotur=einn id=a
rows "$first"
expect 1 sample.tsv fotur=einn skurdur=ja
rows
expect 1 sample.tsv id=A
rows
expect 1 sample.tsv id=a id=b
rows
expect 2
expect 2 missing.tsv
for bad in id= skurdur=einn fotur=ja fotur=Einn id unknown=a; do
    expect 2 sample.tsv "$bad"
done
printf '%s\r\n%s' "$header" "$second" > record.tsv
expect 0 record.tsv
rows "$second"
: > bad.tsv
expect 2 bad.tsv
printf '%s\n' "$header" > bad.tsv
expect 2 bad.tsv
printf '%s\n' wrong "$first" > bad.tsv
expect 2 bad.tsv
for bad in 'a' "$first	extra" "	$first" 'x	x	badir	einn	x	x' 'x	x	ja	ja	x	x' 'x	x	einn	ja		x'; do
    printf '%s\n' "$header" "$bad" > bad.tsv
    expect 2 bad.tsv id=other
done
for bytes in '\000' '\377' '\300\200' '\355\240\200' '\364\220\200\200' '\343'; do
    printf '%s\n%s%b\n' "$header" "$first" "$bytes" > bad.tsv
    expect 2 bad.tsv
done
printf '%s\n%s%17000s\n' "$header" "$first" x > bad.tsv
expect 2 bad.tsv
cmp original.tsv sample.tsv
printf '%s próf stóðust.\n' "$count"
