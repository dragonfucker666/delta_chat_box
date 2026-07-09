#!/usr/bin/env python3
"""
Partly stolen from https://github.com/deltachat-bot/echo/blob/main/python/echo_bot.py
"""
import logging
import sys
import os
import threading
import subprocess

from deltachat_rpc_client import DeltaChat, EventType, Rpc, SpecialContactId


def serve(command, send_text):
    logging.info("Executing command...")
    output = subprocess.run(
        ['bash'],
        input=command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    ).stdout
    logging.info(f"Command executed, sending the output back:\n{output}")
    send_text(output)


def main():
    allowed_chats_ids = set(int(id_) for id_ in os.environ["ALLOWED_CHATS_IDS"].split(","))
    dcaccount_link = os.environ["DCACCOUNT_LINK"]
    os.makedirs("/data", exist_ok=True)
    with Rpc(accounts_dir="/data") as rpc:
        deltachat = DeltaChat(rpc)

        accounts = deltachat.get_all_accounts()
        account = accounts[0] if accounts else deltachat.add_account()
        account.set_config("bot", "1")
        account.set_config("displayname", "Delta Chat box")
        account.set_config("delete_device_after", "60")
        account.set_config("download_limit", "1")
        if not account.is_configured():
            logging.info("Account is not configured, configuring")
            account.set_config_from_qr(dcaccount_link)
            account.configure()
            logging.info("Configured")
        else:
            logging.info("Account is already configured")

        logging.info(f"Account QR code: {account.get_qr_code()}")

        deltachat.start_io()

        while True:
            event = account.wait_for_event()
            if event["kind"] == EventType.INFO:
                logging.info("%s", event["msg"])
            elif event["kind"] == EventType.WARNING:
                logging.warning("%s", event["msg"])
            elif event["kind"] == EventType.ERROR:
                logging.error("%s", event["msg"])
            elif event["kind"] == EventType.INCOMING_MSG:
                chat_id = event["chat_id"]
                snapshot = account.get_message_by_id(event["msg_id"]).get_snapshot()
                if snapshot.from_id != SpecialContactId.SELF and not snapshot.is_bot and not snapshot.is_info:
                    text = snapshot.text
                    logging.info(f"Got a message from chat id {chat_id}, message: {text}")
                    if event["chat_id"] in allowed_chats_ids:
                        threading.Thread(target=serve, args=(text, snapshot.chat.send_text)).start()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
