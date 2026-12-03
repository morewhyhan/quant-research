import asyncio, ccxt.async_support as ca, traceback
P="http://127.0.0.1:10810"
async def t(name, cfg):
    ex = ca.binance(cfg)
    try:
        m = await asyncio.wait_for(ex.load_markets(), 60)
        print("OK", name, len(m))
    except Exception as e:
        print("FAIL", name, type(e).__name__, str(e)[:150])
    finally:
        await ex.close()
async def main():
    await t("aiohttp_proxy", {"options":{"defaultType":"future"}, "aiohttp_proxy":P, "enableRateLimit":True})
    await t("trust_env", {"options":{"defaultType":"future"}, "aiohttp_trust_env":True, "enableRateLimit":True})
asyncio.run(main())
