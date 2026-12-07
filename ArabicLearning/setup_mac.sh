#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
xcodebuild -version
xcodebuild -showsdks
xcrun simctl list devices available
if ! command -v xcodegen >/dev/null; then
 echo 'Install XcodeGen: brew install xcodegen (requires Homebrew). Then rerun.'; exit 1
fi
mkdir -p Generated
xcodegen generate
xcodebuild -resolvePackageDependencies -project ArabicLearning.xcodeproj -scheme ArabicLearning
open ArabicLearning.xcodeproj
