GUESTBOOK_COMMENT_TEMPLATE = """
            <div class="gb-message">
                <div class="gb-message-info">
                    <strong><NAME></strong>
                    <span><DATE></span>
                </div>
                <p><TEXT></p>
            </div>
"""
GUESTBOOK_COMMENT_OLD_TEMPLATE = """
            <table class="entry" cellpadding="8" cellspacing="0" border="1" summary="Guestbook entry">
                <tr>
                    <td>
                        <b><NAME></b>
                        <small>- <DATE></small>

                        <div></div>

                        <TEXT>
                    </td>
                </tr>
            </table>
"""

GUESTBOOK_URL = "https://blog.raice.workers.dev"
HTML_TEMPLATE_PATH = "templates/homepage_template.html"
OLD_HTML_TEMPLATE_PATH = "templates/old_homepage_template.html"
OUTPUT_HTML = "./"
OUTPUT_HTML_OLD = "./old/"