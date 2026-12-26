#!/bin/bash
# the newest build is signed by somebody else: Android refuses it, and the game has to say so. Then "Check for updates" in the settings, with nothing newer
P=com.gravewake.game; O=out-fail; mkdir -p $O
. <(sed -n '/^shot()/p;/^ver()/p;/^tap()/,/^}/p' ci/rehearse.sh)
adb install -r v1.apk; adb shell appops set $P REQUEST_INSTALL_PACKAGES allow; adb shell am start -n $P/.MainActivity
for i in $(seq 1 25); do sleep 3; tap 'Got it|Wait|Update|Install' && shot f$i; grep -q "did not work" $O/u.xml && { shot refused; echo REFUSED_SEEN; break; }; done
grep -o 'text="[^"]*web page[^"]*"' $O/u.xml
tap Later; sleep 2; cp none.json www/latest.json
tap 'Settings|Options' ; sleep 2; shot opts; tap 'Check for updates'; sleep 5; shot checked; adb shell uiautomator dump /sdcard/u.xml; adb pull -q /sdcard/u.xml $O/u.xml; grep -o 'text="[^"]*"' $O/u.xml | sort -u | head -20
grep -q "up to date" $O/u.xml && echo CHECK_SEEN
adb logcat -d | grep -E 'FATAL|AndroidRuntime' | tail -5
