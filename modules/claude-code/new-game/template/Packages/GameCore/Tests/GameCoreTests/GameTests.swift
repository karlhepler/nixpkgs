import GameCore
import Testing

struct GameTests {
    @Test func tapsAreCountedAndTold() {
        var game = Game()
        var told: [Event] = []
        game.take(.tap) { told.append($0) }
        game.take(.tap) { told.append($0) }
        #expect(game.taps == 2)
        #expect(told == [.tapped(count: 1), .tapped(count: 2)])
    }
}
