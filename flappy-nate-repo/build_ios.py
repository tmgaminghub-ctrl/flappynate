import os
import shutil
import zipfile
import plistlib
import struct
import base64
import subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

print("=== STARTING SIDELOADLY-READY IOS IPA GENERATOR FOR FLAPPY NATE ===")

IOS_DIR = "/home/user/ios"
if os.path.exists(IOS_DIR):
    shutil.rmtree(IOS_DIR)

appicon_dir = f"{IOS_DIR}/FlappyNate/Assets.xcassets/AppIcon.appiconset"
os.makedirs(appicon_dir, exist_ok=True)
os.makedirs(f"{IOS_DIR}/FlappyNate/www", exist_ok=True)
os.makedirs(f"{IOS_DIR}/FlappyNate.xcodeproj", exist_ok=True)

# 1. GENERATE / LOAD ICONS
print("1. Generating iOS App Icons...")
master_icon_path = "/home/user/app-icon-1024.png"
if not os.path.exists(master_icon_path):
    import re
    # Extract Nate head from index.html or flappy-bird.html
    raw_b64 = None
    for src_file in ['/home/user/index.html', '/home/user/flappy-bird.html']:
        if os.path.exists(src_file):
            with open(src_file) as f_game:
                orig = f_game.read()
            m_bird = re.search(r'birdImg\.src\s*=\s*[\'\"]([^\'\"]+)[\'\"]', orig)
            if m_bird:
                raw_b64 = m_bird.group(1).split('base64,')[1]
                break
    if raw_b64:
        with open('/tmp/nate_head.png', 'wb') as fn:
            fn.write(base64.b64decode(raw_b64))

    size = 1024
    icon = Image.new('RGB', (size, size), (15, 34, 25))
    draw = ImageDraw.Draw(icon)
    for y in range(size):
        interp = y / size
        r = int(10 + (24 - 10) * interp)
        g = int(35 + (55 - 35) * interp)
        b = int(22 + (38 - 22) * interp)
        draw.line([(0, y), (size, y)], fill=(r, g, b))

    glow = Image.new('RGBA', (size, size), (0,0,0,0))
    gd = ImageDraw.Draw(glow)
    center_x, center_y = size // 2, size // 2
    gd.ellipse([center_x-360, center_y-360, center_x+360, center_y+360], fill=(245, 197, 24, 180))
    glow = glow.filter(ImageFilter.GaussianBlur(90))

    icon_rgba = icon.convert('RGBA')
    icon_rgba = Image.alpha_composite(icon_rgba, glow)

    d2 = ImageDraw.Draw(icon_rgba)
    d2.ellipse([60, 60, size-60, size-60], outline=(245, 197, 24, 255), width=16)
    d2.ellipse([84, 84, size-84, size-84], outline=(34, 197, 94, 220), width=6)

    if os.path.exists('/tmp/nate_head.png'):
        nate = Image.open('/tmp/nate_head.png').convert('RGBA')
        nate_res = nate.resize((620, 620), Image.Resampling.LANCZOS)
        icon_rgba.paste(nate_res, (center_x - 310, center_y - 290), nate_res)

    font = None
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
              '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
              '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf']:
        try:
            font = ImageFont.truetype(p, 64)
            break
        except Exception:
            pass

    if font:
        banner = Image.new('RGBA', (size, size), (0,0,0,0))
        bd = ImageDraw.Draw(banner)
        bd.rounded_rectangle([180, 840, size-180, 940], radius=40, fill=(10, 32, 22, 245), outline=(245, 197, 24, 255), width=8)
        text = 'FLAPPY NATE'
        bbox = bd.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        tx = (size - tw) // 2
        ty = 840 + (100 - th) // 2 - 6
        bd.text((tx+3, ty+3), text, font=font, fill=(0, 0, 0, 200))
        bd.text((tx, ty), text, font=font, fill=(250, 204, 21, 255))
        icon_rgba = Image.alpha_composite(icon_rgba, banner)

    final_icon = icon_rgba.convert('RGB')
    final_icon.save(master_icon_path, quality=100)

master_icon = Image.open(master_icon_path).convert("RGBA")

