import pytest
from unittest.mock import MagicMock, patch
from demosat_dante.demosat_dante import DemosatDante
from tts_data_utils.multimission.eha import EhaContainer
from tts_data_utils.multimission.evr import EvrContainer
from tts_data_utils.multimission.expected_lad import ExpectedLadContainer
from demosat_dante.derivers.eha import DemoSatLadChanvalDeriver

class TestDemosatDante:
    @patch('demosat_dante.demosat_dante.Dante.__init__')
    def test_init(self, mock_super_init):
        """
        Test the __init__ method of DemosatDante.
        Verifies that:
        1. The superclass (Dante) __init__ is called.
        2. Data containers (EhaContainer, ExpectedLadContainer) are initialized.
        3. The deriver (LadChanvalDeriver) is initialized.
        """
        # Arrange
        chanvals_mock = MagicMock()
        expected_lad_mock = MagicMock()
        sys_query_mock = MagicMock()

        # Act
        # We mock init_data and init_deriver which are inherited from Dante
        with patch('demosat_dante.demosat_dante.DemosatDante.init_data') as mock_init_data, \
             patch('demosat_dante.demosat_dante.DemosatDante.init_deriver') as mock_init_deriver:
            
            dante_instance = DemosatDante(
                sys_query=sys_query_mock,
                chanvals=chanvals_mock,
                expected_lad=expected_lad_mock
            )

            # Assert
            # 1. Verify super init
            mock_super_init.assert_called_once()

            # 2. Verify init_data calls
            # We expect three calls to init_data
            assert mock_init_data.call_count == 3
            # Check for EhaContainer initialization
            mock_init_data.assert_any_call(EhaContainer, chanvals_mock)
            
            # Check for ExpectedLadContainer initialization
            mock_init_data.assert_any_call(ExpectedLadContainer, expected_lad_mock)
            
            # Check for EvrContainer initialization
            mock_init_data.assert_any_call(EvrContainer, None)

            # 3. Verify init_deriver calls
            assert mock_init_deriver.call_count == 3
            # Check for DemoSatLadChanvalDeriver initialization
            mock_init_deriver.assert_any_call(DemoSatLadChanvalDeriver)
            # Import the other derivers here to avoid circular imports
            from demosat_dante.derivers.evr import DemoSatEvrGapDeriver
            from demosat_dante.derivers.alarms import DemoSatAlarmRecordDeriver
            # Check for DemoSatEvrGapDeriver initialization
            mock_init_deriver.assert_any_call(DemoSatEvrGapDeriver)
            # Check for DemoSatAlarmRecordDeriver initialization
            mock_init_deriver.assert_any_call(DemoSatAlarmRecordDeriver)
