"""Makes a new game's repo: an app that opens, its rules package, scripts and notes. Nothing goes to GitHub or a device yet.

  new-repo.py "Game Name" --devices iphone[,ipad][,mac] --orientation portrait|landscape|any
              [--folder game-name] [--module GameName] [--category simulation-games] [--ios 18.0] [--macos 15.0]

What is the owner's alone (signing team, devices, folders) comes from ~/.config/new-game/settings.json, written by overconfig.nix. The files are
../template's, their {{WORDS}} filled in; the Xcode project is made here, because it is what differs most from game to game."""
import argparse, json, pathlib, re, shutil, subprocess, sys

SETTINGS = pathlib.Path("~/.config/new-game/settings.json").expanduser()
TEMPLATE = pathlib.Path(__file__).resolve().parent.parent / "template"
TURNS = {"portrait": ["Portrait"], "landscape": ["LandscapeLeft", "LandscapeRight"], "any": ["Portrait", "LandscapeLeft", "LandscapeRight"]}
SPOKEN = {"iphone": "iPhone", "ipad": "iPad", "mac": "Mac"}


def arguments():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("name")
    ask.add_argument("--devices", required=True, type=lambda text: text.lower().split(","))
    ask.add_argument("--orientation", required=True, choices=TURNS)
    ask.add_argument("--folder")
    ask.add_argument("--module")
    ask.add_argument("--category", default="games", help="Apple's own word, e.g. puzzle-games, kids-games")
    ask.add_argument("--ios", default="18.0")
    ask.add_argument("--macos", default="15.0")
    asked = ask.parse_args()
    words = re.findall(r"[A-Za-z0-9]+", re.sub(r"['’]", "", asked.name))
    if not words or re.search(r'["\\\n]', asked.name): ask.error("the name needs letters, and no quotes or backslashes")
    asked.folder = asked.folder or "-".join(words).lower()
    asked.module = asked.module or "".join(word[0].upper() + word[1:] for word in words)
    if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", asked.module): ask.error(f"'{asked.module}' can't name Swift code: give --module, starting with a capital letter")
    if asked.module == "GameCore": ask.error("GameCore is the rules' own name: give --module")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", asked.folder): ask.error("--folder is lowercase letters, digits and dashes")
    if not asked.devices or set(asked.devices) - set(SPOKEN): ask.error("--devices is any of iphone,ipad,mac")
    return asked


def project(asked, team, bundle):
    """The Xcode project (Xcode 27's project.xcproj, which is JSON)."""
    mobile, mac = [d for d in asked.devices if d != "mac"], "mac" in asked.devices
    settings = {
        "CODE_SIGN_STYLE": "Automatic", "CURRENT_PROJECT_VERSION": "1", "MARKETING_VERSION": "0.1.0", "DEVELOPMENT_TEAM": team,
        "PRODUCT_BUNDLE_IDENTIFIER": bundle, "PRODUCT_NAME": "$(TARGET_NAME)", "ENABLE_PREVIEWS": "YES", "GENERATE_INFOPLIST_FILE": "YES",
        "INFOPLIST_KEY_CFBundleDisplayName": asked.name, "INFOPLIST_KEY_ITSAppUsesNonExemptEncryption": "NO",
        "INFOPLIST_KEY_GCSupportsGameMode": "YES", "INFOPLIST_KEY_LSApplicationCategoryType": f"public.app-category.{asked.category}",
        "LD_RUNPATH_SEARCH_PATHS": "@executable_path/Frameworks", "STRING_CATALOG_GENERATE_SYMBOLS": "YES", "SWIFT_EMIT_LOC_STRINGS": "YES",
        "SWIFT_VERSION": "6.0", "SWIFT_DEFAULT_ACTOR_ISOLATION": "MainActor", "SWIFT_APPROACHABLE_CONCURRENCY": "YES",
        "SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY": "YES", "SUPPORTS_MACCATALYST": "NO",
        "SUPPORTS_MAC_DESIGNED_FOR_IPHONE_IPAD": "NO", "SUPPORTS_XR_DESIGNED_FOR_IPHONE_IPAD": "NO",
        "SUPPORTED_PLATFORMS": " ".join(["iphoneos iphonesimulator"] * bool(mobile) + ["macosx"] * mac),
        "SDKROOT": "auto" if mobile and mac else "macosx" if mac else "iphoneos",
    }
    if mobile:
        settings |= {"IPHONEOS_DEPLOYMENT_TARGET": asked.ios, "TARGETED_DEVICE_FAMILY": ",".join(str(1 + (d == "ipad")) for d in sorted(mobile, reverse=True))}
        for sdk in ("iphoneos*", "iphonesimulator*"):
            settings |= {f"INFOPLIST_KEY_UIApplicationSceneManifest_Generation[sdk={sdk}]": "YES",
                         f"INFOPLIST_KEY_UIApplicationSupportsIndirectInputEvents[sdk={sdk}]": "YES", f"INFOPLIST_KEY_UILaunchScreen_Generation[sdk={sdk}]": "YES"}
        for device in mobile:   # (an iPad game that turns at all is expected to turn upside down too)
            turns = TURNS[asked.orientation] + ["PortraitUpsideDown"] * (device == "ipad" and asked.orientation != "landscape")
            settings[f"INFOPLIST_KEY_UISupportedInterfaceOrientations_{SPOKEN[device]}"] = " ".join("UIInterfaceOrientation" + turn for turn in turns)
    if mac:
        settings |= {"MACOSX_DEPLOYMENT_TARGET": asked.macos, "ENABLE_APP_SANDBOX": "YES", "ENABLE_HARDENED_RUNTIME": "YES",
                     "INFOPLIST_KEY_LSSupportsGameMode": "YES", "LD_RUNPATH_SEARCH_PATHS[sdk=macosx*]": "@executable_path/../Frameworks"}
    # (A plain setting beats its own [config=Debug] beside it, without a word: write both, never one of each.)
    shared = {
        "ALWAYS_SEARCH_USER_PATHS": "NO", "CLANG_ENABLE_MODULES": "YES", "CLANG_ENABLE_OBJC_ARC": "YES", "COPY_PHASE_STRIP": "NO",
        "ENABLE_USER_SCRIPT_SANDBOXING": "YES", "LOCALIZATION_PREFERS_STRING_CATALOGS": "YES", "MTL_FAST_MATH": "YES",
        "DEBUG_INFORMATION_FORMAT[config=Debug]": "dwarf", "DEBUG_INFORMATION_FORMAT[config=Release]": "dwarf-with-dsym",
        "ENABLE_TESTABILITY[config=Debug]": "YES", "GCC_OPTIMIZATION_LEVEL[config=Debug]": "0", "MTL_ENABLE_DEBUG_INFO[config=Debug]": "INCLUDE_SOURCE",
        "MTL_ENABLE_DEBUG_INFO[config=Release]": "NO", "ONLY_ACTIVE_ARCH[config=Debug]": "YES",
        "SWIFT_ACTIVE_COMPILATION_CONDITIONS[config=Debug]": "DEBUG $(inherited)", "SWIFT_OPTIMIZATION_LEVEL[config=Debug]": "-Onone",
        "SWIFT_COMPILATION_MODE[config=Release]": "wholemodule",
    }
    xcode = re.search(r"Xcode (\S+)", subprocess.run(["xcodebuild", "-version"], capture_output=True, text=True, check=True).stdout)[1]
    name = asked.module
    return json.dumps({
        "default-configuration": "Release", "configurations": ["Debug", "Release"], "localizations": {"development": "en", "supported": ["Base"]},
        "packages": [{"kind": "local", "path": "../Packages/GameCore"}],
        "files": [{"kind": "folder", "path": name, "target-membership": [name]},
                  {"kind": "group", "name": "Products", "children": [
                      {"path": f"<PRODUCTS>/{name}.app", "id": "7A10C0DE0000000000000001", "type": "wrapper.application", "index": False}]}],
        "targets": [{"name": name, "id": "7A10C0DE0000000000000002", "product": f"Products/{name}.app", "product-type": "application",
                     "build-phases": ["compile-sources", "frameworks", "resources"],
                     "package-product-members": [{"product-name": "GameCore", "build-phase": {"build-phase": "frameworks"}}],
                     "build-settings": dict(sorted(settings.items()))}],
        "build-settings": dict(sorted(shared.items())), "last-upgrade": xcode, "last-swift-update": xcode,
    }, indent=2, ensure_ascii=False) + "\n"