icon_specs = [
    ("icon_20.png", 20),
    ("icon_29.png", 29),
    ("icon_40.png", 40),
    ("icon_58.png", 58),
    ("icon_76.png", 76),
    ("icon_80.png", 80),
    ("icon_87.png", 87),
    ("icon_120.png", 120),
    ("icon_152.png", 152),
    ("icon_167.png", 167),
    ("icon_180.png", 180),
    ("icon_1024.png", 1024)
]

for filename, s in icon_specs:
    resized = master_icon.resize((s, s), Image.Resampling.LANCZOS)
    resized.save(f"{appicon_dir}/{filename}")

# Also save standalone icons
master_icon.resize((180, 180), Image.Resampling.LANCZOS).save("/home/user/apple-touch-icon.png")
master_icon.resize((180, 180), Image.Resampling.LANCZOS).save(f"{IOS_DIR}/FlappyNate/www/apple-touch-icon.png")
master_icon.resize((512, 512), Image.Resampling.LANCZOS).save("/home/user/app-icon-512.png")

# 2. COMPILE NATIVE ARM64 MACH-O EXECUTABLE FOR SIDELOADLY
print("2. Compiling Native iOS Mach-O arm64 binary for Sideloadly...")

SYSROOT = "/tmp/ios_sysroot"
os.makedirs(f"{SYSROOT}/System/Library/Frameworks/UIKit.framework", exist_ok=True)
os.makedirs(f"{SYSROOT}/System/Library/Frameworks/Foundation.framework", exist_ok=True)
os.makedirs(f"{SYSROOT}/System/Library/Frameworks/WebKit.framework", exist_ok=True)
os.makedirs(f"{SYSROOT}/System/Library/Frameworks/AVFoundation.framework", exist_ok=True)
os.makedirs(f"{SYSROOT}/System/Library/Frameworks/AudioToolbox.framework", exist_ok=True)
os.makedirs(f"{SYSROOT}/usr/lib", exist_ok=True)

def write_tbd(path, install_name, symbols):
    content = f"""--- !tapi-tbd
tbd-version: 4
targets: [ arm64-ios ]
flags: [ not_app_extension_safe ]
install-name: {install_name}
current-version: 1.0
compatibility-version: 1.0
exports:
  - targets: [ arm64-ios ]
    symbols: [ {', '.join(symbols)} ]
...
"""
    with open(path, "w") as f:
        f.write(content)

write_tbd(f"{SYSROOT}/System/Library/Frameworks/UIKit.framework/UIKit.tbd",
          "/System/Library/Frameworks/UIKit.framework/UIKit",
          ["_UIApplicationMain"])

write_tbd(f"{SYSROOT}/System/Library/Frameworks/Foundation.framework/Foundation.tbd",
          "/System/Library/Frameworks/Foundation.framework/Foundation",
          ["_NSLog"])

write_tbd(f"{SYSROOT}/System/Library/Frameworks/WebKit.framework/WebKit.tbd",
          "/System/Library/Frameworks/WebKit.framework/WebKit",
          [])

write_tbd(f"{SYSROOT}/System/Library/Frameworks/AVFoundation.framework/AVFoundation.tbd",
          "/System/Library/Frameworks/AVFoundation.framework/AVFoundation",
          ["_AVAudioSessionCategoryAmbient"])

write_tbd(f"{SYSROOT}/System/Library/Frameworks/AudioToolbox.framework/AudioToolbox.tbd",
          "/System/Library/Frameworks/AudioToolbox.framework/AudioToolbox",
          [])

write_tbd(f"{SYSROOT}/usr/lib/libobjc.tbd",
          "/usr/lib/libobjc.A.dylib",
          ["_objc_getClass", "_sel_registerName", "_objc_msgSend",
           "_objc_allocateClassPair", "_objc_registerClassPair", "_class_addMethod"])

write_tbd(f"{SYSROOT}/usr/lib/libSystem.tbd",
          "/usr/lib/libSystem.B.dylib",
          ["___stack_chk_guard", "___stack_chk_fail"])

