import os
import shutil
import subprocess
import sys

print("=== STARTING ANDROID APK BUILD FOR FLAPPY NATE ===")

BUILD_DIR = "/tmp/apk_build"
if os.path.exists(BUILD_DIR):
    shutil.rmtree(BUILD_DIR)

os.makedirs(f"{BUILD_DIR}/gen", exist_ok=True)
os.makedirs(f"{BUILD_DIR}/bin", exist_ok=True)
os.makedirs(f"{BUILD_DIR}/assets", exist_ok=True)
os.makedirs(f"{BUILD_DIR}/res/drawable", exist_ok=True)
os.makedirs(f"{BUILD_DIR}/res/values", exist_ok=True)
os.makedirs(f"{BUILD_DIR}/src/com/flappy/nate", exist_ok=True)

# 1. Copy index.html into assets/index.html
shutil.copy("/home/user/index.html", f"{BUILD_DIR}/assets/index.html")

# 2. Write AndroidManifest.xml
manifest_content = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.flappy.nate"
    android:versionCode="1"
    android:versionName="1.0">

    <uses-sdk android:minSdkVersion="21" android:targetSdkVersion="28" />
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />

    <application
        android:label="Flappy Nate"
        android:icon="@drawable/ic_launcher"
        android:hardwareAccelerated="true"
        android:allowBackup="true"
        android:theme="@android:style/Theme.NoTitleBar.Fullscreen">

        <activity android:name="com.flappy.nate.MainActivity"
                  android:label="Flappy Nate"
                  android:configChanges="orientation|keyboardHidden|keyboard|screenSize|locale"
                  android:screenOrientation="portrait"
                  android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
"""

with open(f"{BUILD_DIR}/AndroidManifest.xml", "w") as f:
    f.write(manifest_content)

# 3. Write strings.xml
strings_content = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Flappy Nate</string>
</resources>
"""
with open(f"{BUILD_DIR}/res/values/strings.xml", "w") as f:
    f.write(strings_content)

# 4. Generate a simple icon (ic_launcher.png) or copy an image
# Create a 96x96 green icon
from PIL import Image, ImageDraw

img = Image.new('RGBA', (96, 96), color=(6, 32, 22, 255))
d = ImageDraw.Draw(img)
d.ellipse([12, 12, 84, 84], fill=(34, 197, 94, 255), outline=(250, 204, 21, 255), width=4)
img.save(f"{BUILD_DIR}/res/drawable/ic_launcher.png")

# 5. Write MainActivity.java
main_activity_content = """package com.flappy.nate;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.view.Window;
import android.view.WindowManager;

public class MainActivity extends Activity {
    private WebView webView;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        requestWindowFeature(Window.FEATURE_NO_TITLE);
        getWindow().setFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN,
                WindowManager.LayoutParams.FLAG_FULLSCREEN);

        webView = new WebView(this);
        WebSettings webSettings = webView.getSettings();
        webSettings.setJavaScriptEnabled(true);
        webSettings.setDomStorageEnabled(true);
        webSettings.setAllowFileAccess(true);
        webSettings.setAllowContentAccess(true);
        webSettings.setMediaPlaybackRequiresUserGesture(false);
        webSettings.setUseWideViewPort(true);
        webSettings.setLoadWithOverviewMode(true);

        webView.setWebViewClient(new WebViewClient());
        webView.loadUrl("file:///android_asset/index.html");

        setContentView(webView);
    }

    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) {
            webView.goBack();
        } else {
            super.onBackPressed();
        }
    }
}
"""

with open(f"{BUILD_DIR}/src/com/flappy/nate/MainActivity.java", "w") as f:
    f.write(main_activity_content)

print("Project files generated successfully!")

# Step A: Run AAPT to generate R.java
cmd_aapt_gen = [
    "aapt", "package", "-f", "-m",
    "-J", f"{BUILD_DIR}/gen",
    "-S", f"{BUILD_DIR}/res",
    "-M", f"{BUILD_DIR}/AndroidManifest.xml",
    "-I", "/tmp/android_28.jar"
]
print("Running AAPT R.java generation...")
res = subprocess.run(cmd_aapt_gen, capture_output=True, text=True)
if res.returncode != 0:
    print("AAPT Gen Error:", res.stderr)
    sys.exit(1)

