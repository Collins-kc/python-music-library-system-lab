#!/usr/bin/env python3


class Song:
    """A song that also tracks information about all songs."""

    # Class attributes are shared by every song
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the shared data each time a song is created
        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increase the total number of songs by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add a genre only if it is not already listed."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add an artist only if they are not already listed."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Count the songs in each genre."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Count the songs by each artist."""
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1