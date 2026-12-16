# Tysiąc – Rules Implemented in This Project

## Players and cards
- 3 players and a 24-card deck: 9, 10, J, Q, K, A in four suits
  (HEARTS, DIAMONDS, CLUBS, SPADES).
- Card points: A = 11, 10 = 10, K = 4, Q = 3, J = 2, 9 = 0.
  The whole deck is worth 120 points.

## Dealing
- The first dealer is chosen at random. After each round, the player
  to the dealer's left deals next.
- The dealer gives 7 cards to each player and 3 cards to the musik.

## Redeal
- Before bidding, a player who has all four 9s among their 7 cards
  may ask for a new deal. The same dealer deals again.

## Bidding
- Bidding starts with the player to the dealer's left.
- This first player must bid 100 and cannot pass at that point.
- Bids increase in steps of 10.
- A player may bid more than 120 only if they hold a meldunek
  (a King and Queen of the same suit) in their hand.
- A player who passes cannot bid again in this round.
- Bidding ends when two players have passed. The remaining player
  becomes the declarer.

## Musik
- If the winning bid is higher than 100, the musik is shown to all players.
- If the winning bid is exactly 100, the declarer may choose whether
  to show the musik.
- The declarer takes the musik and then gives 1 card to each opponent,
  so every player has 8 cards.
- After giving the cards, the declarer announces the final bid.
  The final bid can stay the same or be raised, but never lowered.
- Once play has started, the declarer cannot give up the round.

## Playing tricks
- The declarer leads the first trick.
- The winner of each trick leads the next one.
- Players must follow the suit of the led card if they can.
- The second player in a trick must beat the led card if possible:
  - with a higher card of the led suit, or
  - if they have no card of the led suit, with a trump.
- Only if the second player cannot beat the led card may they play
  a lower card (still following suit if they can).
- The third player only has to follow suit.
- A player who cannot follow suit may play any card.
- The trick is won by the highest trump played. If no trump was played,
  it is won by the highest card of the led suit.

## Meldunki
- Values: HEARTS = 100, DIAMONDS = 80, CLUBS = 60, SPADES = 40.
- Any player can declare a meldunek, in any trick, but only when
  they lead that trick.
- To declare it, the player leads the Queen while holding the King
  of the same suit, and announces "meldunek".
- The meldunek's suit becomes the trump suit. A new meldunek
  changes the trump to its suit.
- There is no trump until the first meldunek is declared.
- Meldunek points count only if the player who declared it wins
  at least one trick in that round. Otherwise they score 0 for it.
  The trump still changes.
- Meldunek points are added to the points the player collects in tricks.

## Scoring
- The declarer must collect at least the full bid (cards + meldunki),
  with no rounding. If they reach it, they gain the bid.
  If they are short by even 1 point, they lose the bid.
  Example: bid 120, collected 118 → −120.
- Each opponent scores their own points (cards + meldunki),
  rounded to the nearest 10: 30–34 → 30, 35–39 → 40.

## Beczka
- A player with 800 points or more is "on the barrel" (na beczce).
- A player on the barrel does not score points as an opponent.
  They can only score by winning a bid as the declarer.
- There is no limit on attempts; a player never drops off the barrel.

## End of game
- The game ends when a player reaches 1000 points or more.
  That player wins.