# Step B: Run AAPT to generate unsigned APK resource bundle
cmd_aapt_pack = [
    "aapt", "package", "-f",
    "-M", f"{BUILD_DIR}/AndroidManifest.xml",
    "-S", f"{BUILD_DIR}/res",
    "-A", f"{BUILD_DIR}/assets",
    "-I", "/tmp/android_28.jar",
    "-F", f"{BUILD_DIR}/FlappyNate.unsigned.apk"
]
print("Running AAPT package generation...")
res = subprocess.run(cmd_aapt_pack, capture_output=True, text=True)
if res.returncode != 0:
    print("AAPT Pack Error:", res.stderr)
    sys.exit(1)

# Step C: Compile Java files
cmd_javac = [
    "javac", "-encoding", "UTF-8",
    "-source", "8", "-target", "8",
    "-bootclasspath", "/tmp/android_28.jar",
    "-classpath", f"{BUILD_DIR}/gen",
    "-d", f"{BUILD_DIR}/bin",
    f"{BUILD_DIR}/gen/com/flappy/nate/R.java",
    f"{BUILD_DIR}/src/com/flappy/nate/MainActivity.java"
]
print("Running Javac compilation...")
res = subprocess.run(cmd_javac, capture_output=True, text=True)
if res.returncode != 0:
    print("Javac Error:", res.stderr)
    sys.exit(1)

# Step D: Run D8 (R8) to compile .class files to classes.dex
cmd_d8 = [
    "java", "-cp", "/tmp/r8.jar", "com.android.tools.r8.D8",
    "--lib", "/tmp/android_28.jar",
    "--output", f"{BUILD_DIR}/bin",
    f"{BUILD_DIR}/bin/com/flappy/nate/R.class",
    f"{BUILD_DIR}/bin/com/flappy/nate/R$attr.class",
    f"{BUILD_DIR}/bin/com/flappy/nate/R$drawable.class",
    f"{BUILD_DIR}/bin/com/flappy/nate/R$string.class",
    f"{BUILD_DIR}/bin/com/flappy/nate/MainActivity.class"
]
print("Running D8 dex compilation...")
res = subprocess.run(cmd_d8, capture_output=True, text=True)
if res.returncode != 0:
    print("D8 Error:", res.stderr)
    sys.exit(1)

# Step E: Add classes.dex to the unsigned APK
cmd_aapt_add = ["aapt", "add", f"{BUILD_DIR}/FlappyNate.unsigned.apk", "classes.dex"]
print("Adding classes.dex to APK...")
res = subprocess.run(cmd_aapt_add, cwd=f"{BUILD_DIR}/bin", capture_output=True, text=True)
if res.returncode != 0:
    print("AAPT Add Error:", res.stderr)
    sys.exit(1)

# Step F: Zipalign APK
cmd_zipalign = [
    "zipalign", "-f", "-v", "4",
    f"{BUILD_DIR}/FlappyNate.unsigned.apk",
    f"{BUILD_DIR}/FlappyNate.aligned.apk"
]
print("Running Zipalign...")
res = subprocess.run(cmd_zipalign, capture_output=True, text=True)
if res.returncode != 0:
    print("Zipalign Error:", res.stderr)
    sys.exit(1)

# Step G: Generate keystore if not existing
keystore_path = "/tmp/flappy.keystore"
if not os.path.exists(keystore_path):
    cmd_keytool = [
        "keytool", "-genkeypair", "-v",
        "-keystore", keystore_path,
        "-alias", "flappy",
        "-keyalg", "RSA",
        "-keysize", "2048",
        "-validity", "10000",
        "-storepass", "password",
        "-keypass", "password",
        "-dname", "CN=FlappyNate, OU=Game, O=Nate, L=Toronto, S=ON, C=CA"
    ]
    print("Generating Signing Keystore...")
    res = subprocess.run(cmd_keytool, capture_output=True, text=True)

# Step H: Sign APK with apksigner
output_apk = "/home/user/FlappyNate.apk"
cmd_apksigner = [
    "apksigner", "sign",
    "--ks", keystore_path,
    "--ks-pass", "pass:password",
    "--out", output_apk,
    f"{BUILD_DIR}/FlappyNate.aligned.apk"
]
print("Signing APK with apksigner...")
res = subprocess.run(cmd_apksigner, capture_output=True, text=True)
if res.returncode != 0:
    print("Apksigner Error:", res.stderr)
    sys.exit(1)

# Copy to uploads and alternative name
shutil.copy(output_apk, "/home/user/flappy-nate.apk")
os.makedirs("/home/user/uploads", exist_ok=True)
shutil.copy(output_apk, "/home/user/uploads/FlappyNate.apk")

apk_size = os.path.getsize(output_apk)
print(f"=== SUCCESS! APK CREATED AT {output_apk} (Size: {apk_size / 1024 / 1024:.2f} MB) ===")
