#!/bin/bash
# Run on a Mac with Xcode command line tools.
set -e
cd "$(dirname "$0")"
SDK=$(xcrun --sdk iphoneos --show-sdk-path)
xcrun -sdk iphoneos clang -dynamiclib -arch arm64 -fobjc-arc -O2 -miphoneos-version-min=15.0 \
  -isysroot "$SDK" -framework UIKit -framework QuartzCore -framework Foundation \
  -install_name @rpath/DmStyle.dylib DmStyle.m -o DmStyle.dylib
codesign -f -s - DmStyle.dylib
echo "OK -> DmStyle.dylib"
