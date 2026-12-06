# -*- coding: utf-8 -*-
#############################################################################
#
#    NKSoft Technologies Pvt. Ltd.
#
#    Copyright (C) 2024-TODAY NKSoft Technologies(<https://www.nksoft.com>)
#    Author: NKSoft Corporation(<https://www.nksoft.com>)
#
#    You can modify it under the terms of the GNU LESSER
#    GENERAL PUBLIC LICENSE (LGPL v3), Version 3.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU LESSER GENERAL PUBLIC LICENSE (LGPL v3) for more details.
#
#    You should have received a copy of the GNU LESSER GENERAL PUBLIC LICENSE
#    (LGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
#############################################################################
{
    "name": "NERP Backend Theme",
    "version": "18.0.1.0.1",
    "category": "Themes/Backend",
    "summary": "NERP Backend Theme is an attractive theme for backend",
    "description": """Minimalist and elegant backend theme for Odoo 18, 
     Backend Theme, Theme""",
    'author': 'NKSoft Corporation',
    'company': 'NKSoft Corporation',
    'maintainer': 'NKSoft Corporation',
    'website': "https://www.nksoft.com",
    "depends": ['web', 'mail', 'base'],
    "data": [
        'security/ir.model.access.csv',
        'views/icons_views.xml',
        'views/layout_templates.xml',
        'views/theme_data_views.xml',
        'views/assets_views.xml',
        'data/theme_data.xml',
    ],
    'assets': {
        'web.assets_backend': {
            '/nerp_backend_theme/static/src/scss/theme.scss',
            '/nerp_backend_theme/static/src/xml/systray_templates.xml',
            '/nerp_backend_theme/static/src/xml/top_bar_templates.xml',
            '/nerp_backend_theme/static/src/js/systray.js',
            '/nerp_backend_theme/static/src/js/chrome/sidebar_menu.js',
        },
        'web.assets_frontend': {
            '/nerp_backend_theme/static/src/scss/login.scss',
            '/nerp_backend_theme/static/src/scss/login.scss',
        },
    },
    'images': [
        'static/description/banner.jpg',
        'static/description/theme_screenshot.jpg',
    ],
    'license': 'LGPL-3',
    'pre_init_hook': 'test_pre_init_hook',
    'post_init_hook': 'test_post_init_hook',
    'installable': True,
    'auto_install': False,
    'application': False
}
