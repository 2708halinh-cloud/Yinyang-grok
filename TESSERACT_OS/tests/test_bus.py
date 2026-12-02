import asyncio
import tempfile
import unittest
from pathlib import Path

from TESSERACT_OS.audit.receipt_ledger import So
from TESSERACT_OS.policy_enforcement.policy_engine import nap
from TESSERACT_OS.runtime_gateway.bus import Mang

GOC = Path(__file__).resolve().parents[1] / "runtime" / "config" / "policy.json"


class Bus(unittest.TestCase):
    def test_hai_nut_khong_cho_nhau(self) -> None:
        async def chay() -> None:
            mang = Mang(nap(GOC))
            mang.them("a")
            mang.them("b")
            tac = [asyncio.create_task(nut.chay()) for nut in mang.nut.values()]
            ma_a = await mang.phat("a", {"nd": "mot"})
            ma_b = await mang.phat("b", {"nd": "hai", "bo_qua": True})
            self.assertEqual(len(ma_a), 8)
            self.assertNotIsInstance(ma_a, dict)
            await asyncio.gather(*(nut.hop.join() for nut in mang.nut.values()))
            for nut in mang.nut.values():
                await nut.hop.put(None)
            await asyncio.gather(*tac)
            self.assertEqual(mang.nut["a"].ket[0]["nd"], "mot")
            self.assertIsNone(mang.nut["b"].ket[0]["nd"])
            self.assertNotEqual(mang.nut["a"].so, mang.nut["b"].so)
            self.assertNotIn(ma_b, [muc.get("ma") for muc in mang.nut["a"].ket])

        asyncio.run(chay())

    def test_so_song_lai(self) -> None:
        async def chay() -> None:
            mang = Mang(nap(GOC))
            mang.them("a")
            await mang.het()
            await mang.phat("a", {"nd": "giu"})
            await mang.het()
            with tempfile.TemporaryDirectory() as thu:
                duong = Path(thu) / "a.json"
                mang.nut["a"].so.luu(duong)
                lai = So.nap(duong)
            self.assertEqual(lai.dong, mang.nut["a"].so.dong)
            self.assertTrue(any(muc["hanh"] == "PASS" for muc in lai.dong))

        asyncio.run(chay())


if __name__ == "__main__":
    unittest.main()
