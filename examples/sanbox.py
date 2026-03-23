from pathlib import Path
from datetime import datetime

from demosat_dexter.demosat_dexter import DemosatDexter
from demosat_dante.demosat_dante import DemosatDante
from tts_data_utils.multimission.eha import EhaContainer
from demosat_data_utils.evr import EvrContainer
from tts_data_utils.multimission.expected_lad import ExpectedLadContainer
from tts_papertrail.base import Report, TextEntry, PowerTableEntry, SummaryTable, RichText

csv_path = Path(__file__).parent / 'inputs/simulated_eha.csv'
eha_data = EhaContainer(csv_path=csv_path, cast_fields=True)
csv_path = Path(__file__).parent / 'inputs/simulated_evrs.csv'
evr_data = EvrContainer(csv_path=csv_path, cast_fields=True)
csv_path = Path(__file__).parent / 'inputs/eha_autodispositions.csv'
expected_lad = ExpectedLadContainer(csv_path=csv_path, cast_fields=True)

dante = DemosatDante(
    chanvals=eha_data, 
    expected_lad=expected_lad,
    evrs=evr_data
)
dante.derive_all()  # This populates the expected_lad with actual values from eha_data

pdb.set_trace()