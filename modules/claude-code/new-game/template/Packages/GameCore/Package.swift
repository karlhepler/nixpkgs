// swift-tools-version: 6.0
import PackageDescription

// The game with no screen: its rules, built and tested from the terminal in seconds. (macOS is here for that, whether or not there's a Mac
// version.) A new subject gets its own target, never a file that every change has to touch.
let package = Package(
    name: "GameCore",
    platforms: [.iOS(.v{{PACKAGE_IOS}}), .macOS(.v{{PACKAGE_MACOS}})],
    products: [.library(name: "GameCore", targets: ["GameCore"])],
    targets: [
        .target(name: "GameCore"),
        .testTarget(name: "GameCoreTests", dependencies: ["GameCore"]),
    ]
)
