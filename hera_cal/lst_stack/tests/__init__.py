# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import pytest

pytestmark = pytest.mark.filterwarnings(
    "ignore:The uvw_array does not match the expected values given the antenna positions.",
    "ignore:.*Using known values for HERA",
)
