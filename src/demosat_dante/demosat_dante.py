from pathlib import Path

from tts_dante.core.dante import Dante
from demosat_dante.derivers.eha import DemoSatLadChanvalDeriver
from demosat_dante.derivers.evr import DemoSatEvrGapDeriver
from demosat_dante.derivers.alarms import DemoSatAlarmRecordDeriver

from tts_data_utils.multimission.expected_lad import ExpectedLadContainer
from tts_data_utils.multimission.eha import EhaContainer
from tts_data_utils.multimission.evr import EvrContainer

class DemosatDante(Dante):
    def __init__(self, sys_query=None, chanvals=None, expected_lad=None, evrs=None):
        super().__init__()
        self.init_data(EhaContainer, chanvals)
        self.init_data(ExpectedLadContainer, expected_lad, "expected eha lad")
        self.init_data(EvrContainer, evrs)
        self.init_deriver(DemoSatLadChanvalDeriver)
        self.init_deriver(DemoSatEvrGapDeriver)
        self.init_deriver(DemoSatAlarmRecordDeriver)
