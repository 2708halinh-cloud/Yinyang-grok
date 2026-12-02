import asyncio
import secrets

from TESSERACT_OS.audit.receipt_ledger import So
from TESSERACT_OS.runtime_gateway.gateway import xu_ly


class Nut:
    def __init__(self, ten: str, cfg: dict) -> None:
        self.ten = ten
        self.cfg = cfg
        self.so = So()
        self.hop: asyncio.Queue = asyncio.Queue()
        self.ket: list[dict] = []

    async def gui(self, req: dict) -> str:
        ma = secrets.token_hex(4)
        await self.hop.put({**req, "ma": ma, "nut": self.ten})
        return ma

    async def chay(self) -> None:
        while True:
            req = await self.hop.get()
            try:
                if req is None:
                    return
                ra = xu_ly(req, self.cfg, self.so)
                self.ket.append({"ma": req.get("ma"), "nut": self.ten, "qua": ra["qua"], "nd": ra["nd"]})
            finally:
                self.hop.task_done()


class Mang:
    def __init__(self, cfg: dict) -> None:
        self.cfg = cfg
        self.nut: dict[str, Nut] = {}

    def them(self, ten: str) -> Nut:
        if ten in self.nut:
            return self.nut[ten]
        nut = Nut(ten, self.cfg)
        self.nut[ten] = nut
        return nut

    async def phat(self, ten: str, req: dict) -> str:
        return await self.nut[ten].gui(req)

    async def het(self) -> None:
        tac = [asyncio.create_task(nut.chay()) for nut in self.nut.values()]
        await asyncio.gather(*(nut.hop.join() for nut in self.nut.values()))
        for nut in self.nut.values():
            await nut.hop.put(None)
        await asyncio.gather(*tac)
