#!/bin/bash
set -e

VERSION=0.4.34
ARCHIVE=orc-${VERSION}.tar.xz
URL=https://gstreamer.freedesktop.org/src/orc/${ARCHIVE}

mkdir -p source
cd source

if [ ! -f "$ARCHIVE" ]; then
    echo "⬇️ Downloading $ARCHIVE"
    wget "$URL"
else
    echo "✅ Archive already exists: $ARCHIVE"
fi

if [ -d "orc-$VERSION" ]; then
    echo "🧹 Removing old source dir: orc-$VERSION"
    rm -rf "orc-$VERSION"
fi

echo "📦 Extracting $ARCHIVE"
tar -xf "$ARCHIVE"

echo "✅ ORC source ready at: source/orc-${VERSION}"

