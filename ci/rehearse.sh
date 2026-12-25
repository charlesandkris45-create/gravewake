#!/bin/bash
# $1 = yes: installing already allowed; no: walk through the settings page
P=com.gravewake.game; O=out-$2; mkdir -p $O
shot(){ adb exec-out screencap -p > $O/$1.png; }
ver(){ adb shell dumpsys package $P | grep -m1 -oE 'versionCode=[0-9]+'; }
tap(){ # tap a button by its text
  adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1; adb pull -q /sdcard/u.xml $O/u.xml >/dev/null 2>&1
  python3 - "$1" $O/u.xml <<'PY'
import re,sys,subprocess
s=open(sys.argv[2],errors='ignore').read()
for m in re.finditer(r'<node[^>]*>',s):
    n=m[0];t=re.search(r' text="([^"]*)"',n)[1]
    if re.fullmatch(sys.argv[1],t,re.I):
        b=list(map(int,re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',n).groups()))
        subprocess.run(['adb','shell','input','tap',str((b[0]+b[2])//2),str((b[1]+b[3])//2)]);print('TAPPED',t);sys.exit(0)
sys.exit(1)
PY
}
adb install -r v1.apk; [ "$1" = yes ] && adb shell appops set $P REQUEST_INSTALL_PACKAGES allow
adb logcat -c; adb shell am start -n $P/.MainActivity; echo "before $(ver)"
adb shell "run-as $P sh -c 'echo hero > files/keepme'" 
for i in $(seq 1 50); do sleep 3; [ $((i%6)) = 1 ] && shot step$i
  [ "$(ver)" = versionCode=2 ] && break
  tap 'Download|Update|Install|Continue|Allow from this source' && { shot tapped$i; [ -z "$1" ]; grep -q 'Allow from this source' $O/u.xml && { sleep 2; adb shell input keyevent BACK; }; }
done
sleep 4; shot end; echo "after $(ver) kept=$(adb shell run-as $P cat files/keepme)"
adb shell am start -n $P/.MainActivity; sleep 12; shot reopened
adb logcat -d | grep -E 'AndroidRuntime|FATAL|gravewake|PackageInstaller|chromium' | tail -60 > $O/log.txt
[ "$(ver)" = versionCode=2 ] && echo "RESULT $2 ok" || { echo "RESULT $2 FAILED"; exit 1; }
