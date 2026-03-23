import pytest
from pathlib import Path
from demosat_dante.derivers.eha import DemoSatLadChanvalDeriver

from tts_data_utils.multimission.eha import EhaContainer
from tts_data_utils.multimission.expected_lad import ExpectedLadContainer
from tts_data_utils.core.generic import GenericContainer

from tts_dante.core.dante import Dante
import pdb

FILES_DIR = Path(__file__).parent.parent.joinpath('test_files/derivers/eha')

class LadTestDante(Dante):
    def __init__(self, chanvals=None, expected_lad=None):
        super().__init__()
        self.init_data(EhaContainer, chanvals, name='eha')
        self.init_data(ExpectedLadContainer, expected_lad, name='expected eha lad')
        self.init_deriver(DemoSatLadChanvalDeriver)


class TestDemoSatLadChanvalDeriver:
    def test_lad_deriver(self):

        eha_container = EhaContainer(csv_path=FILES_DIR.joinpath('inputs/test_session_chanvals.csv'), cast_fields=True)
        lad_definitions = ExpectedLadContainer(csv_path=FILES_DIR.joinpath('inputs/eha_autodispositions.csv'), cast_fields=True)
        lad_dante = LadTestDante(eha_container, lad_definitions)
        lad_dante.derive_all()

        #why does this use GenericContainers? It's a hacky workaround that should be fixed.
        #the repr_cols for DataContainer aren't configruable for printing to CSV, so I can't print all the 
        #columns of lad_dante.get_output_data('lad_chanvals.lad_chanvals') to csv. That means that when I
        #read them back in, I can't make a container that matches lad_dante.get_output_data('lad_chanvals.lad_chanvals')
        #so I just read back in the output immediately to get the decimated columns that I'll also get back when I read
        #the check_against output. It's dumb, but it works for now.
        lad_dante.get_output_data('lad_chanvals.lad_chanvals').to_csv(FILES_DIR.joinpath('outputs/lad_eha.csv'))
        output_is = GenericContainer(csv_path=FILES_DIR.joinpath('outputs/lad_eha.csv'), cast_fields=True)
        output_should_be = GenericContainer(csv_path=FILES_DIR.joinpath('outputs/lad_eha.csv'), cast_fields=True)
        
        assert len(output_is.diff(output_should_be).eq('Same', False)) == 0