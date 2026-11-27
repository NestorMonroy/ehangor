#!/bin/sh
# Reproduces the absence searches of the LibVLCSharp and vlc-android
# research documents. Every search runs over a fixed commit with
# `git grep`, without truncation, and records the population, the
# pattern, the number of matching lines and the real exit code
# (0 = matches, 1 = no match, >1 = instrument failure).
# Usage: absence_searches.sh <libvlcsharp-clone> <vlc-android-clone>
LVS="$1"
VLC="$2"

search() {
  repo="$1"; ref="$2"; scope="$3"; pattern="$4"; label="$5"
  files=$(git -C "$repo" ls-tree -r --name-only "$ref" -- $scope | wc -l)
  out=$(git -C "$repo" grep -n -I -E -i "$pattern" "$ref" -- $scope)
  code=$?
  lines=$(printf '%s' "$out" | grep -c . )
  printf '### %s\nrepo=%s ref=%s scope=%s\nfiles_in_population=%s\npattern=%s\nmatching_lines=%s exit_code=%s\n' \
    "$label" "$(basename "$repo")" "$ref" "$scope" "$files" "$pattern" "$lines" "$code"
  [ -n "$out" ] && printf '%s\n' "$out"
  printf '\n'
}

commits() {
  repo="$1"; ref="$2"; pattern="$3"; label="$4"
  total=$(git -C "$repo" rev-list --count "$ref")
  out=$(git -C "$repo" log --format='%h %cs %s' -i -E --grep="$pattern" "$ref")
  printf '### %s\nrepo=%s ref=%s\nreachable_commits=%s (messages searched, diffs not inspected)\npattern=%s\nmatching_commits=%s\n' \
    "$label" "$(basename "$repo")" "$ref" "$total" "$pattern" "$(printf '%s' "$out" | grep -c .)"
  [ -n "$out" ] && printf '%s\n' "$out"
  printf '\n'
}

for ref in dca4f533f705cc6de60874f3976b6a7939ac8d55 52cb7c5b871752c6beeb3f32984a294a72cc52c8; do
  search "$LVS" "$ref" "." 'android ?17|api ?(level ?)?37|android37|targetSdkVersion="?37' "LVS Android 17 / API 37"
  search "$LVS" "$ref" "src" 'SdkInt|BuildVersionCodes|Build\.VERSION' "LVS version checks in src"
  search "$LVS" "$ref" "." 'AudioFocus|AudioManager|ForegroundService|StartForeground|MediaSession|WAKE_LOCK|ACCESS_LOCAL_NETWORK' "LVS audio, foreground service, local network"
  commits "$LVS" "$ref" 'android ?17|api ?37' "LVS commit messages"
done

V=17fbcc953672310797009931f5945fe4dfaf8c2c
search "$VLC" "$V" "." '(target|compile)Sdk[^0-9]{0,20}37|android ?17|api ?(level ?)?37' "VLC Android 17 / API 37"
search "$VLC" "$V" "application medialibrary" 'SDK_INT *[<>=!]+ *(3[5-9])|VERSION_CODES\.(VANILLA_ICE_CREAM|BAKLAVA|CINNAMON)' "VLC version checks above API 34"
search "$VLC" "$V" "application medialibrary" 'System\.load\(' "VLC System.load"
search "$VLC" "$V" "application medialibrary" 'getDeclaredField|setAccessible' "VLC reflection"
search "$VLC" "$V" "application medialibrary" 'MessageQueue' "VLC MessageQueue"
search "$VLC" "$V" "application medialibrary" 'BACKGROUND_ACTIVITY_START|BackgroundActivityStartMode' "VLC background activity start"
search "$VLC" "$V" "application" 'PROPERTY_COMPAT|ALLOW_RESTRICTED_RESIZABILITY' "VLC large-screen opt-out"
search "$VLC" "$V" "." 'ACCESS_LOCAL_NETWORK|NEARBY_WIFI_DEVICES|NEARBY_DEVICES' "VLC local network permission"
search "$VLC" "$V" "application" 'networkSecurityConfig|domainEncryption' "VLC network security config"
commits "$VLC" "$V" 'android ?17|api ?37' "VLC commit messages"
