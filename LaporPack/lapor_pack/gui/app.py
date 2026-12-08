"""Jendela utama LAPOR PACK."""
import flet as ft

from .halaman_petugas import HalamanDaftar, HalamanDetail, HalamanLogin
from .halaman_warga import HalamanBuat, HalamanLacak
from .komponen import LATAR, NAVY, bar_atas, seluler, sidebar

MENU_WARGA = [("buat", ft.Icons.EDIT_NOTE, "Buat Pengaduan"), ("lacak", ft.Icons.SEARCH, "Lacak Pengaduan")]
BAWAH_WARGA = [("login", ft.Icons.ADMIN_PANEL_SETTINGS_OUTLINED, "Login Petugas")]
MENU_PETUGAS = [("pengaduan", ft.Icons.ASSIGNMENT_OUTLINED, "Pengaduan")]
BAWAH_PETUGAS = [("logout", ft.Icons.LOGOUT, "Logout")]


class AplikasiLaporPack:
    def __init__(self, page: ft.Page, controller, daftarPetugas, folderFoto: str):
        self.page, self.controller, self.folderFoto = page, controller, folderFoto
        self.daftarPetugas = daftarPetugas           # akun yang boleh login
        self.petugas = None                          # petugas yang sedang login
        self.layar, self.menu = "warga", "buat"      # layar: warga | login | petugas
        self.detailKode = None
        page.title = "LAPOR PACK - Pengaduan Fasilitas Umum"
        page.bgcolor, page.padding, page.spacing = LATAR, 0, 0
        page.theme_mode = ft.ThemeMode.LIGHT
        page.theme = ft.Theme(color_scheme_seed=NAVY, font_family="Segoe UI")
        if not seluler(page):                        # ukuran jendela hanya berlaku di desktop
            page.window.min_width, page.window.min_height = 980, 680
            page.window.width, page.window.height = 1180, 780
        self.buat, self.lacak = HalamanBuat(self), HalamanLacak(self)
        self.login = HalamanLogin(self)
        self.pengaduan, self.detail = HalamanDaftar(self), HalamanDetail(self)
        self.render()

    # ---- navigasi ----
    def pilih(self, kunci: str):
        if kunci == "login":
            self.layar = "login"
        elif kunci in ("beranda", "logout"):
            self.petugas, self.layar, self.menu = None, "warga", "buat"
        else:
            self.menu = kunci
        self.detailKode = None
        self.render()

    def buka(self, kode: str):
        self.detail.kode = kode
        self.detailKode = kode
        self.render()

    def render(self):
        if self.layar == "login":
            self.login.refresh()
            isi = self.login.view
        else:
            if self.layar == "warga":
                halaman = {"buat": self.buat, "lacak": self.lacak}.get(self.menu, self.buat)
                menu, bawah = MENU_WARGA, BAWAH_WARGA
            else:
                halaman = self.detail if self.detailKode else self.pengaduan
                menu, bawah = MENU_PETUGAS, BAWAH_PETUGAS
            if hasattr(halaman, "refresh"):
                halaman.refresh()
            if seluler(self.page):
                isi = ft.Column([bar_atas(menu, self.menu, self.pilih, bawah),
                                 ft.Container(halaman.view, expand=True,
                                              padding=ft.Padding.symmetric(horizontal=14, vertical=14))],
                                expand=True, spacing=0)
            else:
                isi = ft.Row([sidebar(menu, self.menu, self.pilih, bawah),
                              ft.Container(halaman.view, expand=True,
                                           padding=ft.Padding.symmetric(horizontal=34, vertical=26))],
                             expand=True, spacing=0)
        self.page.controls.clear()
        kontainer = ft.Container(isi, expand=True)
        self.page.add(ft.SafeArea(kontainer, expand=True) if seluler(self.page) else kontainer)