native_c_code = """
typedef unsigned long size_t;
typedef void *id;
typedef void *SEL;
typedef void *Class;
typedef signed char BOOL;

struct CGPoint { double x; double y; };
struct CGSize { double width; double height; };
struct CGRect { struct CGPoint origin; struct CGSize size; };

// Dynamic Objective-C runtime & UIKit symbols
extern id objc_getClass(const char *name);
extern SEL sel_registerName(const char *name);
extern id objc_msgSend(id self, SEL op, ...);
extern Class objc_allocateClassPair(Class superclass, const char *name, size_t extraBytes);
extern void objc_registerClassPair(Class cls);
extern BOOL class_addMethod(Class cls, SEL name, void (*imp)(void), const char *types);
extern int UIApplicationMain(int argc, char *argv[], id principalClassName, id delegateClassName);

static id g_window = (void *)0;
static id g_vc = (void *)0;
static id g_webView = (void *)0;

static BOOL vc_prefersStatusBarHidden(id self, SEL _cmd) {
    return 1;
}

static BOOL vc_prefersHomeIndicatorAutoHidden(id self, SEL _cmd) {
    return 1;
}

static unsigned long vc_supportedInterfaceOrientations(id self, SEL _cmd) {
    return 2; // UIInterfaceOrientationMaskPortrait
}

static BOOL vc_shouldAutorotate(id self, SEL _cmd) {
    return 0;
}

static BOOL app_didFinishLaunching(id self, SEL _cmd, id app, id opts) {
    // 1. Audio session setup - allow seamless Web Audio playback with silent switch & background music
    Class cl_AVAudioSession = objc_getClass("AVAudioSession");
    if (cl_AVAudioSession) {
        id session = objc_msgSend(cl_AVAudioSession, sel_registerName("sharedInstance"));
        id strAmbient = objc_msgSend(objc_getClass("NSString"), sel_registerName("stringWithUTF8String:"), "AVAudioSessionCategoryAmbient");
        // AVAudioSessionCategoryOptionMixWithOthers = 1
        objc_msgSend(session, sel_registerName("setCategory:withOptions:error:"), strAmbient, (unsigned long)1, (void *)0);
        objc_msgSend(session, sel_registerName("setActive:error:"), (BOOL)1, (void *)0);
    }

    // 2. Main screen bounds
    Class cl_UIScreen = objc_getClass("UIScreen");
    id mainScreen = objc_msgSend(cl_UIScreen, sel_registerName("mainScreen"));
    typedef struct CGRect (*BoundsFunc)(id, SEL);
    BoundsFunc getBounds = (BoundsFunc)objc_msgSend;
    struct CGRect bounds = getBounds(mainScreen, sel_registerName("bounds"));

    // 3. UIWindow initialization
    Class cl_UIWindow = objc_getClass("UIWindow");
    id winAlloc = objc_msgSend(cl_UIWindow, sel_registerName("alloc"));
    typedef id (*InitWinFunc)(id, SEL, struct CGRect);
    InitWinFunc initWin = (InitWinFunc)objc_msgSend;
    g_window = initWin(winAlloc, sel_registerName("initWithFrame:"), bounds);

    // 4. GameViewController
    Class cl_GameVC = objc_getClass("GameViewController");
    id vcAlloc = objc_msgSend(cl_GameVC, sel_registerName("alloc"));
    g_vc = objc_msgSend(vcAlloc, sel_registerName("init"));

    // 5. WKWebViewConfiguration
    Class cl_WKWebViewConfig = objc_getClass("WKWebViewConfiguration");
    id config = objc_msgSend(objc_msgSend(cl_WKWebViewConfig, sel_registerName("alloc")), sel_registerName("init"));
    objc_msgSend(config, sel_registerName("setAllowsInlineMediaPlayback:"), (BOOL)1);
    objc_msgSend(config, sel_registerName("setMediaTypesRequiringUserActionForPlayback:"), (unsigned long)0);

    id prefs = objc_msgSend(config, sel_registerName("preferences"));
    if (prefs) {
        objc_msgSend(prefs, sel_registerName("setJavaScriptEnabled:"), (BOOL)1);
        id strKey = objc_msgSend(objc_getClass("NSString"), sel_registerName("stringWithUTF8String:"), "allowFileAccessFromFileURLs");
        id numTrue = objc_msgSend(objc_getClass("NSNumber"), sel_registerName("numberWithBool:"), (BOOL)1);
        objc_msgSend(prefs, sel_registerName("setValue:forKey:"), numTrue, strKey);
    }

    // 6. WKWebView instance
    Class cl_WKWebView = objc_getClass("WKWebView");
    id wvAlloc = objc_msgSend(cl_WKWebView, sel_registerName("alloc"));
    typedef id (*InitWvFunc)(id, SEL, struct CGRect, id);
    InitWvFunc initWv = (InitWvFunc)objc_msgSend;
    g_webView = initWv(wvAlloc, sel_registerName("initWithFrame:configuration:"), bounds, config);
    objc_msgSend(g_webView, sel_registerName("setAutoresizingMask:"), (unsigned long)18); // FlexibleWidth | FlexibleHeight

    // Background color: dark weed green #061810
    Class cl_UIColor = objc_getClass("UIColor");
    typedef id (*ColorFunc)(id, SEL, double, double, double, double);
    ColorFunc colorWithRGB = (ColorFunc)objc_msgSend;
    id bgColor = colorWithRGB(cl_UIColor, sel_registerName("colorWithRed:green:blue:alpha:"), 6.0/255.0, 24.0/255.0, 16.0/255.0, 1.0);
    objc_msgSend(g_webView, sel_registerName("setBackgroundColor:"), bgColor);

    id scrollView = objc_msgSend(g_webView, sel_registerName("scrollView"));
    if (scrollView) {
        objc_msgSend(scrollView, sel_registerName("setBounces:"), (BOOL)0);
        objc_msgSend(scrollView, sel_registerName("setAlwaysBounceVertical:"), (BOOL)0);
        objc_msgSend(scrollView, sel_registerName("setAlwaysBounceHorizontal:"), (BOOL)0);
        objc_msgSend(scrollView, sel_registerName("setContentInsetAdjustmentBehavior:"), (long)2); // UIScrollViewContentInsetAdjustmentNever
    }

    // 7. Locate index.html inside application bundle
    Class cl_NSBundle = objc_getClass("NSBundle");
    id mainBundle = objc_msgSend(cl_NSBundle, sel_registerName("mainBundle"));
    id nsStr_index = objc_msgSend(objc_getClass("NSString"), sel_registerName("stringWithUTF8String:"), "index");
    id nsStr_html = objc_msgSend(objc_getClass("NSString"), sel_registerName("stringWithUTF8String:"), "html");
    id nsStr_www = objc_msgSend(objc_getClass("NSString"), sel_registerName("stringWithUTF8String:"), "www");

    id path = objc_msgSend(mainBundle, sel_registerName("pathForResource:ofType:inDirectory:"), nsStr_index, nsStr_html, nsStr_www);
    if (!path) {
        path = objc_msgSend(mainBundle, sel_registerName("pathForResource:ofType:"), nsStr_index, nsStr_html);
    }

    if (path) {
        Class cl_NSURL = objc_getClass("NSURL");
        id fileUrl = objc_msgSend(cl_NSURL, sel_registerName("fileURLWithPath:"), path);
        id bundleUrl = objc_msgSend(mainBundle, sel_registerName("bundleURL"));
        objc_msgSend(g_webView, sel_registerName("loadFileURL:allowingReadAccessToURL:"), fileUrl, bundleUrl);
    }

    // 8. Attach view to GameViewController and present window
    id vcView = objc_msgSend(g_vc, sel_registerName("view"));
    objc_msgSend(vcView, sel_registerName("addSubview:"), g_webView);
    objc_msgSend(g_window, sel_registerName("setRootViewController:"), g_vc);
    objc_msgSend(g_window, sel_registerName("makeKeyAndVisible"));

    return 1;
}

int main(int argc, char *argv[]) {
    // Register GameViewController class dynamically
    Class cl_UIViewController = objc_getClass("UIViewController");
    Class cl_GameVC = objc_allocateClassPair(cl_UIViewController, "GameViewController", 0);
    class_addMethod(cl_GameVC, sel_registerName("prefersStatusBarHidden"), (void (*)(void))vc_prefersStatusBarHidden, "c@:");
    class_addMethod(cl_GameVC, sel_registerName("prefersHomeIndicatorAutoHidden"), (void (*)(void))vc_prefersHomeIndicatorAutoHidden, "c@:");
    class_addMethod(cl_GameVC, sel_registerName("supportedInterfaceOrientations"), (void (*)(void))vc_supportedInterfaceOrientations, "Q@:");
    class_addMethod(cl_GameVC, sel_registerName("shouldAutorotate"), (void (*)(void))vc_shouldAutorotate, "c@:");
    objc_registerClassPair(cl_GameVC);

    // Register AppDelegate class dynamically
    Class cl_NSObject = objc_getClass("NSObject");
    Class cl_AppDelegate = objc_allocateClassPair(cl_NSObject, "AppDelegate", 0);
    class_addMethod(cl_AppDelegate, sel_registerName("application:didFinishLaunchingWithOptions:"), (void (*)(void))app_didFinishLaunching, "c@:@@");
    objc_registerClassPair(cl_AppDelegate);

    id nsStr_AppDelegate = objc_msgSend(objc_getClass("NSString"), sel_registerName("stringWithUTF8String:"), "AppDelegate");
    return UIApplicationMain(argc, argv, (void *)0, nsStr_AppDelegate);
}
"""

