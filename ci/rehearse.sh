#!/bin/bash
# $1 = yes: installing already allowed; no: walk through the settings page
P=com.gravewake.game; O=out-$2; mkdir -p $O
shot(){ adb exec-out screencap -p > $O/$1.png; }
ver(){ adb shell dumpsys package $P | grep -m1 -oE 'versionCode=[0-9]+'; }
tap(){ # tap a button by its text
  rm -f $O/u.xml; adb shell rm -f /sdcard/u.xml; echo "DUMP $(adb shell uiautomator dump /sdcard/u.xml 2>&1 | head -c 200)"; adb pull -q /sdcard/u.xml $O/u.xml >/dev/null 2>&1
  python3 - "$1" $O/u.xml <<'PY'
import re,sys,subprocess
import os
if not os.path.exists(sys.argv[2]): sys.exit(1)
s=open(sys.argv[2],errors='ignore').read();print('SEEN',[t for t in re.findall(r' text="([^"]*)"',s) if t][:14],flush=True)
for m in re.finditer(r'<node[^>]*>',s):
    n=m[0];t=re.search(r' text="([^"]*)"',n);t=t[1] if t else ''
    if re.fullmatch(sys.argv[1],t,re.I):
        b=list(map(int,re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',n).groups()))
        subprocess.run(['adb','shell','input','tap',str((b[0]+b[2])//2),str((b[1]+b[3])//2)]);print('TAPPED',t);sys.exit(0)
sys.exit(1)
PY
}
NEW=${3:-2}
adb install -r v1.apk; [ "$1" = yes ] && adb shell appops set $P REQUEST_INSTALL_PACKAGES allow
adb logcat -c; adb shell am start -n $P/.MainActivity; echo "before $(ver)"
adb shell "run-as $P mkdir -p files; run-as $P touch files/keepme" 
for i in $(seq 1 30); do sleep 3; [ $((i%6)) = 1 ] && shot step$i
  [ "$(ver)" = versionCode=$NEW ] && break
  tap 'Got it|Wait|Download|Update|Install|Continue|Allow from this source' && { shot tapped$i; [ -z "$1" ]; grep -q 'text="Allow from this source"' $O/u.xml && { sleep 2; adb shell input keyevent BACK; sleep 2; adb shell am start -n $P/.MainActivity; }; }
done
sleep 4; shot end; echo "after $(ver) kept=$(adb shell run-as $P ls files | tr '\n' ' ')"
adb shell am start -n $P/.MainActivity; sleep 12; shot reopened
adb logcat -d | grep -E 'FATAL|E AndroidRuntime|PackageInstaller|chromium' | tail -12 > $O/log.txt
echo '--- focus'; adb shell dumpsys window | grep -E 'mCurrentFocus|mFocusedApp'; echo '--- cache'; adb shell run-as $P ls -l cache/update; echo '--- server'; cat server.log 2>/dev/null; echo '--- log'; cut -c1-300 $O/log.txt
[ "$(ver)" = versionCode=$NEW ] && echo "RESULT $2 ok" || { echo "RESULT $2 FAILED"; exit 1; }