def heavy(owner):
    """The lock that keeps one heavy job at a time on this Mac: every game's is a copy of the same file, so take the newest."""
    copies = [path for sibling in owner["siblings"] for path in (pathlib.Path(owner["games"], sibling, place).expanduser() for place in ("scripts/heavy", "v2/tools/heavy")) if path.exists()]
    if not copies: sys.exit("No scripts/heavy in any of the owner's other games (\"siblings\" in the settings)")
    return max(copies, key=lambda path: path.stat().st_mtime)


def main():
    asked = arguments()
    if not SETTINGS.exists(): sys.exit(f"{SETTINGS} is missing: it's written by overconfig.nix (~/.config/nixpkgs), then hms")
    owner = json.loads(SETTINGS.read_text())
    repo = pathlib.Path(owner["games"], asked.folder).expanduser()
    if repo.exists(): sys.exit(f"{repo} is there already: nothing changed")
    lock, bundle = heavy(owner), f"{owner['bundlePrefix']}.{asked.module}"
    mobile = [d for d in asked.devices if d != "mac"]
    builds = ['"generic/platform=iOS"'] * bool(mobile) + ['"generic/platform=macOS"'] * ("mac" in asked.devices)
    words = {
        "NAME": asked.name, "MODULE": asked.module, "FOLDER": asked.folder, "BUNDLE": bundle, "GITHUB": owner["github"], "IOS": asked.ios, "MACOS": asked.macos,
        "DEVICES": ", ".join(SPOKEN[d] for d in asked.devices), "ORIENTATION": {"any": "any way up"}.get(asked.orientation, f"{asked.orientation} only"),
        "DEVICE_IDS": " ".join(owner["devices"][d] for d in mobile), "MAC": "yes" if "mac" in asked.devices else "no", "DESTINATIONS": " ".join(builds),
        "PACKAGE_IOS": asked.ios.split(".")[0], "PACKAGE_MACOS": asked.macos.split(".")[0],
        "SIBLINGS": ", ".join(f"`{owner['games']}/{s}`" for s in owner["siblings"]),
    }
    fill = lambda text: re.sub(r"\{\{(\w+)\}\}", lambda found: words[found[1]], text)
    for source in sorted(TEMPLATE.rglob("*")):
        if source.is_dir(): continue
        target = repo / str(source.relative_to(TEMPLATE)).replace("Module", asked.module).replace("gitignore", ".gitignore")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(fill(source.read_text()))
        target.chmod(0o755 if target.parent == repo / "scripts" else 0o644)
    shutil.copyfile(lock, repo / "scripts/heavy")
    (repo / "scripts/heavy").chmod(0o755)
    built = repo / f"App/{asked.module}.xcodeproj/project.xcproj"
    built.parent.mkdir(parents=True)
    built.write_text(project(asked, owner["team"], bundle))
    subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
    print(f"{repo}\n{asked.name}: {words['DEVICES']}, {words['ORIENTATION']}, {bundle}\nNext, there: scripts/install")


main()
