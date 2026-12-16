# guestbook_fetcher

hey! this is a straight copy from my blog's generator, check it out if you want a more advanced version of this.
[bloggen](https://github.com/ricethedev/blooog/tree/master/bloggen)

## setup

all of the settings live in ```config.py```, there are a few options,

* `GUESTBOOK_URL` - URL for your guestbook service 
* `GUESTBOOK_COMMENT_TEMPLATE` - html template for every comment
* `HTML_TEMPLATE_PATH` - path for your homepage template
* `OUTPUT_HTML` - output path for the generated page

## what is "guestbook service/api"?

the guestbook api that i use is just an api with a database connected to it, a better specification and a example can be found at my blog's static generator docs [here!](https://github.com/RiceTheDev/blooog/blob/master/bloggen/readme.md)