binary_path = "/tmp/FlappyNate_binary"
if shutil.which("clang") and shutil.which("ld.lld"):
    with open("/tmp/flappy_macho.c", "w") as f:
        f.write(native_c_code)

    compile_res = subprocess.run([
        "clang", "-target", "arm64-apple-ios14.0", "-O2", "-nostdinc",
        "-c", "/tmp/flappy_macho.c", "-o", "/tmp/flappy_macho.o"
    ], capture_output=True, text=True)
    if compile_res.returncode != 0:
        raise RuntimeError(f"Clang compilation failed: {compile_res.stderr}")

    link_res = subprocess.run([
        "ld.lld", "-flavor", "darwin", "-arch", "arm64",
        "-platform_version", "ios", "14.0", "14.0",
        "-syslibroot", SYSROOT,
        "-framework", "UIKit",
        "-framework", "Foundation",
        "-framework", "WebKit",
        "-framework", "AVFoundation",
        "-framework", "AudioToolbox",
        "-lobjc",
        "-lSystem",
        "-no_fixup_chains",
        "-adhoc_codesign",
        "-e", "_main",
        "-undefined", "dynamic_lookup",
        "-o", binary_path, "/tmp/flappy_macho.o"
    ], capture_output=True, text=True)
    if link_res.returncode != 0:
        raise RuntimeError(f"LLD linking failed: {link_res.stderr}")

    # Save to persistent assets
    os.makedirs("/home/user/assets", exist_ok=True)
    shutil.copy(binary_path, "/home/user/assets/FlappyNate_bin")
    print("Native arm64 binary successfully compiled, linked with genuine Mach-O structure & ad-hoc signature!")
