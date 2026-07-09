# Delta Chat box

is a simple chat bot that executes only your Bash commands in its own container, returning the results

Don't forget to mount `/data` from the container to save the DeltaChat profile of the bot

Don't forget to mount other directories if you want your data to persist

## Running

Build first:

```
docker build -t dcb .
```

Then run by the image, change the parameters to fit you (you can get chat ids from logs):

```
docker run -e ALLOWED_CHATS_IDS=123,456 -e PYTHONUNBUFFERED=1 -e DCACCOUNT_LINK=dcaccount:https://your.relay/new -v ~/dcb:/data -d
```

## If you don't like it's so big

* Change `-trixie` to `-alpine` in `Dockerfile`
* Change `"bash"` to `"sh"` in `bot.py`
