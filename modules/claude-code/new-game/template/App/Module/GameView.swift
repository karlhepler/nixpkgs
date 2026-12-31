import GameCore
import SwiftUI

/// The first build: a dark screen with the game's name, counting taps, to see it open and feel touches on the real device. The first real
/// screen takes its place.
struct GameView: View {
    @State private var game = Game()

    var body: some View {
        VStack(spacing: 12) {
            Text(verbatim: "{{NAME}}").font(.title.bold())
            Text(verbatim: game.taps == 0 ? "Tap" : "\(game.taps)").font(.title2.monospacedDigit())
        }
        .multilineTextAlignment(.center)
        .foregroundStyle(.white)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(.black)
        .contentShape(.rect)
        .onTapGesture { game.take(.tap) { _ in } }
        #if os(iOS)
        .statusBarHidden()   // (the Info.plist's own setting alone leaves the clock showing on an iPad)
        #endif
    }
}