elif os.path.exists("/home/user/assets/FlappyNate_bin"):
    shutil.copy("/home/user/assets/FlappyNate_bin", binary_path)
    print("Loaded pre-compiled genuine Mach-O arm64 binary from assets/FlappyNate_bin!")
else:
    raise RuntimeError("Neither clang nor assets/FlappyNate_bin available!")

# 3. CONSTRUCT PAYLOAD DIRECTORY & APP BUNDLE
print("3. Building Payload/FlappyNate.app structure...")
IPA_STAGE = "/tmp/ipa_stage"
if os.path.exists(IPA_STAGE):
    shutil.rmtree(IPA_STAGE)

APP_DIR = f"{IPA_STAGE}/Payload/FlappyNate.app"
os.makedirs(f"{APP_DIR}/www", exist_ok=True)

# Copy executable binary
shutil.copy("/tmp/FlappyNate_binary", f"{APP_DIR}/FlappyNate")
os.chmod(f"{APP_DIR}/FlappyNate", 0o755)

# Copy web game files into www/ and also root of .app
shutil.copy("/home/user/index.html", f"{APP_DIR}/www/index.html")
shutil.copy("/home/user/index.html", f"{APP_DIR}/index.html")
shutil.copy(f"{IOS_DIR}/FlappyNate/www/apple-touch-icon.png", f"{APP_DIR}/www/apple-touch-icon.png")
shutil.copy(f"{IOS_DIR}/FlappyNate/www/apple-touch-icon.png", f"{APP_DIR}/apple-touch-icon.png")

