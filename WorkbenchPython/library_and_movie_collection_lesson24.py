#Problem 2. LibrarySystem Create a new class `LibrarySystem` defined by the following attributes:

# class LibrarySystem:

#     def __init__(self, library_name, total_books=0):
#         self.__library_name = library_name
#         self.__total_books = total_books
#         self.catalog = []
#         self.__check_ins = 0
#         self.__check_outs = 0

#     def add_book(self, book_name):
#         self.__total_books += 1
#         self.__check_ins += 1
#         self.catalog.append("Added: " + book_name)

#     def borrow_book(self, book_name):
#         if self.__total_books <= 0:
#             print(f"Cannot borrow '{book_name}': no books available in {self.__library_name}.")
#             return
#         self.__total_books -= 1
#         self.__check_outs += 1
#         self.catalog.append("Borrowed: " + book_name)

#     def transfer_book(self, other_library, book_name):
#         if self.__total_books <= 0:
#             print(f"Cannot transfer '{book_name}': no books available in {self.__library_name}.")
#             return

#         self.__total_books -= 1
#         self.__check_outs += 1

#         other_library.__total_books += 1
#         other_library.__check_ins += 1

#         entry = f"Transfer to {other_library.__library_name}: - {book_name}"
#         self.catalog.append(entry)
#         other_library.catalog.append(entry)

#     def generate_report(self):
#         print(f"Library: {self.__library_name}")
#         print("Operations:")
#         for operation in self.catalog:
#             print(f"  {operation}")
#         print(f"Total check-ins: {self.__check_ins}")
#         print(f"Total check-outs: {self.__check_outs}")
#         print(f"Current number of books: {self.__total_books}")

#     def get_total_books(self):
#         return self.__total_books

#     def clear_catalog(self):
#         self.catalog.clear()
#         self.__check_ins = 0
#         self.__check_outs = 0


# def main():
#     library = LibrarySystem("Main Library")
#     library2 = LibrarySystem("Library 2")

#     library.add_book("Book 1")
#     library.add_book("Book 2")
#     library.add_book("Book 3")
#     library.borrow_book("Book 1")
#     library.transfer_book(library2, "Book 2")

#     library.generate_report()
#     print()
#     library2.generate_report()

#     library.clear_catalog()
#     print()
#     library.generate_report()


# if __name__ == "__main__":
#     main()

# ------------------------------------------------------------------------------

#Exercise 6 – Movie Collection Create a MovieCollection class. Each movie should have: Title Genre Rating Year Create methods to: Add a movie. Remove a movie. Search by title. Search by genre. Display movies sorted by rating. Display movies sorted by year. Calculate average rating.

# class MovieCollection:

#     def __init__(self):
#         self.movies = []

#     def add_movie(self, title, genre, rating, year):
#         movie = {"title": title, "genre": genre, "rating": rating, "year": year}
#         self.movies.append(movie)

#     def remove_movie(self, title):
#         for movie in self.movies:
#             if movie["title"] == title:
#                 self.movies.remove(movie)
#                 return
#         print(f"Movie '{title}' not found.")

#     def search_by_title(self, title):
#         for movie in self.movies:
#             if movie["title"] == title:
#                 print(f"Movie found: {self.format_movie(movie)}")
#                 return
#         print(f"Movie '{title}' not found.")

#     def search_by_genre(self, genre):
#         found = False
#         for movie in self.movies:
#             if movie["genre"] == genre:
#                 print(f"Movie found: {self.format_movie(movie)}")
#                 found = True
#         if not found:
#             print(f"No movies with genre '{genre}' found.")

#     def sort_by_rating(self):
#         for movie in sorted(self.movies, key=lambda m: m["rating"], reverse=True):
#             print(self.format_movie(movie))

#     def sort_by_year(self):
#         for movie in sorted(self.movies, key=lambda m: m["year"], reverse=True):
#             print(self.format_movie(movie))

#     def calculate_average_rating(self):
#         if not self.movies:
#             print("No movies in the collection.")
#             return
#         total_rating = 0
#         for movie in self.movies:
#             total_rating += movie["rating"]
#         average_rating = total_rating / len(self.movies)
#         print(f"Average rating: {average_rating:.2f}")

#     def format_movie(self, movie):
#         return f"{movie['title']} - {movie['genre']} - {movie['rating']} - {movie['year']}"


# def main():
#     movies_collection = MovieCollection()
#     movies_collection.add_movie("The Shawshank Redemption", "Drama", 9.3, 1994)
#     movies_collection.add_movie("The Godfather", "Drama", 9.2, 1972)
#     movies_collection.add_movie("The Godfather: Part II", "Drama", 9.0, 1974)
#     movies_collection.add_movie("The Dark Knight", "Action", 9.0, 2008)
#     movies_collection.add_movie("12 Angry Men", "Drama", 8.9, 1957)
#     movies_collection.add_movie("Schindler's List", "Drama", 9.0, 1993)

#     movies_collection.search_by_title("The Shawshank Redemption")
#     print()
#     movies_collection.search_by_genre("Drama")
#     print()
#     movies_collection.sort_by_rating()
#     print()
#     movies_collection.sort_by_year()
#     print()
#     movies_collection.calculate_average_rating()


# if __name__ == "__main__":
#     main()