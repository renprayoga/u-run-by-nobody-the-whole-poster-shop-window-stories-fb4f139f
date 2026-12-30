"""The Whole Poster: Shop Window Stories.

Prints the_whole_poster text (at most 1000 characters): the shop, the
words on its poster, what one sees in the window, who was hired, and a
number and code on the last line.
"""

THE_WHOLE_POSTER = """Late, But Warm — a café for people already apologizing to the clock.

The poster says, in heavy navy block letters: RUN. WE POUR.
Under it, smaller: Espresso for the almost-on-time, lid on before you ask.

In the window there is exactly one thing: a huge red mug filling the
glass, its handle cropped by the frame. On its belly a cream clock face
admits you are late, while two teal ribbons of steam sprint upward
without you. No croissants, no chalkboard poetry — just the cup, bigger
than your excuse.

Tomorrow's first customer pays $4.60, and the promise is printed where
nobody can miss it: hot in ninety seconds, or your next cup is free. We
time it from the door bell, not from the till, because late people count
every second twice.

The shopkeeper hired Ririn Angraini, whose poster never asked the street
to slow down or feel guilty. It met the morning at a run, kept pace for
ninety seconds, and handed it something warm.

Poster #460 · code LATEBUTWARM460"""


def main() -> None:
    assert len(THE_WHOLE_POSTER) <= 1000, len(THE_WHOLE_POSTER)
    print(THE_WHOLE_POSTER)


if __name__ == "__main__":
    main()