# Write manifest.json
manifest_json = """{
  "short_name": "Flappy Nate",
  "name": "Flappy Nate: Cartoon Smoke Edition",
  "icons": [
    {
      "src": "apple-touch-icon.png",
      "type": "image/png",
      "sizes": "180x180"
    },
    {
      "src": "/app-icon-512.png",
      "type": "image/png",
      "sizes": "512x512"
    }
  ],
  "start_url": "/index.html",
  "background_color": "#061810",
  "theme_color": "#16a34a",
  "display": "standalone",
  "orientation": "portrait"
}"""
with open(f"{APP_DIR}/www/manifest.json", "w") as f:
    f.write(manifest_json)

# Copy standard iOS Icon assets
shutil.copy(f"{appicon_dir}/icon_120.png", f"{APP_DIR}/AppIcon60x60@2x.png")
shutil.copy(f"{appicon_dir}/icon_180.png", f"{APP_DIR}/AppIcon60x60@3x.png")
shutil.copy(f"{appicon_dir}/icon_152.png", f"{APP_DIR}/AppIcon76x76@2x~ipad.png")
shutil.copy(f"{appicon_dir}/icon_167.png", f"{APP_DIR}/AppIcon83.5x83.5@2x~ipad.png")
shutil.copy(f"{appicon_dir}/icon_1024.png", f"{APP_DIR}/AppStore.png")

for fn, _ in icon_specs:
    shutil.copy(f"{appicon_dir}/{fn}", f"{APP_DIR}/{fn}")

# Copy Assets.xcassets
shutil.copytree(f"{IOS_DIR}/FlappyNate/Assets.xcassets", f"{APP_DIR}/Assets.xcassets")

# Write PkgInfo (standard 8-byte APPL????)
with open(f"{APP_DIR}/PkgInfo", "wb") as f:
    f.write(b"APPL????")

# 4. WRITE COMPREHENSIVE Info.plist FOR SIDELOADLY
print("4. Writing Info.plist...")
info_plist_dict = {
    "CFBundleDevelopmentRegion": "en",
    "CFBundleDisplayName": "Flappy Nate",
    "CFBundleExecutable": "FlappyNate",
    "CFBundleIdentifier": "com.flappy.nate",
    "CFBundleInfoDictionaryVersion": "6.0",
    "CFBundleName": "Flappy Nate",
    "CFBundlePackageType": "APPL",
    "CFBundleShortVersionString": "1.0.0",
    "CFBundleVersion": "1.0.0",
    "CFBundleSupportedPlatforms": [
        "iPhoneOS"
    ],
    "MinimumOSVersion": "14.0",
    "DTPlatformName": "iphoneos",
    "DTPlatformVersion": "17.0",
    "DTSDKName": "iphoneos17.0",
    "UIDeviceFamily": [
        1,
        2
    ],
    "UIRequiredDeviceCapabilities": [
        "arm64"
    ],
    "UIRequiresFullScreen": True,
    "UIStatusBarHidden": True,
    "UIViewControllerBasedStatusBarAppearance": False,
    "UISupportedInterfaceOrientations": [
        "UIInterfaceOrientationPortrait"
    ],
    "UISupportedInterfaceOrientations~ipad": [
        "UIInterfaceOrientationPortrait",
        "UIInterfaceOrientationPortraitUpsideDown",
        "UIInterfaceOrientationLandscapeLeft",
        "UIInterfaceOrientationLandscapeRight"
    ],
    "CFBundleIcons": {
        "CFBundlePrimaryIcon": {
            "CFBundleIconFiles": [
                "AppIcon60x60"
            ],
            "CFBundleIconName": "AppIcon"
        }
    },
    "CFBundleIcons~ipad": {
        "CFBundlePrimaryIcon": {
            "CFBundleIconFiles": [
                "AppIcon60x60",
                "AppIcon76x76",
                "AppIcon83.5x83.5"
            ],
            "CFBundleIconName": "AppIcon"
        }
    },
    "NSAppTransportSecurity": {
        "NSAllowsArbitraryLoads": True
    },
    "ITSAppUsesNonExemptEncryption": False
}

