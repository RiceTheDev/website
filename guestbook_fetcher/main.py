import fetch_guestbook
import generator

comments = fetch_guestbook.get_comments()
generator.generator_html(comments)
generator.generator_html_old(comments)