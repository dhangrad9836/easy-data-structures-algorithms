"""playlist.py - a music playlist built as a singly linked list.

A linked list stores each item in a small object called a node. The node holds
the item and a link (a pointer) to the next node. The playlist keeps one link,
``head``, to the first node. From that link you can reach every song.

Run it:
    python3 playlist.py
"""

from __future__ import annotations

from typing import Iterator, List, Optional


class Song:
    """One node in the chain: a title, an artist, and a link to the next song."""

    def __init__(self, title: str, artist: str) -> None:
        self.title: str = title
        self.artist: str = artist
        self.next: Optional["Song"] = None

    def __repr__(self) -> str:
        return f"Song({self.title!r}, {self.artist!r})"


class Playlist:
    """A singly linked list of songs. The head is the first song."""

    def __init__(self) -> None:
        self.head: Optional[Song] = None
        self.length = 0

    def __len__(self) -> int:
        return self.length

    def __iter__(self) -> Iterator[Song]:
        node = self.head
        while node is not None:
            yield node
            node = node.next

    def append(self, title: str, artist: str) -> Song:
        """Add a song at the end. Walk to the last node, then link to it."""
        song = Song(title, artist)
        if self.head is None:
            self.head = song
            self.length = 1
            return song
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = song
        self.length += 1
        return song

    def prepend(self, title: str, artist: str) -> Song:
        """Add a song at the front. The new node points at the old head."""
        song = Song(title, artist)
        song.next = self.head
        self.head = song
        self.length += 1
        return song

    def insert_after(self, after_title: str, title: str, artist: str) -> bool:
        """Add a song directly after the first song with that title."""
        anchor = self.find(after_title)
        if anchor is None:
            return False
        song = Song(title, artist)
        song.next = anchor.next
        anchor.next = song
        self.length += 1
        return True

    def find(self, title: str) -> Optional[Song]:
        """Return the first node with this title, or None."""
        for song in self:
            if song.title == title:
                return song
        return None

    def position(self, title: str) -> int:
        """Return the 1-based position of a title, or 0 when it is missing."""
        for index, song in enumerate(self, start=1):
            if song.title == title:
                return index
        return 0

    def remove(self, title: str) -> bool:
        """Unlink the first song with this title. Return True when it was found."""
        previous: Optional[Song] = None
        node = self.head
        while node is not None and node.title != title:
            previous = node
            node = node.next
        if node is None:
            return False
        if previous is None:
            self.head = node.next
        else:
            previous.next = node.next
        node.next = None
        self.length -= 1
        return True

    def to_list(self) -> List[str]:
        """Return the titles in order, as a normal Python list."""
        return [song.title for song in self]

    def chain(self) -> str:
        """Show the links in text form, for example A -> B -> None."""
        if self.head is None:
            return "None"
        return " -> ".join(self.to_list()) + " -> None"

    def play_all(self) -> None:
        """Walk the chain from the head and print every song."""
        if self.head is None:
            print("The playlist is empty. Nothing to play.")
            return
        for index, song in enumerate(self, start=1):
            print(f"{index:>2}. {song.title} - {song.artist}")


def main() -> None:
    playlist = Playlist()

    print("== 1. An empty playlist ==")
    print("chain:", playlist.chain())
    print("songs:", len(playlist))
    playlist.play_all()
    print()

    print("== 2. Add songs at the end ==")
    playlist.append("Intro", "The Setups")
    playlist.append("Skyline", "Neon Hours")
    playlist.append("Outro", "The Setups")
    print("chain:", playlist.chain())
    print("songs:", len(playlist))
    print()

    print("== 3. Add a song at the front ==")
    playlist.prepend("Wake Up", "Morning Bus")
    print("chain:", playlist.chain())
    print()

    print("== 4. Add a song after 'Skyline' ==")
    added = playlist.insert_after("Skyline", "Night Drive", "Neon Hours")
    print("insert_after ->", added)
    print("chain:", playlist.chain())
    print()

    print("== 5. A title that is not in the list ==")
    print("insert_after ->", playlist.insert_after("Ghost Track", "Lost", "Nobody"))
    print("chain:", playlist.chain())
    print()

    print("== 6. Find a song ==")
    print("find('Skyline') ->", playlist.find("Skyline"))
    print("position of 'Skyline':", playlist.position("Skyline"))
    print("position of 'Ghost Track':", playlist.position("Ghost Track"))
    print()

    print("== 7. Play every song ==")
    playlist.play_all()
    print()

    print("== 8. Remove the head ==")
    print("remove('Wake Up') ->", playlist.remove("Wake Up"))
    print("head is now:", playlist.head.title)
    print("chain:", playlist.chain())
    print()

    print("== 9. Remove a middle song ==")
    print("remove('Night Drive') ->", playlist.remove("Night Drive"))
    print("chain:", playlist.chain())
    print("songs:", len(playlist))
    print()

    print("== 10. Remove a song that is not there ==")
    print("remove('Ghost Track') ->", playlist.remove("Ghost Track"))
    print("chain:", playlist.chain())


if __name__ == "__main__":
    main()