with open(f"{APP_DIR}/Info.plist", "wb") as f:
    plistlib.dump(info_plist_dict, f, fmt=plistlib.FMT_XML)

# Also write to IOS_DIR
with open(f"{IOS_DIR}/FlappyNate/Info.plist", "wb") as f:
    plistlib.dump(info_plist_dict, f, fmt=plistlib.FMT_XML)

# 5. CREATE FLAPPY NATE .IPA ARCHIVE
print("5. Packaging FlappyNate.ipa archive...")
output_ipa = "/home/user/FlappyNate.ipa"
with zipfile.ZipFile(output_ipa, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(IPA_STAGE):
        for file in files:
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, IPA_STAGE)
            # Preserve unix file permissions (0755 for executable)
            st = os.stat(full_path)
            zinfo = zipfile.ZipInfo(rel_path)
            zinfo.external_attr = (st.st_mode & 0xFFFF) << 16
            with open(full_path, "rb") as fp:
                zipf.writestr(zinfo, fp.read(), compress_type=zipfile.ZIP_DEFLATED)

# Replicate to friendly paths & uploads
shutil.copy(output_ipa, "/home/user/flappy-nate.ipa")
shutil.copy(output_ipa, "/home/user/flappy-bird.ipa")
os.makedirs("/home/user/uploads", exist_ok=True)
shutil.copy(output_ipa, "/home/user/uploads/FlappyNate.ipa")
shutil.copy(output_ipa, "/home/user/uploads/flappy-nate.ipa")

ipa_size_mb = os.path.getsize(output_ipa) / (1024 * 1024)
print(f"Generated FlappyNate.ipa: {ipa_size_mb:.2f} MB")

# 6. GENERATE APPLE WEBCLIP PROFILE (.mobileconfig)
print("6. Updating Apple WebClip configuration profile...")
with open("/home/user/apple-touch-icon.png", "rb") as f:
    icon_b64 = base64.b64encode(f.read()).decode("ascii")

import uuid
mobileconfig_plist = {
    "PayloadContent": [
        {
            "FullScreen": True,
            "Icon": base64.b64decode(icon_b64),
            "IsRemovable": True,
            "Label": "Flappy Nate",
            "PayloadDescription": "Configures Flappy Nate App on iOS Home Screen",
            "PayloadDisplayName": "Flappy Nate",
            "PayloadIdentifier": "com.flappy.nate.webclip",
            "PayloadType": "com.apple.webClip.managed",
            "PayloadUUID": str(uuid.uuid4()),
            "PayloadVersion": 1,
            "Precomposed": True,
            "URL": "http://localhost:8080/"
        }
    ],
    "PayloadDescription": "Install Flappy Nate directly onto your iOS Home Screen.",
    "PayloadDisplayName": "Flappy Nate Game",
    "PayloadIdentifier": "com.flappy.nate.profile",
    "PayloadOrganization": "Flappy Nate",
    "PayloadRemovalDisallowed": False,
    "PayloadType": "Configuration",
    "PayloadUUID": str(uuid.uuid4()),
    "PayloadVersion": 1
}

with open("/home/user/FlappyNate.mobileconfig", "wb") as f:
    plistlib.dump(mobileconfig_plist, f, fmt=plistlib.FMT_XML)
shutil.copy("/home/user/FlappyNate.mobileconfig", "/home/user/uploads/FlappyNate.mobileconfig")

print("=== ALL IOS ASSETS AND SIDELOADLY-READY IPA CREATED SUCCESSFULLY! ===")
