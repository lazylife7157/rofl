import configparser
import os
import shutil

from storage import Storage
from utils.logging import logger


class LolSettings:
    QUICKBINDS_KEYS = {key: f"evtCastSpell{i}smart" for i, key in enumerate("QWER", 1)}

    @classmethod
    async def update_quick_cast(cls, current_champion_key: int):
        current_champion_key = str(current_champion_key)
        logger.info(
            f"Current champion key: {current_champion_key} {type(current_champion_key)}"
        )
        st = Storage.instance()
        input_path = st.settings.general.input_path
        quick_cast = st.settings.quick_cast
        quick_binds = quick_cast.quick_binds

        default_qb = quick_binds[quick_cast.DEFAULT_KEY]
        champion_qb = quick_binds.get(current_champion_key, {})
        qb = {**default_qb, **champion_qb}

        config = configparser.ConfigParser()
        config.read(input_path)

        cls.backup()

        for key, use_quick_cast in qb.items():
            qkey = cls.QUICKBINDS_KEYS[key]
            value = "1" if use_quick_cast else "0"
            config["Quickbinds"][qkey] = value
            logger.info(f"Set Quickbinds[{qkey}]({key}) to {value}({use_quick_cast})")

        with open(input_path, "w") as f:
            config.write(f)

    @staticmethod
    def _backup(path, copy=False):
        if os.path.exists(path):
            if copy:
                shutil.copy(path, f"{path}.bk")
            else:
                shutil.move(path, f"{path}.bk")

    @staticmethod
    def _restore(path):
        if os.path.exists(f"{path}.bk"):
            shutil.move(f"{path}.bk", path)

    @classmethod
    def backup(cls):
        g = Storage.instance().settings.general

        cls._backup(g.persisted_settings_path)
        cls._backup(g.input_path, True)

    @classmethod
    def restore(cls):
        g = Storage.instance().settings.general

        cls._restore(g.persisted_settings_path)
        cls._restore(g.input_path)
