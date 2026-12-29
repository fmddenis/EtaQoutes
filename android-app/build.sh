#!/bin/bash
# EtaQuotes Android release build (signed AAB + APK, fully offline).
# Reuses the EtaPrep toolchain: JDK 21, Android SDK 36, Gradle 8.14.3 and the
# prefetched local-maven repo (init scripts in toolchain/.gradle/init.d).
# Sandbox notes (same as EtaPrep): Java TCP is blocked, so Gradle runs
# in-process (--no-daemon with GRADLE_OPTS matching org.gradle.jvmargs) and
# JavaCompile runs in-process (worker-fix.gradle + jdk.compiler add-exports).
# Signing: android-app/keystore.properties -> keys/etaquotes-upload.keystore.
set -e
cd "$(dirname "$0")/android"
export JAVA_HOME=/home/hatch/workspace/etaprep/toolchain/jdk21
export ANDROID_HOME=/home/hatch/workspace/etaprep/toolchain/android-sdk
export ANDROID_SDK_ROOT=$ANDROID_HOME
export GRADLE_USER_HOME=/home/hatch/workspace/etaprep/toolchain/.gradle
EXPORTS="--add-exports=jdk.compiler/com.sun.tools.javac.api=ALL-UNNAMED --add-exports=jdk.compiler/com.sun.tools.javac.util=ALL-UNNAMED --add-exports=jdk.compiler/com.sun.tools.javac.file=ALL-UNNAMED --add-exports=jdk.compiler/com.sun.tools.javac.parser=ALL-UNNAMED --add-exports=jdk.compiler/com.sun.tools.javac.tree=ALL-UNNAMED --add-exports=jdk.compiler/com.sun.tools.javac.code=ALL-UNNAMED --add-exports=jdk.compiler/com.sun.tools.javac.comp=ALL-UNNAMED --add-exports=jdk.compiler/com.sun.tools.javac.main=ALL-UNNAMED --add-opens=java.base/java.lang=ALL-UNNAMED --add-opens=java.base/java.lang.invoke=ALL-UNNAMED --add-opens=java.base/java.lang.reflect=ALL-UNNAMED --add-opens=java.prefs/java.util.prefs=ALL-UNNAMED"
export GRADLE_OPTS="-Xms256m -Xmx1536m -XX:MaxMetaspaceSize=512m -XX:+HeapDumpOnOutOfMemoryError $EXPORTS"
exec /home/hatch/workspace/etaprep/toolchain/gradle-8.14.3/bin/gradle \
  bundleRelease assembleRelease --offline --no-daemon --console=plain --max-workers=2 "$@"
