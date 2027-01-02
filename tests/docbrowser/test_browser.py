# This file is part of the Frescobaldi project, http://www.frescobaldi.org/
#
# Copyright (c) 2008 - 2014 by Wilbert Berendsen
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation; either version 2
# of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA
# See http://www.gnu.org/licenses/ for more information.


import pytest

from PyQt6.QtWidgets import QMainWindow

from frescobaldi.docbrowser import HelpBrowser
from frescobaldi.docbrowser.browser import Browser


@pytest.fixture
def browser(qtbot):
    """Set up Browser."""
    main_window = QMainWindow()
    help_browser = HelpBrowser(main_window)
    widget = Browser(help_browser)
    widget.show()
    yield widget
    widget.webview.stop()
    widget.close()
    help_browser.close()
    main_window.close()


def test_browser(browser):
    """Run web browser."""
    browser.showInitialPage()
    assert browser


if __name__ == "__main__":
    pytest.main()
