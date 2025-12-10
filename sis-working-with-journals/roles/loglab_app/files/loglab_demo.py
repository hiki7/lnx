#!/usr/bin/env python3
import logging
import sys
import time

APP = "loglab-demo"

def main():
    logger = logging.getLogger(APP)
    logger.setLevel(logging.INFO)

    sh = logging.StreamHandler(sys.stdout)
    sh.setLevel(logging.INFO)
    sh.setFormatter(logging.Formatter("%(asctime)s %(name)s %(levelname)s: %(message)s"))
    logger.addHandler(sh)

    i = 0
    while True:
        i += 1
        logger.info("Heartbeat %d", i)
        if i % 5 == 0:
            logger.warning("Synthetic warning at %d", i)
        if i % 11 == 0:
            logger.error("Synthetic error at %d", i)
        time.sleep(2)

if __name__ == "__main__":
    main()
