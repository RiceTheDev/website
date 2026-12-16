from datetime import datetime
import html
import config

def generator_html(_posts):
    print("generation html...")
    post_html = []
    try:
        home_template = "".join(open(config.HTML_TEMPLATE_PATH, "r").readlines())

        home_template = home_template.replace("<GUESTBOOK_URL>", config.GUESTBOOK_URL + "/submit")

        for post in _posts:
            temp = config.GUESTBOOK_COMMENT_TEMPLATE

            date = datetime.strptime(post["date"], "%Y-%m-%d %H:%M:%S")
            pretty_date = datetime.strftime(date, "%m/%d/%Y")

            temp = temp.replace("<NAME>", html.escape(post["name"]))
            # optional: replace new lines with <br>
            temp = temp.replace("<TEXT>", html.escape(post["message"]).replace("\n", "<br>"))
            temp = temp.replace("<DATE>", html.escape(pretty_date))
            post_html.append(temp)

        home_template = home_template.replace("<!--POSTS-->", "".join(post_html))

        open(config.OUTPUT_HTML + "index.html", "w").write(home_template)

        print(f"wrote homepage at {config.OUTPUT_HTML}index.html")
    except Exception as e:
        print(f"FATAL ERROR: {e}, couldn\'t generate html, quitting!")
        exit(1)

def generator_html_old(_posts):
    print("generation old page html...")
    post_html = []
    try:
        home_template = "".join(open(config.OLD_HTML_TEMPLATE_PATH, "r").readlines())

        for post in _posts:
            temp = config.GUESTBOOK_COMMENT_OLD_TEMPLATE

            date = datetime.strptime(post["date"], "%Y-%m-%d %H:%M:%S")
            pretty_date = datetime.strftime(date, "%B %-d, %Y")

            temp = temp.replace("<NAME>", html.escape(post["name"]))
            # optional: replace new lines with <br>
            temp = temp.replace("<TEXT>", html.escape(post["message"]).replace("\n", "<br>"))
            temp = temp.replace("<DATE>", html.escape(pretty_date))
            post_html.append(temp)

        home_template = home_template.replace("<!--POSTS-->", "".join(post_html))

        open(config.OUTPUT_HTML_OLD + "index.html", "w").write(home_template)

        print(f"wrote old homepage at {config.OUTPUT_HTML_OLD}index.html")
    except Exception as e:
        print(f"FATAL ERROR: {e}, couldn\'t generate old html, quitting!")
        exit(1)
