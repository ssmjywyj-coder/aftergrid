#!/bin/sh
# 파일이 바뀌면 번호를 바꿔 휴대폰에 남은 옛 파일 대신 새 파일을 받게 함. 쓰는 법: sh tools/ver.sh 새번호(숫자 8자리)
cd "$(dirname "$0")/.."; O=$(grep -o "js/core.js?v=[0-9]*" index.html | head -1 | sed 's/.*=//'); A=$(grep -o "chars.bin?v=[a-z0-9]*" index.html | head -1 | sed 's/.*=//')
sed -i "s/$O/$1/g;s/$A/as$1/g" index.html check.html a/v7.css js/core.js js/fx.js js/home.js
