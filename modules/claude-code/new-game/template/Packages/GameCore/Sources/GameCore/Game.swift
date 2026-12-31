/// What the player does.
public enum Move: Equatable, Sendable {
    case tap
}

/// What happened because of it: for the screen to show, a sound to follow, a save to write.
public enum Event: Equatable, Sendable {
    case tapped(count: Int)
}

/// The whole game as a value: a move goes in, what happened comes out through `tell`, and nothing is thrown. No screen, clock or chance of its
/// own (those are handed in), so any moment can be made, saved and tested.
public struct Game: Equatable, Codable, Sendable {
    public private(set) var taps = 0

    public init() {}

    public mutating func take(_ move: Move, tell: (Event) -> Void) {
        switch move {
        case .tap:
            taps += 1
            tell(.tapped(count: taps))
        }
    }
}
