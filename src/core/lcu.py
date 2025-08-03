import asyncio
import json
import os
import ssl
from enum import IntEnum, StrEnum

import aiohttp
import flet as ft
from aiohttp import BasicAuth

from constants import CA_FILE_PATH
from storage import Storage


class OpCode(IntEnum):
    Subscribe = 5
    Unsubscribe = 6


class Event(StrEnum):
    CurrentChampion = "OnJsonApiEvent_lol-champ-select_v1_current-champion"
    Lobby = "OnJsonApiEvent_lol-lobby_v2_lobby"


class EventType(StrEnum):
    Create = "Create"
    Delete = "Delete"


class LCU:
    def __init__(self, page: ft.Page):
        self.page = page
        self.initialized = False

        self.http_url = None
        self.ws_url = None
        self.session = None
        self.ssl = None

        self.ws = None
        self.ws_event_handlers = {event_type: {} for event_type in EventType}

    async def initialize(self):
        if not os.path.exists(CA_FILE_PATH):
            await self.download_cafile()

        port, password = self.load_lockfile()

        self.http_url = f"https://127.0.0.1:{port}"
        self.ws_url = f"wss://127.0.0.1:{port}"

        auth = BasicAuth("riot", password)
        self.session = aiohttp.ClientSession(raise_for_status=True, auth=auth)
        self.ssl = ssl.create_default_context(cafile=CA_FILE_PATH)

        self.initialized = True

    async def download_cafile(self):
        url = "https://static.developer.riotgames.com/docs/lol/riotgames.pem"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as res:
                with open(CA_FILE_PATH, "w") as f:
                    f.write(await res.text())

    def load_lockfile(self):
        with open(Storage.instance().settings.general.lockfile_path) as f:
            _, _, port, password, _ = f.read().strip().split(":")
            return port, password

    async def get(self, path, **kwargs):
        async with self.session.get(
            f"{self.http_url}{path}", ssl=self.ssl, params=kwargs
        ) as response:
            return await response.json()

    async def current_summoner(self):
        return await self.get("/lol-summoner/v1/current-summoner")

    async def current_champion(self):
        return await self.get("/lol-champ-select/v1/current-champion")

    async def subscribe(self, event: Event):
        while self.ws is None:
            await asyncio.sleep(1)

        await self.ws.send_json([OpCode.Subscribe, event])

    async def unsubscribe(self, event: Event):
        if self.ws:
            await self.ws.send_json([OpCode.Unsubscribe, event])

    def add_ws_event_handler(self, event_type: EventType, event: Event, handler):
        self.ws_event_handlers[event_type][event] = handler

    def remove_ws_event_handler(self, event_type: EventType, event: Event):
        if event in self.ws_event_handlers[event_type]:
            del self.ws_event_handlers[event_type][event]

    async def run_ws_client(self):
        async with self.session.ws_connect(self.ws_url, ssl=self.ssl) as ws:
            self.ws = ws

            async for msg in ws:
                if msg.data:
                    opcode, event, payload = json.loads(msg.data)
                    event_type = payload["eventType"]

                    if event in self.ws_event_handlers[event_type]:
                        await self.ws_event_handlers[event_type][event](payload["data"])

        self.ws = None
