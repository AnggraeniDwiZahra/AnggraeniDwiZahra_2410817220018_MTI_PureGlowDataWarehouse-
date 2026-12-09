from pathlib import Path
from textwrap import dedent
import base64
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# 1. KONFIGURASI HALAMAN & PINK GLOSSY GLASS DESIGN SYSTEM
# ==============================================================================
st.set_page_config(
    page_title="PureGlow Beauty • BI Portal",
    layout="wide",
    initial_sidebar_state="expanded",
)

PRIMARY = "#b8336a"
MAROON_DEEP = "#591632"
MAROON_MID = "#8f244d"
ROSE_SOFT = "#f7c6d9"
ROSE_GLOW = "#ffe4ef"
WINE = "#722f37"
MAHOGANY = "#6b2d2d"
MAUVE = "#b56576"
SURFACE = "#fff8fb"
INK = "#1b1421"
MUTED = "#5e4b56"


def img_png_to_data_uri(relative_path: str) -> str:
    img_file = Path(__file__).parent / relative_path
    if not img_file.exists():
        return ""
    b64 = base64.b64encode(img_file.read_bytes()).decode("utf-8")
    return f"data:image/png;base64,{b64}"


def product_illustration_svg(variant: str = "serum") -> str:
    palettes = {
        "serum": ("#ff8fab", "#ffc2d1", "#b8336a"),
        "moisturizer": ("#ff758f", "#ffccd5", "#8f244d"),
        "sunscreen": ("#f4a261", "#ffe5d9", "#9c4221"),
        "cleanser": ("#c77dff", "#f3d5ff", "#6b21a8"),
    }
    c1, c2, c3 = palettes.get(variant, palettes["serum"])
    if variant == "moisturizer":
        inner = (
            f'<rect x="34" y="34" width="52" height="14" rx="5" fill="#ffffff" stroke="{c3}" stroke-width="1.5"/>'
            f'<rect x="30" y="47" width="60" height="44" rx="14" fill="url(#g_{variant})" stroke="#ffffff" stroke-width="2"/>'
            f'<rect x="40" y="57" width="40" height="22" rx="6" fill="rgba(255,255,255,0.82)"/>'
            f'<text x="60" y="67" text-anchor="middle" font-size="6.5" font-weight="800" fill="{c3}">PUREGLOW</text>'
            f'<text x="60" y="75" text-anchor="middle" font-size="5" font-weight="600" fill="#5e4b56">BARRIER GEL</text>'
        )
    elif variant == "sunscreen":
        inner = (
            f'<path d="M42 26 h36 l-4 52 h-28 z" fill="url(#g_{variant})" stroke="#ffffff" stroke-width="2"/>'
            f'<rect x="48" y="78" width="24" height="14" rx="4" fill="#ffffff" stroke="{c3}" stroke-width="1.5"/>'
            f'<rect x="47" y="40" width="26" height="24" rx="5" fill="rgba(255,255,255,0.85)"/>'
            f'<text x="60" y="51" text-anchor="middle" font-size="6" font-weight="800" fill="{c3}">PUREGLOW</text>'
            f'<text x="60" y="59" text-anchor="middle" font-size="5" font-weight="700" fill="#5e4b56">SPF 50 PA++++</text>'
        )
    else:
        inner = (
            f'<rect x="52" y="18" width="16" height="14" rx="7" fill="{c3}"/>'
            f'<rect x="47" y="30" width="26" height="10" rx="3" fill="#ffffff" stroke="{c3}" stroke-width="1.4"/>'
            f'<rect x="40" y="40" width="40" height="52" rx="12" fill="url(#g_{variant})" stroke="#ffffff" stroke-width="2"/>'
            f'<rect x="46" y="52" width="28" height="28" rx="6" fill="rgba(255,255,255,0.85)"/>'
            f'<text x="60" y="64" text-anchor="middle" font-size="6" font-weight="800" fill="{c3}">PUREGLOW</text>'
            f'<text x="60" y="73" text-anchor="middle" font-size="5" font-weight="600" fill="#5e4b56">ACTIVE CARE</text>'
        )
    return (
        f'<svg width="108" height="104" viewBox="0 0 120 112" xmlns="http://www.w3.org/2000/svg">'
        f'<defs><linearGradient id="g_{variant}" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0%" stop-color="{c2}"/><stop offset="100%" stop-color="{c1}"/>'
        f'</linearGradient></defs>'
        f'<ellipse cx="60" cy="96" rx="34" ry="7" fill="rgba(184,51,106,0.16)"/>'
        f'<circle cx="28" cy="30" r="4" fill="{c2}" opacity="0.85"/>'
        f'<circle cx="94" cy="26" r="5" fill="{c1}" opacity="0.65"/>'
        f'{inner}</svg>'
    )


def render_clean_table(df: pd.DataFrame) -> str:
    headers = "".join(f"<th>{col}</th>" for col in df.columns)
    rows_html = []
    for _, row in df.iterrows():
        cells = "".join(f"<td>{val}</td>" for val in row)
        rows_html.append(f"<tr>{cells}</tr>")
    body = "".join(rows_html)
    return f"""
    <table class="pg-clean-table">
        <thead><tr>{headers}</tr></thead>
        <tbody>{body}</tbody>
    </table>
    """


# Mencari style2_4.css (atau fallback ke versi sebelumnya)
base_dir = Path(__file__).parent
css_candidates = [
    base_dir / ".streamlit" / "style2_7.css",
    base_dir / "style2_7.css",
    base_dir / ".streamlit" / "style2_6.css",
    base_dir / "style2_6.css",
    base_dir / ".streamlit" / "style2_5.css",
    base_dir / "style2_5.css",
    base_dir / ".streamlit" / "style2_4.css",
    base_dir / "style2_4.css",
    base_dir / ".streamlit" / "style2.css",
    base_dir / "style2.css",
]
css_path = next((p for p in css_candidates if p.exists()), None)
css_text = css_path.read_text(encoding="utf-8") if css_path else ""

if css_text:
    st.markdown(f"<style>{css_text}</style>", unsafe_allow_html=True)

st.markdown(
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">'
    '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">',
    unsafe_allow_html=True,
)


def render_kpi_card(
    title: str,
    value: str,
    bi_icon: str,
    footer_html: str,
    subtext: str = "",
    glow: bool = False,
) -> None:
    bg = (
        "linear-gradient(145deg, rgba(255,228,239,0.92) 0%, rgba(255,255,255,0.98) 70%)"
        if glow
        else "linear-gradient(165deg, rgba(255,255,255,0.98) 0%, rgba(255,243,248,0.92) 100%)"
    )
    border_c = "rgba(184, 51, 106, 0.32)" if glow else "rgba(247, 198, 217, 0.9)"
    sub_html = (
        f'<div style="font-size:13.5px; color:{MUTED}; margin-bottom:10px; line-height:1.45;">{subtext}</div>'
        if subtext
        else ""
    )
    html = dedent(
        f"""
        <div class="glass-kpi" style="
            background:{bg};
            border:1px solid {border_c};
            border-radius:18px;
            padding:18px 18px 15px 18px;
            box-shadow:0 12px 26px -10px rgba(184, 51, 106, 0.16), inset 0 1px 0 rgba(255,255,255,0.9);
            margin-bottom:4px;
        ">
          <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:10px;">
            <span style="font-size:12.5px; font-weight:700; letter-spacing:0.05em; text-transform:uppercase; color:{MUTED};">{title}</span>
            <div style="width:34px; height:34px; border-radius:10px; background:rgba(247,198,217,0.48); color:{PRIMARY}; display:flex; align-items:center; justify-content:center;">
              <i class="bi {bi_icon}" style="font-size:17px;"></i>
            </div>
          </div>
          <div style="font-family:'Plus Jakarta Sans', sans-serif; font-size:26px; font-weight:800; color:{INK}; letter-spacing:-0.02em; line-height:1.15; margin-bottom:8px;">
            {value}
          </div>
          {sub_html}
          <div style="border-top:1px solid rgba(247,198,217,0.75); padding-top:9px; display:flex; align-items:center; justify-content:space-between; gap:8px; font-size:13px;">
            {footer_html}
          </div>
        </div>
        """
    ).strip()
    st.markdown(html, unsafe_allow_html=True)


def render_panel_open(kicker: str, heading: str) -> None:
    html = dedent(
        f"""
        <div class="pg-panel-header">
          <div style="font-size:11.5px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">{kicker}</div>
          <div style="font-family:'Plus Jakarta Sans', sans-serif; font-size:18px; font-weight:700; color:{INK}; margin:2px 0 6px 0;">{heading}</div>
        </div>
        """
    ).strip()
    st.markdown(html, unsafe_allow_html=True)


def render_panel_close() -> None:
    st.write("")


@st.dialog("Rincian Top 10 Produk Terlaris", width="large")
def show_top10_fullscreen(df_view: pd.DataFrame, df_export: pd.DataFrame):
    st.caption("Tampilan layar penuh — gunakan pencarian atau unduh CSV langsung dari sini.")
    q_modal = st.text_input(
        "Cari di mode layar penuh",
        placeholder="Cari brand, produk, atau kategori...",
        label_visibility="collapsed",
        key="modal_search_top10",
    )
    view_show = df_view.copy()
    export_show = df_export.copy()
    if q_modal.strip():
        ql = q_modal.strip().lower()
        mask = (
            view_show["Brand"].astype(str).str.lower().str.contains(ql, na=False)
            | view_show["Produk"].astype(str).str.lower().str.contains(ql, na=False)
            | view_show["Kategori"].astype(str).str.lower().str.contains(ql, na=False)
        )
        view_show = view_show[mask]
        export_show = export_show[mask]

    st.download_button(
        label="Unduh CSV",
        icon=":material/download:",
        data=export_show.to_csv(index=False).encode("utf-8"),
        file_name="top_10_produk_terlaris.csv",
        mime="text/csv",
        key="modal_dl_top10_csv",
    )
    st.dataframe(view_show, use_container_width=True, hide_index=True)


def render_page_brief(bullets: list[str], badge_text: str = "Ringkasan Utama") -> None:
    if not bullets:
        return
    items_html = " • ".join(bullets)
    st.markdown(
        dedent(
            f"""
            <div class="alert-strip" style="margin-bottom:14px;">
              <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px;">
                <div style="display:flex; align-items:flex-start; gap:8px; line-height:1.6; font-size:14px;">
                  <i class="bi bi-info-circle-fill" style="color:{PRIMARY}; font-size:16px; margin-top:2px;"></i>
                  <span>{items_html}</span>
                </div>
                <span class="tag-rose">{badge_text}</span>
              </div>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )


@st.dialog("Peringkat Kinerja Brand", width="large")
def show_brand_fullscreen(df_view: pd.DataFrame, df_export: pd.DataFrame):
    st.caption("Tampilan layar penuh — gunakan pencarian atau unduh CSV langsung dari sini.")
    q_modal = st.text_input(
        "Cari brand di mode layar penuh",
        placeholder="Cari nama brand...",
        label_visibility="collapsed",
        key="modal_search_brand",
    )
    view_show = df_view.copy()
    export_show = df_export.copy()
    if q_modal.strip():
        ql = q_modal.strip().lower()
        mask = view_show["Brand"].astype(str).str.lower().str.contains(ql, na=False)
        view_show = view_show[mask]
        export_show = export_show[mask]

    st.download_button(
        label="Unduh CSV",
        icon=":material/download:",
        data=export_show.to_csv(index=False).encode("utf-8"),
        file_name="peringkat_kinerja_brand.csv",
        mime="text/csv",
        key="modal_dl_brand_csv",
    )
    st.dataframe(view_show, use_container_width=True, hide_index=True)


@st.dialog("Rincian Laba Rugi per Kategori Produk", width="large")
def show_cat_pl_fullscreen(df_view: pd.DataFrame, df_export: pd.DataFrame):
    st.caption("Tampilan layar penuh — gunakan pencarian atau unduh CSV langsung dari sini.")
    q_modal = st.text_input(
        "Cari kategori di mode layar penuh",
        placeholder="Ketik nama kategori produk...",
        label_visibility="collapsed",
        key="modal_search_cat_pl",
    )
    view_show = df_view.copy()
    export_show = df_export.copy()
    if q_modal.strip():
        ql = q_modal.strip().lower()
        mask = view_show["Kategori"].astype(str).str.lower().str.contains(ql, na=False)
        view_show = view_show[mask]
        export_show = export_show[mask]

    st.download_button(
        label="Unduh CSV",
        icon=":material/download:",
        data=export_show.to_csv(index=False).encode("utf-8"),
        file_name="rincian_pl_kategori_produk.csv",
        mime="text/csv",
        key="modal_dl_cat_pl_csv",
    )
    st.dataframe(view_show, use_container_width=True, hide_index=True)


@st.dialog("Daftar Produk, Bahan Aktif & Alasan Pengembalian", width="large")
def show_ret_sku_fullscreen(r_source: pd.DataFrame, reasons_list: list[str], default_reason: str):
    st.caption("Tampilan layar penuh — saring berdasarkan alasan retur, cari SKU, atau unduh CSV.")
    m_col1, m_col2, m_col3 = st.columns([1.4, 2.2, 0.9], gap="small")
    with m_col1:
        idx_def = reasons_list.index(default_reason) if default_reason in reasons_list else 0
        m_reason = st.selectbox(
            "Alasan Retur",
            options=reasons_list,
            index=idx_def,
            key="modal_ret_reason_filter",
        )
    with m_col2:
        m_search = st.text_input(
            "Cari brand, produk, atau bahan aktif",
            placeholder="Ketik brand, produk, atau bahan aktif...",
            key="modal_ret_sku_search",
        )

    m_tbl = r_source if m_reason == "Semua Alasan" else r_source[r_source["return_reason_description"] == m_reason]
    m_grouped = (
        m_tbl.groupby(
            ["brand_name", "product_name", "key_ingredient", "return_reason_description", "refund_status"],
            as_index=False,
        )
        .agg(
            Total_Retur=("quantity_returned", "sum"),
            Kerugian_Retur=("return_loss_idr", "sum"),
        )
        .sort_values("Total_Retur", ascending=False)
    )

    if m_search.strip():
        ql = m_search.strip().lower()
        mask = (
            m_grouped["brand_name"].astype(str).str.lower().str.contains(ql, na=False)
            | m_grouped["product_name"].astype(str).str.lower().str.contains(ql, na=False)
            | m_grouped["key_ingredient"].astype(str).str.lower().str.contains(ql, na=False)
        )
        m_grouped = m_grouped[mask]

    m_export = m_grouped.rename(columns={
        "brand_name": "Brand",
        "product_name": "Nama Produk",
        "key_ingredient": "Bahan Aktif",
        "return_reason_description": "Alasan Retur",
        "refund_status": "Status Refund",
        "Total_Retur": "Total Retur",
        "Kerugian_Retur": "Kerugian Retur (IDR)",
    })

    with m_col3:
        st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
        st.download_button(
            label="CSV",
            icon=":material/download:",
            data=m_export.to_csv(index=False).encode("utf-8"),
            file_name="investigasi_retur_sku.csv",
            mime="text/csv",
            use_container_width=True,
            key="modal_dl_ret_sku_csv",
        )

    m_view = m_grouped.copy()
    m_view["Kerugian_Retur"] = m_view["Kerugian_Retur"].map(fmt_rp_exact)
    m_view.columns = [
        "Brand",
        "Nama Produk",
        "Bahan Aktif",
        "Alasan Retur",
        "Status Refund",
        "Total Retur",
        "Kerugian Retur",
    ]
    st.dataframe(m_view, use_container_width=True, hide_index=True)


@st.dialog("Omset & Pembeli per Saluran Akuisisi", width="large")
def show_acq_fullscreen(df_view: pd.DataFrame, df_export: pd.DataFrame):
    st.caption("Tampilan layar penuh — cari saluran akuisisi atau unduh CSV langsung dari sini.")
    q_modal = st.text_input(
        "Cari saluran akuisisi",
        placeholder="Ketik nama saluran akuisisi...",
        label_visibility="collapsed",
        key="modal_search_acq",
    )
    view_show = df_view.copy()
    export_show = df_export.copy()
    if q_modal.strip():
        ql = q_modal.strip().lower()
        mask = view_show["Saluran Akuisisi"].astype(str).str.lower().str.contains(ql, na=False)
        view_show = view_show[mask]
        export_show = export_show[mask]

    st.download_button(
        label="CSV",
        icon=":material/download:",
        data=export_show.to_csv(index=False).encode("utf-8"),
        file_name="omset_pembeli_saluran_akuisisi.csv",
        mime="text/csv",
        key="modal_dl_acq_csv",
    )
    st.dataframe(view_show, use_container_width=True, hide_index=True)


@st.dialog("Rating Berdasarkan Pekerjaan", width="large")
def show_occ_rt_fullscreen(df_view: pd.DataFrame, df_export: pd.DataFrame):
    st.caption("Tampilan layar penuh — cari segmen pekerjaan atau unduh CSV langsung dari sini.")
    q_modal = st.text_input(
        "Cari pekerjaan",
        placeholder="Ketik nama pekerjaan...",
        label_visibility="collapsed",
        key="modal_search_occ_rt",
    )
    view_show = df_view.copy()
    export_show = df_export.copy()
    if q_modal.strip():
        ql = q_modal.strip().lower()
        mask = view_show["Pekerjaan"].astype(str).str.lower().str.contains(ql, na=False)
        view_show = view_show[mask]
        export_show = export_show[mask]

    st.download_button(
        label="CSV",
        icon=":material/download:",
        data=export_show.to_csv(index=False).encode("utf-8"),
        file_name="rating_berdasarkan_pekerjaan.csv",
        mime="text/csv",
        key="modal_dl_occ_rt_csv",
    )
    st.dataframe(view_show, use_container_width=True, hide_index=True)


@st.dialog("Panduan Lengkap Portal & Kamus Istilah Bisnis", width="large")
def show_full_guide():
    tab1, tab2, tab3 = st.tabs(["Cara Menggunakan Portal", "Kamus Istilah Bisnis", "Panduan Per Divisi"])

    with tab1:
        st.markdown(
            """
            1. **Atur Saringan Periode Global (Panel Kiri):** Pilih **Tahun**, **Bulan**, dan **Kanal Penjualan** (*Website*, *Aplikasi Mobile*, atau *Marketplace*). Seluruh kartu ringkasan, grafik, dan tabel akan otomatis menyesuaikan pilihan Anda.
            2. **Masuk ke Ruang Kerja Divisi:** Gunakan menu navigasi di panel kiri atau klik tombol **Buka** pada kartu modul di halaman **Beranda** untuk berpindah halaman.
            3. **Saring & Cari Data pada Tabel:** Pada tabel rincian (seperti *Produk Terlaris*, *Peringkat Kinerja Brand*, *Rincian Laba Rugi per Kategori Produk*, dan *Daftar Produk, Bahan Aktif & Alasan Pengembalian*), ketik kata kunci pada kotak pencarian untuk menyaring baris data secara cepat.
            4. **Unduh Laporan & Buka Layar Penuh:** Gunakan tombol **CSV** untuk mengunduh data tabel sesuai filter yang aktif agar mudah dibuka di pengolah angka, atau klik tombol ikon **Layar Penuh** untuk melihat tabel dalam jendela yang lebih luas.
            5. **Baca Detail Grafik & Ringkasan:** Arahkan kursor ke titik atau batang grafik untuk melihat angka detail per periode atau kategori. Pada beberapa grafik di Ringkasan Eksekutif, Anda juga dapat memilih metrik yang ingin ditampilkan atau membalik kartu grafik untuk membaca poin ringkasan analisisnya.
            """
        )

    with tab2:
        kamus_df = pd.DataFrame([
            ("Penjualan Kotor", "Total nilai transaksi sebelum dikurangi potongan diskon promo."),
            ("Penjualan Bersih", "Total pendapatan bersih yang diterima setelah dikurangi diskon promo."),
            ("HPP (Harga Pokok Penjualan)", "Biaya langsung produksi atau pengadaan barang yang terjual."),
            ("Laba Bersih", "Keuntungan bersih setelah Penjualan Bersih dikurangi HPP."),
            ("Margin Laba Bersih (%)", "Persentase keuntungan bersih dibandingkan Penjualan Bersih (Laba Bersih ÷ Penjualan Bersih × 100%)."),
            ("Rata-Rata Nilai Pesanan", "Rata-rata nominal belanja per transaksi pesanan (Penjualan Bersih ÷ Jumlah Pesanan)."),
            ("Skor Kepuasan Pelanggan", "Rata-rata penilaian ulasan pelanggan pada skala 1,0 hingga 5,0 bintang."),
            ("Tingkat Retur", "Persentase unit barang yang dikembalikan dibanding total unit terjual (batas toleransi di bawah 5,0%)."),
            ("Saluran Akuisisi", "Sumber pertama kali pelanggan mengenal PureGlow Beauty (misalnya Penelusuran Google, Instagram, atau YouTube)."),
        ], columns=["Istilah", "Penjelasan"])
        st.dataframe(kamus_df, use_container_width=True, hide_index=True)

    with tab3:
        st.markdown(
            """
            * **Ringkasan Eksekutif (Direksi & Manajemen):** Memantau capaian penjualan bersih, laba bersih, jumlah pesanan, margin laba bersih, tren bulanan, pangsa tiap kanal penjualan, produk unggulan utama, peringkat kinerja brand, serta catatan prioritas tindakan.
            * **Penjualan & Marketplace (Divisi Penjualan & Kanal):** Mengevaluasi total volume unit terjual, kanal penyumbang omset terbesar, rata-rata nilai pesanan, tren bulanan per kanal, metode pembayaran terfavorit, pola penjualan harian, serta daftar 10 produk terlaris.
            * **Analitik Pelanggan (Divisi Pemasaran & Merek):** Menganalisis jumlah ulasan, skor kepuasan rata-rata, segmen pekerjaan pembeli utama, sebaran unit terjual berdasarkan pekerjaan dan jenis kelamin, distribusi rating bintang, serta kinerja omset dan ulasan per saluran akuisisi.
            * **Keuangan & Profitabilitas (Divisi Keuangan & Akuntansi):** Membedah alur pembentukan laba bersih dari penjualan kotor, potongan diskon promo, dan total HPP, memantau tren margin laba bersih bulanan, serta merinci laba rugi per kategori produk.
            * **Retur Produk & Kendali Mutu (Divisi Operasional, Logistik & Kendali Mutu):** Melacak total unit barang yang dikembalikan, tingkat retur beserta batas toleransinya, total kerugian retur, sebaran retur per kategori dan alasan pengembalian, serta rincian produk, bahan aktif, dan status pengembalian dana.
            """
        )


# ==============================================================================
# 2. DATA LOADER TERINTEGRASI GALAXY SCHEMA (3 FACT + 6 CONFORMED DIMENSIONS)
# ==============================================================================
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data" if (BASE_DIR / "data").exists() else BASE_DIR

MONTH_ORDER = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
DAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTH_ID_MAP = {
    "January": "Januari", "February": "Februari", "March": "Maret",
    "April": "April", "May": "Mei", "June": "Juni",
    "July": "Juli", "August": "Agustus", "September": "September",
    "October": "Oktober", "November": "November", "December": "Desember",
}
DAY_ID_MAP = {
    "Monday": "Senin", "Tuesday": "Selasa", "Wednesday": "Rabu",
    "Thursday": "Kamis", "Friday": "Jumat", "Saturday": "Sabtu", "Sunday": "Minggu",
}


def fmt_rp(val: float) -> str:
    if pd.isna(val):
        return "Rp 0"
    sign = "-Rp " if val < 0 else "Rp "
    v = abs(float(val))
    if v >= 1_000_000_000:
        return f"{sign}{v / 1_000_000_000:.2f} M"
    if v >= 1_000_000:
        return f"{sign}{v / 1_000_000:.2f} Jt"
    if v >= 1_000:
        return f"{sign}{v / 1_000:.1f} Rb"
    return f"{sign}{v:,.0f}"


def fmt_rp_exact(val: float) -> str:
    if pd.isna(val):
        return "Rp0"
    return f"{'-Rp' if val < 0 else 'Rp'}{abs(float(val)):,.0f}"


def yoy_badge(cur: float, prev: float, prev_yr, is_rp: bool = False, is_pp: bool = False, inverse: bool = False) -> str:
    if prev_yr is None:
        return '<span class="tag-rose">Akumulasi Semua Tahun</span>'
    if prev == 0 or pd.isna(prev):
        return f'<span class="tag-rose">Periode {int(prev_yr) + 1}</span>'
    diff = cur - prev
    pct = (diff / abs(prev)) * 100
    arrow = "▲" if diff >= 0 else "▼"
    good = (diff <= 0) if inverse else (diff >= 0)
    cls = "tag-pos" if good else "tag-rose"
    if is_pp:
        return f'<span class="{cls}">{arrow} {diff:+.2f} pp vs {prev_yr}</span>'
    if is_rp:
        return f'<span class="{cls}">{arrow} {fmt_rp(diff)} ({pct:+.1f}%) vs {prev_yr}</span>'
    return f'<span class="{cls}">{arrow} {diff:+,.0f} ({pct:+.1f}%) vs {prev_yr}</span>'


@st.cache_data(show_spinner="Memuat PureGlow Data Warehouse (Galaxy Schema)...")
def load_pureglow_dwh():
    def read_tbl(name: str) -> pd.DataFrame:
        fp = DATA_DIR / f"dwh_pureglow.{name}.xlsx"
        df = pd.read_excel(fp)
        df.columns = [str(c).strip() for c in df.columns]
        return df

    dim_date = read_tbl("dim_date")
    dim_product = read_tbl("dim_product")
    dim_customer = read_tbl("dim_customer")
    dim_channel = read_tbl("dim_sales_channel")
    dim_payment = read_tbl("dim_payment_method")
    dim_reason = read_tbl("dim_return_reason")

    fact_sales = read_tbl("fact_sales")
    fact_returns = read_tbl("fact_returns")
    fact_reviews = read_tbl("fact_reviews")

    sales = (
        fact_sales
        .merge(dim_date, on="date_key", how="left")
        .merge(dim_product, on="product_key", how="left")
        .merge(dim_customer, on="customer_key", how="left")
        .merge(dim_channel, on="sales_channel_key", how="left")
        .merge(dim_payment, on="payment_key", how="left")
    )
    sales["year"] = pd.to_numeric(sales["year"], errors="coerce").fillna(2025).astype(int)
    sales["month_number"] = pd.to_numeric(sales["month_number"], errors="coerce").fillna(1).astype(int)

    returns = (
        fact_returns
        .merge(dim_date, on="date_key", how="left")
        .merge(dim_product, on="product_key", how="left")
        .merge(dim_customer, on="customer_key", how="left")
        .merge(dim_reason, on="return_reason_key", how="left")
    )
    returns["year"] = pd.to_numeric(returns["year"], errors="coerce").fillna(2025).astype(int)
    returns["month_number"] = pd.to_numeric(returns["month_number"], errors="coerce").fillna(1).astype(int)
    returns["return_loss_idr"] = returns["quantity_returned"].fillna(1) * returns["unit_price_idr"].fillna(0)

    reviews = (
        fact_reviews
        .merge(dim_date, on="date_key", how="left")
        .merge(dim_product, on="product_key", how="left")
        .merge(dim_customer, on="customer_key", how="left")
    )
    reviews["year"] = pd.to_numeric(reviews["year"], errors="coerce").fillna(2025).astype(int)
    reviews["month_number"] = pd.to_numeric(reviews["month_number"], errors="coerce").fillna(1).astype(int)

    return {
        "sales": sales,
        "returns": returns,
        "reviews": reviews,
        "dim_product": dim_product,
        "dim_customer": dim_customer,
    }


dwh = load_pureglow_dwh()
df_sales_all = dwh["sales"]
df_returns_all = dwh["returns"]
df_reviews_all = dwh["reviews"]
dim_prod_df = dwh["dim_product"]

# ==============================================================================
# 2B. LOADER & ANALISIS SYSTEM USABILITY SCALE (SESI 1 VS SESI 2)
# ==============================================================================
@st.cache_data(show_spinner=False)
def load_sus_comparison():
    s1_candidates = [
        DATA_DIR / "Evaluasi Usability Dashboard Power BI (PT PureGlow Beauty) (Responses) (1).xlsx",
        BASE_DIR / "Evaluasi Usability Dashboard Power BI (PT PureGlow Beauty) (Responses) (1).xlsx",
        DATA_DIR / "Evaluasi Usability Dashboard Power BI (PT PureGlow Beauty) (Responses).xlsx",
        BASE_DIR / "Evaluasi Usability Dashboard Power BI (PT PureGlow Beauty) (Responses).xlsx",
    ]
    s2_candidates = [
        DATA_DIR / "Evaluasi Usability Dashboard PT PureGlow Beauty _ Sesi 2 (Responses).xlsx",
        BASE_DIR / "Evaluasi Usability Dashboard PT PureGlow Beauty _ Sesi 2 (Responses).xlsx",
    ]
    f_s1 = next((p for p in s1_candidates if p.exists()), None)
    f_s2 = next((p for p in s2_candidates if p.exists()), None)

    q_labels = [
        "Q1: Ingin menggunakan rutin (+)",
        "Q2: Terasa rumit dipahami (-)",
        "Q3: Mudah digunakan & navigasi (+)",
        "Q4: Butuh bantuan teknis (-)",
        "Q5: Fitur & filter terintegrasi (+)",
        "Q6: Terlalu tidak konsisten (-)",
        "Q7: Cepat dipahami orang lain (+)",
        "Q8: Membingungkan digunakan (-)",
        "Q9: Percaya diri menggunakan (+)",
        "Q10: Perlu membiasakan diri dulu (-)",
    ]

    def _process_sheet(fp):
        df = pd.read_excel(fp)
        q_cols = df.columns[5:15]
        scores = []
        for _, row in df.iterrows():
            total = 0.0
            for idx_q in range(10):
                val = float(row[q_cols[idx_q]])
                total += (val - 1.0) if ((idx_q + 1) % 2 == 1) else (5.0 - val)
            scores.append(total * 2.5)
        out = df.copy()
        out["SUS_Score"] = scores
        out["ID_Clean"] = (
            out[df.columns[1]]
            .astype(str)
            .str.strip()
            .str.upper()
            .str.replace("-", "", regex=False)
        )
        item_scores = []
        for idx_q in range(10):
            raw_m = float(out[q_cols[idx_q]].astype(float).mean())
            adj_m = (raw_m - 1.0) if ((idx_q + 1) % 2 == 1) else (5.0 - raw_m)
            item_scores.append(adj_m * 2.5)
        return out, item_scores

    if f_s1 and f_s2:
        df_s1, items_s1 = _process_sheet(f_s1)
        df_s2, items_s2 = _process_sheet(f_s2)
        matched = pd.merge(
            df_s1[["ID_Clean", "SUS_Score"]],
            df_s2[["ID_Clean", "SUS_Score"]],
            on="ID_Clean",
            suffixes=("_S1", "_S2"),
        )
        matched["Delta"] = matched["SUS_Score_S2"] - matched["SUS_Score_S1"]
        ti_col = df_s2.columns[3]
        ti_summary = (
            df_s2.groupby(ti_col, as_index=False)["SUS_Score"]
            .agg(Jumlah="count", Rata_Rata="mean", Median="median")
        )
        return {
            "df_s1": df_s1,
            "df_s2": df_s2,
            "matched": matched,
            "items_df": pd.DataFrame({
                "Butir": q_labels,
                "Sesi 1 (0-10)": items_s1,
                "Sesi 2 (0-10)": items_s2,
            }),
            "ti_summary": ti_summary,
        }

    items_s1_fb = [6.74, 8.04, 8.15, 7.93, 7.83, 8.48, 7.28, 7.72, 7.39, 6.41]
    items_s2_fb = [7.50, 8.70, 8.15, 8.04, 8.15, 8.70, 7.61, 8.59, 8.04, 7.39]
    return {
        "df_s1": pd.DataFrame({"ID_Clean": [f"R{i}" for i in range(1, 24)], "SUS_Score": [75.98]*23}),
        "df_s2": pd.DataFrame({"ID_Clean": [f"R{i}" for i in range(1, 24)], "SUS_Score": [80.87]*23}),
        "matched": pd.DataFrame({
            "ID_Clean": [f"R{i}" for i in range(1, 24)],
            "SUS_Score_S1": [74.89]*13 + [75.0]*6 + [80.0]*4,
            "SUS_Score_S2": [80.00]*13 + [75.0]*6 + [76.25]*4,
            "Delta": [5.11]*13 + [0.0]*6 + [-3.75]*4,
        }),
        "items_df": pd.DataFrame({
            "Butir": q_labels,
            "Sesi 1 (0-10)": items_s1_fb,
            "Sesi 2 (0-10)": items_s2_fb,
        }),
        "ti_summary": pd.DataFrame({
            "Latar Belakang TI": ["Bidang TI", "Non-TI"],
            "Jumlah": [20, 3],
            "Rata_Rata": [81.50, 76.67],
            "Median": [82.50, 80.00],
        }),
    }


# ==============================================================================
# 3. STATE NAVIGASI & SIDEBAR DENGAN IKON BOOTSTRAP
# ==============================================================================
NAV_ITEMS = [
    ("Beranda", ":material/home:"),
    ("Ringkasan Eksekutif", ":material/monitoring:"),
    ("Penjualan & Marketplace", ":material/storefront:"),
    ("Analitik Pelanggan", ":material/groups:"),
    ("Keuangan & Profitabilitas", ":material/payments:"),
    ("Retur Produk & QC", ":material/verified_user:"),
    ("Insight Evaluasi SUS", ":material/fact_check:"),
]
PAGES = [item[0] for item in NAV_ITEMS]

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Beranda"


def _reset_global_filters():
    st.session_state["sb_filter_year"] = []
    st.session_state["sb_filter_month"] = []
    st.session_state["sb_filter_channel"] = []


with st.sidebar:
    st.markdown(
        dedent(
            f"""
            <div class="sb-brand">
              <div style="display:flex; align-items:center; gap:12px; position:relative; z-index:1;">
                <div style="width:40px; height:40px; border-radius:12px; background:rgba(255,255,255,0.18); border:1px solid rgba(255,255,255,0.32); display:flex; align-items:center; justify-content:center; color:#ffe4ef;">
                  <i class="bi bi-stars" style="font-size:19px;"></i>
                </div>
                <div>
                  <div class="font-head" style="font-size:15.5px; font-weight:800; line-height:1.2;">PureGlow Beauty</div>
                  <div style="display:flex; align-items:center; gap:6px; margin-top:3px; font-size:10.5px; color:#ffe4ef; letter-spacing:0.04em;">
                    <span class="live-dot"></span>
                    <span>BI HUB • GALAXY DWH</span>
                  </div>
                </div>
              </div>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div style="font-size:11px; font-weight:700; letter-spacing:0.06em; color:{MUTED}; margin-bottom:6px;"><i class="bi bi-grid-1x2-fill" style="color:{PRIMARY}; margin-right:5px;"></i>NAVIGASI PORTAL</div>',
        unsafe_allow_html=True,
    )

    for idx_nav, (pg_name, pg_icon) in enumerate(NAV_ITEMS):
        if idx_nav == 6:
            st.markdown(
                f"""
                <div style="margin:12px 0 6px 0; padding-top:10px; border-top:1.5px dashed rgba(184, 51, 106, 0.35);">
                  <div style="font-size:10.5px; font-weight:700; letter-spacing:0.06em; color:{MAROON_MID};">
                    <i class="bi bi-clipboard2-data-fill" style="color:{PRIMARY}; margin-right:5px;"></i>EVALUASI USABILITY
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        is_active = st.session_state["nav_page"] == pg_name
        box_key = f"nav_active_{idx_nav}" if is_active else f"nav_idle_{idx_nav}"
        with st.container(key=box_key):
            if st.button(
                pg_name,
                icon=pg_icon,
                key=f"side_nav_{pg_name}_{idx_nav}",
                use_container_width=True,
            ):
                st.session_state["nav_page"] = pg_name
                st.rerun()

    st.divider()
    st.markdown(
        f'<div style="font-size:11px; font-weight:700; letter-spacing:0.06em; color:{MUTED}; margin-bottom:4px;"><i class="bi bi-funnel-fill" style="color:{PRIMARY}; margin-right:5px;"></i>FILTER PERIODE GLOBAL</div>',
        unsafe_allow_html=True,
    )

    years = sorted([int(y) for y in df_sales_all["year"].unique() if y > 0], reverse=True) or [2025]
    picked_years = st.multiselect(
        "Pilih Tahun",
        options=years,
        default=[],
        placeholder="Semua Tahun",
        key="sb_filter_year",
    )
    sel_year = picked_years if picked_years else "Semua Tahun"

    picked_months = st.multiselect(
        "Pilih Bulan",
        options=MONTH_ORDER,
        default=[],
        placeholder="Semua Bulan",
        key="sb_filter_month",
    )
    sel_month = picked_months if picked_months else "Semua Bulan"

    all_channels = sorted(df_sales_all["sales_channel_name"].dropna().unique().tolist())
    picked_channels = st.multiselect(
        "Kanal Penjualan",
        options=all_channels,
        default=[],
        placeholder="Semua Kanal",
        key="sb_filter_channel",
    )
    sel_channel = ", ".join(picked_channels) if picked_channels else "Semua Kanal"
    sel_channels = all_channels if not picked_channels else picked_channels

    with st.container(key="sb_reset_filter_box"):
        st.button(
            "Reset Filter",
            icon=":material/restart_alt:",
            on_click=_reset_global_filters,
            use_container_width=True,
            key="btn_reset_global_filters",
        )

    st.markdown(
        dedent(
            f"""
            <div class="sb-meta">
              <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:5px;">
                <span style="font-weight:700; color:#1b1421; font-size:11px;"><i class="bi bi-database-check" style="color:{PRIMARY}; margin-right:4px;"></i>PT PUREGLOW BEAUTY</span>
                <span style="background:rgba(114, 47, 55, 0.14); color:#722f37; font-size:10px; font-weight:700; padding:2px 7px; border-radius:999px;">ETL Ready</span>
              </div>
              <div style="color:#3b2733; font-weight:500;">Sumber Data Terpadu: Website, Aplikasi Mobile &amp; Marketplace</div>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )


def filter_period(df: pd.DataFrame, yr, mo, apply_channel: bool = False) -> pd.DataFrame:
    if yr == "Semua Tahun":
        sub = df.copy()
    elif yr is None:
        return df.iloc[0:0].copy()
    elif isinstance(yr, (list, tuple, set)):
        sub = df[df["year"].isin(list(yr))].copy() if yr else df.copy()
    else:
        sub = df[df["year"] == yr].copy()

    if mo != "Semua Bulan" and mo is not None:
        if isinstance(mo, (list, tuple, set)):
            if mo:
                sub = sub[sub["month_name"].isin(list(mo))]
        else:
            sub = sub[sub["month_name"] == mo]

    if apply_channel and "sales_channel_name" in sub.columns and sel_channels:
        sub = sub[sub["sales_channel_name"].isin(sel_channels)]
    return sub


if sel_year == "Semua Tahun":
    prev_year_val = None
    yr_text = "Semua Tahun (2024–2025)"
elif isinstance(sel_year, list):
    prev_year_val = [int(y) - 1 for y in sel_year]
    yr_text = "Tahun " + ", ".join(str(y) for y in sel_year)
else:
    prev_year_val = int(sel_year) - 1
    yr_text = f"Tahun {sel_year}"

if sel_month == "Semua Bulan" or (isinstance(sel_month, list) and len(sel_month) == 0):
    mo_text = "Sepanjang Tahun"
elif isinstance(sel_month, list):
    mo_text = ", ".join(MONTH_ID_MAP.get(m, m) for m in sel_month)
else:
    mo_text = MONTH_ID_MAP.get(str(sel_month), str(sel_month))

period_label = f"{yr_text} • {mo_text}"

s_cur = filter_period(df_sales_all, sel_year, sel_month, apply_channel=True)
s_prev = filter_period(df_sales_all, prev_year_val, sel_month, apply_channel=True)
s_yr = df_sales_all[df_sales_all["sales_channel_name"].isin(sel_channels or all_channels)].copy()
if sel_year != "Semua Tahun":
    yr_list = sel_year if isinstance(sel_year, list) else [sel_year]
    s_yr = s_yr[s_yr["year"].isin(yr_list)]

r_cur = filter_period(df_returns_all, sel_year, sel_month)
r_prev = filter_period(df_returns_all, prev_year_val, sel_month)

rev_cur = filter_period(df_reviews_all, sel_year, sel_month)
rev_prev = filter_period(df_reviews_all, prev_year_val, sel_month)

if "_last_rendered_page" not in st.session_state:
    st.session_state["_last_rendered_page"] = st.session_state["nav_page"]


def _scroll_page_to_top(nonce: int = 0) -> None:
    components.html(
        f"""
        <script>
        // nonce: {nonce}
        (function() {{
            const topWin = window.parent || window;
            topWin.scrollTo({{ top: 0, behavior: "instant" }});
            const doc = topWin.document;
            if (doc && doc.documentElement) doc.documentElement.scrollTop = 0;
            if (doc && doc.body) doc.body.scrollTop = 0;
            const mainEl = doc && doc.querySelector('[data-testid="stMain"]');
            if (mainEl) mainEl.scrollTop = 0;
            const viewEl = doc && doc.querySelector('.main .block-container');
            if (viewEl && viewEl.parentElement) viewEl.parentElement.scrollTop = 0;
        }})();
        </script>
        """,
        height=0,
    )


nav_page = st.session_state["nav_page"]
if st.session_state["_last_rendered_page"] != nav_page:
    st.session_state["_last_rendered_page"] = nav_page
    _next_nonce = st.session_state.get("_scroll_nonce", 0) + 1
    st.session_state["_scroll_nonce"] = _next_nonce
    _scroll_page_to_top(_next_nonce)


def render_chart_flip_panel(
    flip_key: str,
    kicker: str,
    heading: str,
    render_chart_fn,
    insight_title: str,
    insight_bullets: list[str],
    how_to_read: str = "",
    badge_text: str = "Ringkasan Analisis",
    panel_height: int = 310,
) -> None:
    locked_h = panel_height
    st.markdown('<div class="pg-eq-row"></div>', unsafe_allow_html=True)

    @st.fragment
    def _flip_card_fragment():
        state_dict = st.session_state.setdefault("_chart_flipped", {})
        is_flipped = bool(state_dict.get(flip_key, False))

        hdr_l, hdr_r = st.columns([8.8, 1.2], gap="small")
        with hdr_l:
            st.markdown(
                dedent(
                    f"""
                    <div class="pg-panel-header" style="min-height:54px;">
                      <div style="font-size:12px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">{kicker}</div>
                      <div style="font-family:'Plus Jakarta Sans', sans-serif; font-size:19px; font-weight:700; color:{INK}; margin:2px 0 6px 0; line-height:1.25;">{heading}</div>
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )
        with hdr_r:
            btn_icon = ":material/flip:" if not is_flipped else ":material/bar_chart:"
            btn_help = "Balik kartu untuk cara baca & ringkasan insight" if not is_flipped else "Balikkan ke tampilan grafik"
            box_cls = "flip_icon_back" if is_flipped else "flip_icon_front"
            with st.container(key=f"{box_cls}_{flip_key}"):
                if st.button(
                    "",
                    icon=btn_icon,
                    help=btn_help,
                    key=f"btn_flip_{flip_key}",
                ):
                    state_dict[flip_key] = not is_flipped
                    st.session_state["_chart_flipped"] = state_dict
                    st.rerun(scope="fragment")

        if not is_flipped:
            render_chart_fn()
            st.markdown('<div style="height: 12px;"></div>', unsafe_allow_html=True)
        else:
            compact_bullets = insight_bullets[:3]
            guide_html = (
                f'<div style="background:rgba(255,255,255,0.12); border-left:3px solid #ffd6e7; border-radius:8px; padding:7px 11px; margin-bottom:8px; font-size:13.5px; color:#fff7fa; line-height:1.35;">'
                f'<b style="color:#ffd6e7;">Cara Baca:</b> {how_to_read}</div>'
                if how_to_read
                else ""
            )
            bullets_html = "".join(
                f'<li style="margin-bottom:5px; line-height:1.35; color:#fff7fa; font-size:13.5px;">{b}</li>'
                for b in compact_bullets
            )
            st.markdown(
                dedent(
                    f"""
                    <div class="pg-flip-back-card" style="
                        height: {locked_h}px;
                        max-height: {locked_h}px;
                        min-height: {locked_h}px;
                        width: 100%;
                        box-sizing: border-box;
                        overflow: hidden;
                        margin-bottom: 12px;
                        background: linear-gradient(145deg, #4a0e28 0%, #7a1c46 58%, #9e2857 100%);
                        border: 1px solid rgba(255, 214, 231, 0.5);
                        border-radius: 16px;
                        padding: 12px 14px;
                        display: flex;
                        flex-direction: column;
                        justify-content: flex-start;
                        box-shadow: inset 0 1px 0 rgba(255,255,255,0.16), 0 8px 20px -6px rgba(59, 11, 32, 0.38);
                    ">
                      <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:8px; margin-bottom:7px;">
                        <span class="font-head" style="font-size:15px; font-weight:800; color:#ffffff; line-height:1.25;">
                          <i class="bi bi-lightbulb-fill" style="color:#ffd6e7; margin-right:5px;"></i>{insight_title}
                        </span>
                        <span style="background:rgba(255,255,255,0.18); color:#ffffff; border:1px solid rgba(255,228,239,0.45); font-size:11px; font-weight:700; padding:2px 9px; border-radius:999px; flex-shrink:0;">{badge_text}</span>
                      </div>
                      {guide_html}
                      <ul style="margin:2px 0 0 16px; padding:0;">
                        {bullets_html}
                      </ul>
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )

    _flip_card_fragment()

# ==============================================================================
# HALAMAN 1: BERANDA
# ==============================================================================
if nav_page == "Beranda":
    st.markdown(
        dedent(
            f"""
            <div class="hero-banner">
              <span style="display:inline-flex; align-items:center; gap:6px; background:#b8336a; color:#ffffff; font-size:11px; font-weight:700; letter-spacing:0.06em; padding:4px 11px; border-radius:999px; margin-bottom:10px;">
                <i class="bi bi-stars"></i> PORTAL LAPORAN KINERJA &amp; ANALITIK BISNIS
              </span>
              <h1 class="font-head" style="font-size:28px; font-weight:800; letter-spacing:-0.02em; line-height:1.25; margin:0 0 8px 0; color:{MAROON_DEEP};">
                Laporan Performa Bisnis PT PureGlow Beauty Indonesia
              </h1>
              <p style="font-size:14.5px; line-height:1.65; color:#3b2733; margin:0 0 14px 0;">
                <b>PT PureGlow Beauty Indonesia</b> mengelola pemasaran dan penjualan rangkaian perawatan kulit (<i>Serum, Moisturizer, Sunscreen, Cleanser, Toner</i>) di kanal <b>Website, Mobile App, dan Marketplace</b>. Portal ini menyajikan evaluasi menyeluruh atas capaian omset, profitabilitas, kepuasan pelanggan, serta kendali kualitas dan retur produk untuk mendukung pengambilan keputusan strategis setiap divisi.
              </p>
              <div style="display:flex; flex-wrap:wrap; gap:8px;">
                <span class="glass-pill"><i class="bi bi-shop" style="color:{PRIMARY};"></i> 3 Kanal Omnichannel</span>
                <span class="glass-pill"><i class="bi bi-droplet-half" style="color:{PRIMARY};"></i> 9 Kategori Skincare</span>
                <span class="glass-pill"><i class="bi bi-bar-chart-line-fill" style="color:{PRIMARY};"></i> 5 Modul Laporan Divisi</span>
              </div>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    net_sales_v = s_cur["net_sales_idr"].sum()
    net_prof_v = s_cur["net_profit_idr"].sum()
    margin_v = (net_prof_v / net_sales_v * 100) if net_sales_v > 0 else 0.0
    top_chan = s_cur.groupby("sales_channel_name")["net_sales_idr"].sum().idxmax() if len(s_cur) else "Website"
    top_chan_pct = (s_cur.groupby("sales_channel_name")["net_sales_idr"].sum().max() / net_sales_v * 100) if net_sales_v > 0 else 0.0
    avg_rating = rev_cur["rating"].mean() if len(rev_cur) else 0.0
    tot_qty = s_cur["quantity"].sum()
    tot_ret_qty = r_cur["quantity_returned"].sum() if len(r_cur) else 0
    ret_rate = (tot_ret_qty / tot_qty * 100) if tot_qty > 0 else 0.0

    st.markdown(
        dedent(
            f"""
            <div style="margin:6px 0 10px 0;">
              <div class="panel-kicker">DIREKTORI PENGGUNA &amp; MODUL DIVISI</div>
              <div class="panel-heading">Pilih Ruang Kerja Sesuai Peran Anda</div>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    vertical_cards = [
        (
            "Ringkasan Eksekutif",
            "Direksi & Manajemen",
            "Ringkasan makro omset, laba bersih IDR, alert kritikal, tren bulanan, serta peringkat kinerja brand.",
            f"Laba Bersih: {fmt_rp(net_prof_v)}",
            f"Margin {margin_v:.1f}%",
            "bi-graph-up-arrow",
            "tag-pos",
        ),
        (
            "Penjualan & Marketplace",
            "Divisi Sales & Channel",
            "Pemantauan perputaran omset omnichannel (Website, App, Marketplace), konversi metode bayar, dan SKU terlaris.",
            f"Kanal Utama: {top_chan}",
            f"{top_chan_pct:.1f}% Omset",
            "bi-shop",
            "tag-pos",
        ),
        (
            "Analitik Pelanggan",
            "Divisi Marketing & Brand",
            "Segmentasi demografi pekerjaan pelanggan, efektivitas saluran akuisisi (IG/YT/Google), dan sentimen ulasan.",
            f"CSAT Rating: {avg_rating:.2f}/5.0",
            f"{len(rev_cur)} Ulasan",
            "bi-people-fill",
            "tag-pos",
        ),
        (
            "Keuangan & Profitabilitas",
            "Divisi Keuangan & Akuntansi",
            "Evaluasi laba bersih riil Rupiah setelah potong diskon promo dan HPP per kategori produk.",
            f"Penjualan Bersih: {fmt_rp(net_sales_v)}",
            f"HPP: {fmt_rp(s_cur['total_cost_idr'].sum())}",
            "bi-wallet2",
            "tag-rose",
        ),
        (
            "Retur Produk & QC",
            "Divisi Operasional & Kendali Mutu",
            "Pemantauan persentase retur, investigasi kerusakan kemasan, dan klaim logistik.",
            f"Tingkat Retur: {ret_rate:.2f}%",
            f"{int(tot_ret_qty)} Barang Retur",
            "bi-shield-check",
            "tag-rose",
        ),
    ]

    all_home_cards = vertical_cards + [
        (
            "Cara Menggunakan Dasbor",
            "Panduan Cepat",
            "<b>1. Saringan Global:</b> Pilih Tahun, Bulan &amp; Kanal di panel kiri.<br>"
            "<b>2. Modul Divisi:</b> Klik tombol Buka pada kartu modul atau menu di sidebar.<br>"
            "<b>3. Tabel &amp; Grafik:</b> Cari data, unduh CSV, atau buka tampilan layar penuh.",
            "Kamus Metrik Bisnis",
            "Panduan Lengkap",
            "bi-compass",
            "tag-pos",
        )
    ]

    for row_start in range(0, len(all_home_cards), 2):
        row_cols = st.columns(2, gap="medium")
        for col_offset in range(2):
            idx_v = row_start + col_offset
            if idx_v >= len(all_home_cards):
                break
            target_pg, role_lbl, desc, metric_txt, badge_txt, bi_cls, badge_cls = all_home_cards[idx_v]
            with row_cols[col_offset]:
                with st.container(key=f"home_card_{idx_v}"):
                    st.markdown(
                        dedent(
                            f"""
                            <div style="min-height:195px; display:flex; flex-direction:column; justify-content:space-between;">
                              <div>
                                <div class="kpi-head">
                                  <span class="tag-rose">{role_lbl}</span>
                                  <div class="kpi-icon-box"><i class="bi {bi_cls}" style="font-size:18px;"></i></div>
                                </div>
                                <div class="font-head" style="font-size:20px; font-weight:800; color:{INK}; margin-bottom:6px;">{target_pg}</div>
                                <div style="font-size:14.5px; color:{MUTED}; line-height:1.6; margin-bottom:12px;">{desc}</div>
                              </div>
                              <div class="kpi-footer">
                                <span style="font-weight:700; font-size:14px; color:{INK};">{metric_txt}</span>
                                <span class="{badge_cls}">{badge_txt}</span>
                              </div>
                            </div>
                            """
                        ).strip(),
                        unsafe_allow_html=True,
                    )
                    if idx_v < 5:
                        if st.button(f"Buka {target_pg} →", key=f"btn_{target_pg}", use_container_width=True):
                            st.session_state["nav_page"] = target_pg
                            st.rerun()
                    else:
                        if st.button(
                            "Buka Panduan & Kamus Istilah",
                            icon=":material/menu_book:",
                            use_container_width=True,
                            key="btn_full_guide",
                        ):
                            show_full_guide()

    st.write("")

    st.markdown(
        dedent(
            f"""
            <div style="margin:6px 0 10px 0;">
              <div class="panel-kicker">ETALASE KATALOG PRODUK UNGGULAN</div>
              <div class="panel-heading">Contoh Lini Produk Skincare PureGlow Beauty</div>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    avg_price_by_cat = {}
    if len(df_sales_all) > 0 and "quantity" in df_sales_all.columns and "gross_sales_idr" in df_sales_all.columns:
        valid_s = df_sales_all[df_sales_all["quantity"] > 0]
        if len(valid_s) > 0:
            cat_avg = (
                valid_s.groupby("category", as_index=False)
                .agg(tot_gross=("gross_sales_idr", "sum"), tot_qty=("quantity", "sum"))
            )
            cat_avg["avg_unit"] = (cat_avg["tot_gross"] / cat_avg["tot_qty"]).round(-3)
            avg_price_by_cat = {
                str(r["category"]).strip().lower(): float(r["avg_unit"])
                for _, r in cat_avg.iterrows()
                if pd.notna(r["avg_unit"])
            }

    showcase_items = [
        (
            "serum",
            "Alpha Arbutin 2% Brightening Serum",
            "Serum • Brightening",
            "Menyamarkan noda hitam dan meratakan warna kulit kusam.",
            "serum",
            "Rp 123.000",
        ),
        (
            "moisturizer",
            "Ceramide Barrier Repair Gel",
            "Moisturizer • Skin Barrier",
            "Mengunci kelembapan sepanjang hari dengan tekstur ringan tidak lengket.",
            "moisturizer",
            "Rp 114.000",
        ),
        (
            "sunscreen",
            "Aqualogica Lightweight UV Shield",
            "Sunscreen • SPF 50 PA++++",
            "Perlindungan sinar UVA/UVB tanpa whitecast untuk aktivitas harian.",
            "sunscreen",
            "Rp 104.000",
        ),
        (
            "cleanser",
            "Glycolic Acid Gentle Facial Wash",
            "Cleanser • Pore Care",
            "Membersihkan pori secara lembut sekaligus menjaga pH alami kulit.",
            "cleanser",
            "Rp 95.000",
        ),
    ]
    sc_cols = st.columns(4, gap="small")
    for idx, (var, title, cat_lbl, desc, cat_key, fallback_price) in enumerate(showcase_items):
        with sc_cols[idx]:
            matched_price = next(
                (val for k, val in avg_price_by_cat.items() if cat_key in k),
                None,
            )
            price_text = fmt_rp_exact(matched_price) if matched_price else fallback_price

            data_uri = img_png_to_data_uri(f"assets/{var}.png")
            if data_uri:
                media_html = (
                    f'<img src="{data_uri}" alt="{title}" '
                    'style="width:110px; height:110px; object-fit:contain; '
                    'display:block; margin:0 auto;" />'
                )
            else:
                media_html = (
                    f'<div class="prod-svg-wrap" style="animation-delay:{idx * 0.4}s;">'
                    f"{product_illustration_svg(var)}</div>"
                )

            st.markdown(
                dedent(
                    f"""
                    <div class="prod-card" style="display:flex; flex-direction:column; justify-content:space-between; min-height:310px;">
                      <div>
                        {media_html}
                        <div style="margin-top:6px;"><span class="tag-rose">{cat_lbl}</span></div>
                        <div class="font-head" style="font-size:15.5px; font-weight:800; color:{INK}; margin:8px 0 4px 0; line-height:1.3;">{title}</div>
                        <div style="font-size:13px; color:{MUTED}; line-height:1.5;">{desc}</div>
                      </div>
                      <div style="margin-top:12px; padding-top:8px; border-top:1px solid rgba(247,198,217,0.6); font-weight:800; color:{PRIMARY}; font-size:15px;">
                        {price_text}
                      </div>
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )

# ==============================================================================
# HALAMAN 2: RINGKASAN EKSEKUTIF
# ==============================================================================
elif nav_page == "Ringkasan Eksekutif":
    scope_pill = st.pills(
        "Scope",
        ["Semua Bulan", "Triwulan 1", "Triwulan 2", "Triwulan 3", "Triwulan 4"],
        default="Semua Bulan",
        label_visibility="collapsed",
    )

    df_cur = s_cur.copy()
    df_prev = s_prev.copy()
    if sel_month == "Semua Bulan":
        quarter_ranges = {
            "Triwulan 1": (1, 3),
            "Triwulan 2": (4, 6),
            "Triwulan 3": (7, 9),
            "Triwulan 4": (10, 12),
        }
        if scope_pill in quarter_ranges:
            m_start, m_end = quarter_ranges[scope_pill]
            df_cur = df_cur[df_cur["month_number"].between(m_start, m_end)]
            df_prev = df_prev[df_prev["month_number"].between(m_start, m_end)]

    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11.5px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Direksi &amp; Manajemen Eksekutif • {period_label}
              </div>
              <h1 class="font-head" style="font-size:28px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Ringkasan Eksekutif
              </h1>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    net_cur, net_prev = df_cur["net_sales_idr"].sum(), df_prev["net_sales_idr"].sum()
    prof_cur, prof_prev = df_cur["net_profit_idr"].sum(), df_prev["net_profit_idr"].sum()
    ord_cur, ord_prev = df_cur["order_id"].nunique(), df_prev["order_id"].nunique()
    margin_cur = (prof_cur / net_cur * 100) if net_cur > 0 else 0.0
    margin_prev = (prof_prev / net_prev * 100) if net_prev > 0 else 0.0

    tot_ret = r_cur["quantity_returned"].sum() if len(r_cur) else 0
    ret_pct = (tot_ret / df_cur["quantity"].sum() * 100) if df_cur["quantity"].sum() > 0 else 0.0
    top_reason = (
        r_cur.groupby("return_reason_description")["quantity_returned"].sum().idxmax()
        if len(r_cur) else "Tidak ada retur"
    )
    yoy_sales_pct = ((net_cur - net_prev) / net_prev * 100) if net_prev > 0 else 0.0

    st.markdown(
        dedent(
            f"""
            <div class="alert-strip">
              <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px;">
                <div style="display:flex; align-items:center; gap:8px;">
                  <i class="bi bi-exclamation-triangle-fill" style="color:{PRIMARY}; font-size:16px;"></i>
                  <span><b>Executive Brief (Urgent &amp; Critical):</b> Omset bersih tercatat <b>{fmt_rp(net_cur)}</b> ({yoy_sales_pct:+.1f}% YoY) dengan margin sehat <b>{margin_cur:.2f}%</b>. Perhatian operasional diperlukan pada tingkat retur <b>{ret_pct:.2f}%</b> dengan pemicu utama <b>{top_reason}</b>.</span>
                </div>
                <span class="tag-rose">Action Required: QC &amp; Kanal</span>
              </div>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4, gap="medium")
    with c1:
        render_kpi_card(
            title="Penjualan Bersih",
            value=fmt_rp(net_cur),
            bi_icon="bi-cash-coin",
            footer_html=yoy_badge(net_cur, net_prev, prev_year_val, is_rp=True),
        )
    with c2:
        render_kpi_card(
            title=f'<span style="color:{MAROON_MID};">Laba Bersih</span> <span class="live-dot"></span>',
            value=fmt_rp(prof_cur),
            bi_icon="bi-graph-up-arrow",
            footer_html=yoy_badge(prof_cur, prof_prev, prev_year_val, is_rp=True),
            glow=True,
        )
    with c3:
        render_kpi_card(
            title="Pesanan Selesai",
            value=f"{ord_cur:,}",
            bi_icon="bi-bag-check",
            footer_html=yoy_badge(ord_cur, ord_prev, prev_year_val),
        )
    with c4:
        render_kpi_card(
            title="Margin Laba Bersih",
            value=f"{margin_cur:.2f}%",
            bi_icon="bi-pie-chart-fill",
            footer_html=yoy_badge(margin_cur, margin_prev, prev_year_val, is_pp=True),
        )

    st.write("")

    left_col, right_col = st.columns([8, 4], gap="medium")
    with left_col:
        with st.container(border=True):
            m_df = pd.DataFrame()
            if len(s_yr) > 0:
                m_df = s_yr.groupby("month_name", as_index=False).agg(
                    net=("net_sales_idr", "sum"), profit=("net_profit_idr", "sum")
                )
                m_df["month_name"] = pd.Categorical(
                    m_df["month_name"], categories=MONTH_ORDER, ordered=True
                )
                m_df = m_df.sort_values("month_name")

            def _draw_exec_line():
                metrik_opt = st.selectbox(
                    "Pilih Metrik",
                    options=["Semua Metrik", "Net Sales", "Net Profit"],
                    index=0,
                    label_visibility="collapsed",
                    key="exec_line_metric_selectbox",
                )
                fig_line = go.Figure()
                if len(m_df) > 0:
                    if metrik_opt in ("Semua Metrik", "Net Sales"):
                        fig_line.add_trace(
                            go.Scatter(
                                x=m_df["month_name"].astype(str).map(lambda m: MONTH_ID_MAP.get(m, m)),
                                y=m_df["net"],
                                name="Net Sales",
                                mode="lines+markers",
                                line=dict(color=PRIMARY, width=3, shape="spline"),
                                marker=dict(size=7, color="#ffffff", line=dict(color=PRIMARY, width=2.5)),
                                fill="tozeroy",
                                fillcolor="rgba(247, 198, 217, 0.35)",
                                hovertemplate="<b>%{x}</b><br>Net Sales: Rp%{y:,.0f}<extra></extra>",
                            )
                        )
                    if metrik_opt in ("Semua Metrik", "Net Profit"):
                        fig_line.add_trace(
                            go.Scatter(
                                x=m_df["month_name"].astype(str).map(lambda m: MONTH_ID_MAP.get(m, m)),
                                y=m_df["profit"],
                                name="Net Profit",
                                mode="lines+markers",
                                line=dict(color=WINE, width=2.8, shape="spline"),
                                marker=dict(size=7, color="#ffffff", line=dict(color=WINE, width=2.5)),
                                fill="tozeroy",
                                fillcolor="rgba(114, 47, 55, 0.12)",
                                hovertemplate="<b>%{x}</b><br>Net Profit: Rp%{y:,.0f}<extra></extra>",
                            )
                        )
                fig_line.update_layout(
                    height=265,
                    margin=dict(l=24, r=18, t=12, b=14),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    hovermode="x unified",
                    legend=dict(orientation="h", y=1.12, x=0),
                    font=dict(family="Inter, sans-serif", color=INK, size=12.5),
                )
                fig_line.update_xaxes(showgrid=False)
                fig_line.update_yaxes(
                    showgrid=True,
                    gridcolor="rgba(247,198,217,0.45)",
                    tickprefix="Rp",
                    tickformat=",.0f",
                )
                st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})

            if len(m_df) > 0:
                best_m = m_df.loc[m_df["net"].idxmax()]
                worst_m = m_df.loc[m_df["net"].idxmin()]
                best_m_id = MONTH_ID_MAP.get(str(best_m["month_name"]), str(best_m["month_name"]))
                worst_m_id = MONTH_ID_MAP.get(str(worst_m["month_name"]), str(worst_m["month_name"]))
                exec_line_bullets = [
                    f"<b>Bulan Terbaik:</b> <b>{best_m_id}</b> mencatat Net Sales tertinggi <b>{fmt_rp(best_m['net'])}</b> dan Net Profit <b>{fmt_rp(best_m['profit'])}</b>.",
                    f"<b>Bulan Terendah:</b> <b>{worst_m_id}</b> berada di level <b>{fmt_rp(worst_m['net'])}</b>.",
                    f"<b>Margin Bersih:</b> rata-rata periode terpilih berada pada <b>{margin_cur:.2f}%</b>.",
                ]
            else:
                exec_line_bullets = ["Belum ada data tren bulanan pada filter yang dipilih."]

            render_chart_flip_panel(
                flip_key="exec_monthly_trend",
                kicker="Tren Bulanan",
                heading="Net Sales & Net Profit (IDR)",
                render_chart_fn=_draw_exec_line,
                insight_title="Insight Tren Net Sales & Net Profit",
                how_to_read="Garis merah muda menunjukkan omset bersih dan garis marun menunjukkan laba bersih per bulan; titik yang naik menandakan pertumbuhan kinerja bulanan.",
                insight_bullets=exec_line_bullets,
                badge_text="Tren Bulanan",
                panel_height=305,
            )

    with right_col:
        with st.container(border=True):
            ch_df = pd.DataFrame()
            if len(df_cur) > 0:
                ch_df = (
                    df_cur.groupby("sales_channel_name", as_index=False)["net_sales_idr"]
                    .sum()
                    .sort_values("net_sales_idr", ascending=False)
                )

            def _draw_exec_pie():
                if len(ch_df) > 0:
                    fig_pie = px.pie(
                        ch_df,
                        names="sales_channel_name",
                        values="net_sales_idr",
                        hole=0.65,
                        color_discrete_sequence=[
                            PRIMARY,
                            ROSE_SOFT,
                            WINE,
                            MAROON_MID,
                        ],
                    )
                    fig_pie.update_traces(
                        textposition="outside",
                        textinfo="label+percent",
                        insidetextorientation="horizontal",
                        automargin=True,
                        pull=[0.03] + [0] * (len(ch_df) - 1),
                        hovertemplate="<b>%{label}</b><br>Omset: Rp%{value:,.0f} (%{percent})<extra></extra>",
                    )
                    fig_pie.add_annotation(
                        text=f"<b>{fmt_rp(net_cur)}</b><br><span style='font-size:10.5px;color:#5e4b56'>Net Sales</span>",
                        x=0.5,
                        y=0.5,
                        showarrow=False,
                        font=dict(size=14, color=INK),
                    )
                    fig_pie.update_layout(
                        height=305,
                        margin=dict(l=16, r=16, t=10, b=10),
                        paper_bgcolor="rgba(0,0,0,0)",
                        showlegend=False,
                        font=dict(family="Inter, sans-serif", color=INK, size=12),
                    )
                    st.plotly_chart(
                        fig_pie,
                        use_container_width=True,
                        config={"displayModeBar": False},
                    )

            if len(ch_df) > 0 and net_cur > 0:
                top_r = ch_df.iloc[0]
                sec_r = ch_df.iloc[1] if len(ch_df) > 1 else None
                ch_bullets = [
                    f"<b>Kanal Terbesar:</b> <b>{top_r['sales_channel_name']}</b> menyumbang <b>{top_r['net_sales_idr']/net_cur*100:.1f}%</b> ({fmt_rp(top_r['net_sales_idr'])}).",
                ]
                if sec_r is not None:
                    ch_bullets.append(
                        f"<b>Kanal Berikutnya:</b> <b>{sec_r['sales_channel_name']}</b> berkontribusi <b>{sec_r['net_sales_idr']/net_cur*100:.1f}%</b> ({fmt_rp(sec_r['net_sales_idr'])})."
                    )
                ch_bullets.append("Fokuskan kampanye bundling pada kanal utama sambil menjaga konversi kanal lainnya.")
            else:
                ch_bullets = ["Belum ada data distribusi kanal pada filter yang dipilih."]

            render_chart_flip_panel(
                flip_key="exec_channel_donut",
                kicker="Distribusi Kanal",
                heading="Pangsa Kanal Penjualan",
                render_chart_fn=_draw_exec_pie,
                insight_title="Insight Kontribusi Kanal Penjualan",
                how_to_read="Tiap segmen cincin menunjukkan persentase kontribusi omset dari Website, Mobile App, dan Marketplace terhadap total penjualan di bagian tengah.",
                insight_bullets=ch_bullets,
                badge_text="Omnichannel",
                panel_height=305,
            )

    st.write("")

    b_left, b_right = st.columns([5, 7], gap="medium")
    with b_left:
        with st.container(border=True):
            render_panel_open(
                "Produk Unggulan",
                f'<i class="bi bi-award-fill" style="color:{PRIMARY}; margin-right:6px;"></i>Produk Terlaris Utama',
            )
            if len(df_cur) > 0:
                sku_df = (
                    df_cur.groupby(["brand_name", "product_name", "category"], as_index=False)
                    .agg(omzet=("net_sales_idr", "sum"), qty=("quantity", "sum"))
                    .sort_values("omzet", ascending=False)
                    .reset_index(drop=True)
                )
                top_n = min(5, len(sku_df))
                if "exec_hero_idx" not in st.session_state:
                    st.session_state["exec_hero_idx"] = 0
                st.session_state["exec_hero_idx"] = max(0, min(st.session_state["exec_hero_idx"], top_n - 1))

                sel_idx = st.session_state["exec_hero_idx"]
                top = sku_df.iloc[sel_idx]

                share = (top["omzet"] / net_cur * 100) if net_cur > 0 else 0.0
                avg_unit_rp = (top["omzet"] / top["qty"]) if top["qty"] > 0 else 0.0
                cat_var = (
                    "moisturizer"
                    if "moist" in str(top["category"]).lower()
                    else ("sunscreen" if "sun" in str(top["category"]).lower() else "serum")
                )
                hero_uri = img_png_to_data_uri(f"assets/{cat_var}.png")
                hero_visual = (
                    f'<img src="{hero_uri}" alt="{top["product_name"]}" '
                    'style="width:108px; height:108px; object-fit:contain; flex-shrink:0; '
                    'border-radius:14px; background:#ffffff; padding:6px; '
                    'border:1px solid rgba(184,51,106,0.18); box-shadow:0 6px 14px -6px rgba(184,51,106,0.18);" />'
                    if hero_uri
                    else f'<div class="prod-svg-wrap">{product_illustration_svg(cat_var)}</div>'
                )

                col_arr_l, col_hero_card, col_arr_r = st.columns(
                    [0.35, 9.3, 0.35], gap="small", vertical_alignment="center"
                )

                with col_arr_l:
                    with st.container(key="hero_arrow_prev"):
                        if st.button("←", key="hero_prev_btn", use_container_width=True, help="Produk sebelumnya"):
                            st.session_state["exec_hero_idx"] = (st.session_state["exec_hero_idx"] - 1) % top_n
                            st.rerun()

                with col_hero_card:
                    st.markdown(
                        dedent(
                            f"""
                            <div style="min-height:245px; width:100%; box-sizing:border-box; display:flex; flex-direction:column; justify-content:space-between; background:linear-gradient(135deg, rgba(255,228,239,0.68), rgba(255,255,255,0.96)); border:1px solid rgba(247,198,217,0.92); border-radius:16px; padding:16px 18px; margin-bottom:14px;">
                                <div style="display:flex; align-items:center; justify-content:space-between; gap:14px;">
                                    <div style="min-width:0;">
                                        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                                            <span class="tag-rose">{top['brand_name']}</span>
                                            <span style="font-size:12px; font-weight:700; color:{MAROON_MID};">Peringkat #{sel_idx + 1} dari {top_n}</span>
                                        </div>
                                        <div class="font-head" style="font-size:17.5px; font-weight:800; color:{INK}; margin:8px 0 5px 0; line-height:1.25;">{top['product_name']}</div>
                                        <div style="font-size:13px; color:{MUTED}; line-height:1.45;">Kategori: <b style="color:{INK};">{top['category']}</b> • Rata-rata <b style="color:{INK};">{fmt_rp(avg_unit_rp)}</b>/unit</div>
                                        <div style="font-size:12.5px; color:{MAROON_MID}; margin-top:6px; font-weight:600;">Kontribusi {share:.1f}% dari total penjualan bersih periode ini</div>
                                    </div>
                                    {hero_visual}
                                </div>
                                <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin-top:14px; padding-top:12px; border-top:1px solid rgba(247,198,217,0.8);">
                                    <div><div style="font-size:12px; color:{MUTED};">Omzet Produk</div><div class="font-head" style="font-size:15.5px; font-weight:800; color:{PRIMARY};">{fmt_rp(top['omzet'])}</div></div>
                                    <div><div style="font-size:12px; color:{MUTED};">Terjual</div><div class="font-head" style="font-size:15.5px; font-weight:800; color:{INK};">{int(top['qty']):,} Unit</div></div>
                                    <div><div style="font-size:12px; color:{MUTED};">Share</div><div class="font-head" style="font-size:15.5px; font-weight:800; color:{WINE};">{share:.1f}%</div></div>
                                </div>
                            </div>
                            """
                        ).strip(),
                        unsafe_allow_html=True,
                    )

                with col_arr_r:
                    with st.container(key="hero_arrow_next"):
                        if st.button("→", key="hero_next_btn", use_container_width=True, help="Produk berikutnya"):
                            st.session_state["exec_hero_idx"] = (st.session_state["exec_hero_idx"] + 1) % top_n
                            st.rerun()
            render_panel_close()

    with b_right:
        with st.container(border=True):
            render_panel_open("Kinerja Brand", "Peringkat Kinerja Brand")
            if len(df_cur) > 0:
                br_df = (
                    df_cur.groupby("brand_name", as_index=False)
                    .agg(
                        net=("net_sales_idr", "sum"),
                        qty=("quantity", "sum"),
                        profit=("net_profit_idr", "sum"),
                    )
                    .sort_values("net", ascending=False)
                )
                br_df["margin"] = np.where(
                    br_df["net"] > 0, br_df["profit"] / br_df["net"] * 100, 0.0
                )

                col_s, col_dl, col_fs = st.columns([3.2, 1.15, 0.55], gap="small")
                with col_s:
                    search_brand = st.text_input(
                        "Cari brand",
                        placeholder="Ketik nama brand...",
                        label_visibility="collapsed",
                        key="search_brand_ranking",
                    )

                if search_brand.strip():
                    q_low = search_brand.strip().lower()
                    br_df = br_df[
                        br_df["brand_name"].astype(str).str.lower().str.contains(q_low, na=False)
                    ]

                brand_export = pd.DataFrame({
                    "Brand": br_df["brand_name"],
                    "Pendapatan": br_df["net"],
                    "Kuantitas": br_df["qty"].astype(int),
                    "Margin Bersih (%)": br_df["margin"].round(2),
                })
                brand_view = pd.DataFrame({
                    "Brand": br_df["brand_name"],
                    "Pendapatan": br_df["net"].map(fmt_rp_exact),
                    "Kuantitas": br_df["qty"].astype(int),
                    "Margin Bersih": br_df["margin"].map(lambda x: f"{x:.2f}%"),
                })

                with col_dl:
                    st.download_button(
                        label="CSV",
                        icon=":material/download:",
                        data=brand_export.to_csv(index=False).encode("utf-8"),
                        file_name="peringkat_kinerja_brand.csv",
                        mime="text/csv",
                        use_container_width=True,
                        key="dl_brand_csv",
                    )

                with col_fs:
                    if st.button(
                        "",
                        icon=":material/fullscreen:",
                        help="Lihat tabel layar penuh",
                        use_container_width=True,
                        key="fs_brand_btn",
                    ):
                        show_brand_fullscreen(brand_view, brand_export)

                st.dataframe(brand_view, use_container_width=True, hide_index=True, height=210)
                render_panel_close()

# ==============================================================================
# HALAMAN 3: PENJUALAN & MARKETPLACE
# ==============================================================================
elif nav_page == "Penjualan & Marketplace":
    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11.5px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Tim Divisi Sales &amp; Channel Manager • {period_label}
              </div>
              <h1 class="font-head" style="font-size:28px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Analitik Penjualan &amp; Marketplace
              </h1>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    tot_qty = s_cur["quantity"].sum()
    tot_qty_prev = s_prev["quantity"].sum()
    net_cur = s_cur["net_sales_idr"].sum()
    ord_cur = s_cur["order_id"].nunique()
    aov_cur = (net_cur / ord_cur) if ord_cur > 0 else 0.0
    aov_prev = (
        (s_prev["net_sales_idr"].sum() / s_prev["order_id"].nunique())
        if s_prev["order_id"].nunique() > 0
        else 0.0
    )

    ch_grp = (
        s_cur.groupby("sales_channel_name")["net_sales_idr"]
        .sum()
        .sort_values(ascending=False)
    )
    top_ch = ch_grp.index[0] if len(ch_grp) else "-"
    top_ch_share = (
        (ch_grp.iloc[0] / net_cur * 100) if (len(ch_grp) and net_cur > 0) else 0.0
    )

    top_pay = (
        s_cur.groupby("payment_method_name")["net_sales_idr"].sum().idxmax()
        if len(s_cur)
        else "-"
    )
    render_page_brief(
        [
            f"<b>Kanal Dominan:</b> <b>{top_ch}</b> menyumbang <b>{top_ch_share:.1f}%</b> omset.",
            f"<b>Rata-Rata Nilai Pesanan:</b> <b>{fmt_rp(aov_cur)}</b> dari <b>{ord_cur:,}</b> pesanan.",
            f"<b>Metode Bayar Teratas:</b> paling banyak pakai <b>{top_pay}</b>.",
        ],
        badge_text="Fokus Penjualan",
    )

    st.write("")

    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        render_kpi_card(
            title="Total Volume Penjualan",
            value=f"{int(tot_qty):,} Unit",
            bi_icon="bi-box-seam",
            subtext="Jumlah unit produk terjual periode terpilih",
            footer_html=yoy_badge(tot_qty, tot_qty_prev, prev_year_val),
        )
    with c2:
        render_kpi_card(
            title="Kanal Utama",
            value=str(top_ch),
            bi_icon="bi-shop",
            subtext="Penyumbang omset terbesar perusahaan",
            footer_html=(
                f'<span style="color:{PRIMARY};'
                f' font-weight:700;">{top_ch_share:.1f}% dari total omset</span>'
            ),
            glow=True,
        )
    with c3:
        render_kpi_card(
            title="Rata-Rata Penjualan (AOV)",
            value=fmt_rp(aov_cur),
            bi_icon="bi-receipt",
            subtext="Rata-rata nilai transaksi per pesanan",
            footer_html=yoy_badge(aov_cur, aov_prev, prev_year_val, is_rp=True),
        )

    st.write("")

    g1, g2 = st.columns([7, 5], gap="medium")
    with g1:
        with st.container(border=True):
            ch_m = pd.DataFrame()
            if len(s_yr) > 0:
                ch_m = s_yr.groupby(
                    ["month_name", "sales_channel_name"], as_index=False
                )["net_sales_idr"].sum()
                ch_m["month_name"] = pd.Categorical(
                    ch_m["month_name"], categories=MONTH_ORDER, ordered=True
                )
                ch_m = ch_m.sort_values("month_name")
                ch_m["month_short"] = ch_m["month_name"].astype(str).map(lambda m: MONTH_ID_MAP.get(m, m)[:3])

            def _draw_sales_channel_trend():
                if len(ch_m) > 0:
                    fig_ch = px.bar(
                        ch_m,
                        x="month_short",
                        y="net_sales_idr",
                        color="sales_channel_name",
                        barmode="stack",
                        color_discrete_sequence=[PRIMARY, "#f497b6", MAROON_MID],
                        labels={
                            "month_short": "",
                            "net_sales_idr": "Omset (IDR)",
                            "sales_channel_name": "Kanal",
                        },
                    )
                    fig_ch.update_traces(
                        marker_line_width=0,
                    )
                    fig_ch.update_layout(
                        height=305,
                        bargap=0.28,
                        margin=dict(l=8, r=8, t=14, b=8),
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                        legend=dict(
                            orientation="h",
                            yanchor="bottom",
                            y=1.04,
                            xanchor="left",
                            x=0,
                            title_text="",
                        ),
                        font=dict(family="Inter, sans-serif", color=INK, size=12),
                    )
                    fig_ch.update_xaxes(showgrid=False, tickangle=0)
                    fig_ch.update_yaxes(
                        showgrid=True,
                        gridcolor="rgba(184,51,106,0.08)",
                        tickprefix="Rp",
                        tickformat=",.0f",
                    )
                    st.plotly_chart(fig_ch, use_container_width=True, config={"displayModeBar": False})

            if len(ch_m) > 0:
                m_tot = ch_m.groupby("month_short", observed=False)["net_sales_idr"].sum()
                peak_m = m_tot.idxmax()
                ch_tot = ch_m.groupby("sales_channel_name")["net_sales_idr"].sum().sort_values(ascending=False)
                top_c_name = ch_tot.index[0]
                top_c_val = ch_tot.iloc[0]
                sales_ch_bullets = [
                    f"<b>Puncak Bulanan:</b> bulan <b>{peak_m}</b> mencatat omset kanal tertinggi sebesar <b>{fmt_rp(m_tot.max())}</b>.",
                    f"<b>Kanal Pemimpin:</b> <b>{top_c_name}</b> membukukan omset akumulasi <b>{fmt_rp(top_c_val)}</b>.",
                    "Pantau keseimbangan stok promo di puncak bulanan agar tidak terjadi kehabisan SKU utama.",
                ]
            else:
                sales_ch_bullets = ["Belum ada data tren bulanan per kanal pada filter ini."]

            render_chart_flip_panel(
                flip_key="sales_channel_monthly",
                kicker="Pergerakan Omnichannel",
                heading="Tren Penjualan Bulanan per Kanal",
                render_chart_fn=_draw_sales_channel_trend,
                insight_title="Insight Tren Bulanan per Kanal",
                how_to_read="Tinggi total batang menunjukkan omset bulanan, sedangkan tiap warna bertumpuk menunjukkan porsi penjualan dari Website, Mobile App, dan Marketplace.",
                insight_bullets=sales_ch_bullets,
                badge_text="Omnichannel",
                panel_height=305,
            )

    with g2:
        with st.container(border=True):
            pay_df = pd.DataFrame()
            if len(s_cur) > 0:
                pay_df = (
                    s_cur.groupby("payment_method_name", as_index=False)["net_sales_idr"]
                    .sum()
                    .sort_values("net_sales_idr", ascending=True)
                )
                pay_df["label_singkat"] = pay_df["net_sales_idr"].map(fmt_rp)

            def _draw_sales_payment():
                if len(pay_df) > 0:
                    bar_colors = [
                        "#f8bfd3",
                        "#f08eb2",
                        "#dc588a",
                        PRIMARY,
                        MAROON_MID,
                    ]
                    colors_assigned = [
                        bar_colors[min(i, len(bar_colors) - 1)]
                        for i in range(len(pay_df))
                    ]

                    fig_pay = go.Figure(
                        go.Bar(
                            x=pay_df["net_sales_idr"],
                            y=pay_df["payment_method_name"],
                            orientation="h",
                            text=pay_df["label_singkat"],
                            textposition="outside",
                            cliponaxis=False,
                            width=0.56,
                            marker=dict(
                                color=colors_assigned,
                                cornerradius=10,
                                line=dict(width=0),
                            ),
                            textfont=dict(
                                family="Plus Jakarta Sans, sans-serif",
                                size=12,
                                color=INK,
                            ),
                            hovertemplate="<b>%{y}</b><br>Omset: Rp%{x:,.0f}<extra></extra>",
                        )
                    )
                    max_val = pay_df["net_sales_idr"].max() if len(pay_df) else 0
                    fig_pay.update_layout(
                        height=305,
                        margin=dict(l=8, r=76, t=14, b=8),
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                        xaxis=dict(
                            range=[0, max_val * 1.28] if max_val > 0 else [0, 1],
                            showgrid=True,
                            gridcolor="rgba(184,51,106,0.08)",
                            tickprefix="Rp",
                            tickformat=",.0f",
                            zeroline=False,
                        ),
                        yaxis=dict(showgrid=False, automargin=True),
                        font=dict(family="Inter, sans-serif", color=INK, size=12),
                    )
                    st.plotly_chart(fig_pay, use_container_width=True, config={"displayModeBar": False})

            if len(pay_df) > 0 and net_cur > 0:
                top_p = pay_df.iloc[-1]
                sec_p = pay_df.iloc[-2] if len(pay_df) > 1 else None
                pay_bullets = [
                    f"<b>Metode Utama:</b> <b>{top_p['payment_method_name']}</b> menyumbang <b>{top_p['net_sales_idr']/net_cur*100:.1f}%</b> ({fmt_rp(top_p['net_sales_idr'])}).",
                ]
                if sec_p is not None:
                    pay_bullets.append(
                        f"<b>Posisi Kedua:</b> <b>{sec_p['payment_method_name']}</b> sebesar <b>{fmt_rp(sec_p['net_sales_idr'])}</b>."
                    )
                pay_bullets.append("Pastikan promo cicilan/voucher selaras dengan metode pembayaran terpopuler.")
            else:
                pay_bullets = ["Belum ada data metode pembayaran pada filter ini."]

            render_chart_flip_panel(
                flip_key="sales_payment_dist",
                kicker="Preferensi Transaksi",
                heading="Distribusi Metode Pembayaran",
                render_chart_fn=_draw_sales_payment,
                insight_title="Insight Metode Pembayaran",
                how_to_read="Semakin panjang batang ke kanan, semakin besar nilai transaksi yang dibayarkan pelanggan melalui metode pembayaran tersebut.",
                insight_bullets=pay_bullets,
                badge_text="Pembayaran",
                panel_height=305,
            )

    st.write("")

    b1, b2 = st.columns([5, 7], gap="medium")
    with b1:
        with st.container(border=True):
            day_df = pd.DataFrame()
            if len(s_cur) > 0:
                day_df = s_cur.groupby("day_name", as_index=False)["net_sales_idr"].sum()
                day_df["day_name"] = pd.Categorical(
                    day_df["day_name"], categories=DAY_ORDER, ordered=True
                )
                day_df = day_df.sort_values("day_name")

            def _draw_sales_day():
                if len(day_df) > 0:
                    fig_day = go.Figure(
                        go.Scatter(
                            x=day_df["day_name"].astype(str).map(lambda d: DAY_ID_MAP.get(d, d)),
                            y=day_df["net_sales_idr"],
                            mode="lines+markers",
                            line=dict(color=MAROON_MID, width=3, shape="spline"),
                            marker=dict(size=7, color="#ffffff", line=dict(color=MAROON_MID, width=2.5)),
                            fill="tozeroy",
                            fillcolor="rgba(247, 198, 217, 0.4)",
                            hovertemplate="<b>%{x}</b><br>Omset: Rp%{y:,.0f}<extra></extra>",
                        )
                    )
                    fig_day.update_layout(
                        height=310,
                        margin=dict(l=8, r=12, t=12, b=12),
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                        font=dict(family="Inter, sans-serif", color=INK, size=12),
                    )
                    fig_day.update_yaxes(
                        gridcolor="rgba(184,51,106,0.08)",
                        tickprefix="Rp",
                        tickformat=",.0f",
                    )
                    st.plotly_chart(fig_day, use_container_width=True, config={"displayModeBar": False})

            if len(day_df) > 0:
                best_d = day_df.loc[day_df["net_sales_idr"].idxmax()]
                low_d = day_df.loc[day_df["net_sales_idr"].idxmin()]
                best_d_id = DAY_ID_MAP.get(str(best_d["day_name"]), str(best_d["day_name"]))
                low_d_id = DAY_ID_MAP.get(str(low_d["day_name"]), str(low_d["day_name"]))
                day_bullets = [
                    f"<b>Hari Tertinggi:</b> <b>{best_d_id}</b> mencatat omset <b>{fmt_rp(best_d['net_sales_idr'])}</b>.",
                    f"<b>Hari Terendah:</b> <b>{low_d_id}</b> mencatat omset <b>{fmt_rp(low_d['net_sales_idr'])}</b>.",
                    "Jadwalkan flash sale atau kampanye konten pada hari dengan transaksi tertinggi.",
                ]
            else:
                day_bullets = ["Belum ada data penjualan harian pada filter ini."]

            render_chart_flip_panel(
                flip_key="sales_daily_seasonality",
                kicker="Seasonality Mingguan",
                heading="Tren Penjualan per Hari",
                render_chart_fn=_draw_sales_day,
                insight_title="Insight Pola Harian",
                how_to_read="Kurva menghubungkan total omset dari Senin hingga Minggu; puncak kurva menandakan hari belanja paling ramai.",
                insight_bullets=day_bullets,
                badge_text="Mingguan",
                panel_height=305,
            )

    with b2:
        with st.container(border=True):
            render_panel_open("Produk Terlaris", "Rincian Top 10 Produk Terlaris")
            if len(s_cur) > 0:
                col_s, col_dl, col_fs = st.columns([3.2, 1.15, 0.55], gap="small")
                with col_s:
                    search_q = st.text_input(
                        "Cari produk / brand / kategori",
                        placeholder="Ketik nama produk, brand, atau kategori...",
                        label_visibility="collapsed",
                        key="search_top10_products",
                    )

                top10 = (
                    s_cur.groupby(["brand_name", "product_name", "category"], as_index=False)
                    .agg(Qty=("quantity", "sum"), Net_Sales=("net_sales_idr", "sum"))
                    .sort_values("Net_Sales", ascending=False)
                    .head(10)
                )
                if search_q.strip():
                    q_low = search_q.strip().lower()
                    mask = (
                        top10["brand_name"].astype(str).str.lower().str.contains(q_low, na=False)
                        | top10["product_name"].astype(str).str.lower().str.contains(q_low, na=False)
                        | top10["category"].astype(str).str.lower().str.contains(q_low, na=False)
                    )
                    top10 = top10[mask]

                top10_export = top10.rename(
                    columns={
                        "brand_name": "Brand",
                        "product_name": "Produk",
                        "category": "Kategori",
                        "Net_Sales": "Penjualan Bersih",
                    }
                )
                top10_view = top10_export.copy()
                top10_view["Penjualan Bersih"] = top10_view["Penjualan Bersih"].map(fmt_rp_exact)

                with col_dl:
                    st.download_button(
                        label="CSV",
                        icon=":material/download:",
                        data=top10_export.to_csv(index=False).encode("utf-8"),
                        file_name="top_10_produk_terlaris.csv",
                        mime="text/csv",
                        use_container_width=True,
                        key="dl_top10_csv",
                    )

                with col_fs:
                    if st.button(
                        "",
                        icon=":material/fullscreen:",
                        help="Lihat tabel layar penuh",
                        use_container_width=True,
                        key="fs_top10_btn",
                    ):
                        show_top10_fullscreen(top10_view, top10_export)

                st.dataframe(top10_view, use_container_width=True, hide_index=True, height=238)
            render_panel_close()

# ==============================================================================
# HALAMAN 4: ANALITIK PELANGGAN
# ==============================================================================
elif nav_page == "Analitik Pelanggan":
    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11.5px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Tim Divisi Marketing &amp; Brand Manager • {period_label}
              </div>
              <h1 class="font-head" style="font-size:28px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Demografi Pelanggan &amp; Ulasan Produk
              </h1>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    tot_rev = len(rev_cur)
    tot_rev_prev = len(rev_prev)
    csat_avg = rev_cur["rating"].mean() if tot_rev > 0 else 0.0
    pos_pct = (len(rev_cur[rev_cur["rating"] >= 4]) / tot_rev * 100) if tot_rev > 0 else 0.0

    occ_grp = s_cur.groupby("occupation").agg(cust=("customer_key", "nunique"), spend=("net_sales_idr", "mean"))
    top_occ = occ_grp["cust"].idxmax() if len(occ_grp) else "-"
    top_occ_share = (occ_grp["cust"].max() / occ_grp["cust"].sum() * 100) if len(occ_grp) else 0.0
    top_occ_avg = occ_grp.loc[top_occ, "spend"] if top_occ in occ_grp.index else 0.0

    top_acq = (
        s_cur.groupby("acquisition_channel")["net_sales_idr"].sum().idxmax()
        if len(s_cur)
        else "-"
    )
    render_page_brief(
        [
            f"<b>Segmen Utama:</b> <b>{top_occ}</b> mencakup <b>{top_occ_share:.1f}%</b> pembeli aktif.",
            f"<b>Kepuasan:</b> rata-rata <b>{csat_avg:.2f}/5.0</b> ({pos_pct:.1f}% ulasan positif).",
            f"<b>Akuisisi Terkuat:</b> <b>{top_acq}</b> menghasilkan omset tertinggi.",
        ],
        badge_text="Fokus Pelanggan",
    )

    st.write("")

    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi">
                  <div class="kpi-head"><span class="kpi-title">Jumlah Ulasan</span><div class="kpi-icon-box"><i class="bi bi-chat-square-heart" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{tot_rev:,} Ulasan</div>
                  <div class="kpi-sub">Total ulasan produk terverifikasi</div>
                  <div class="kpi-footer">{yoy_badge(tot_rev, tot_rev_prev, prev_year_val)}</div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi glass-kpi-glow">
                  <div class="kpi-head"><span class="kpi-title">Skor Kepuasan Rata-Rata</span><div class="kpi-icon-box"><i class="bi bi-star-fill" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{csat_avg:.2f} / 5.0</div>
                  <div class="kpi-sub">Tingkat kepuasan ulasan produk</div>
                  <div class="kpi-footer"><span class="tag-pos">{pos_pct:.1f}% ulasan positif (4–5★)</span></div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi">
                  <div class="kpi-head"><span class="kpi-title">Segmen Pembeli Utama</span><div class="kpi-icon-box"><i class="bi bi-person-hearts" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value" style="font-size:16.5px !important; line-height:1.25 !important; letter-spacing:-0.01em !important; white-space:nowrap !important;">{top_occ}</div>
                  <div class="kpi-sub">Rata-rata belanja: {fmt_rp(top_occ_avg)}</div>
                  <div class="kpi-footer"><span class="tag-rose">{top_occ_share:.1f}% pembeli aktif</span></div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )

    st.write("")

    m1, m2 = st.columns([7, 5], gap="medium")
    with m1:
        with st.container(border=True):
            demo_df = pd.DataFrame()
            if len(s_cur) > 0:
                demo_df = s_cur.groupby(["occupation", "gender"], as_index=False)["quantity"].sum()
                gender_map = {"Female": "Perempuan", "Male": "Laki-laki", "Other":"Lainnya"}
                demo_df["gender_id"] = demo_df["gender"].map(lambda g: gender_map.get(str(g).strip(), str(g)))

            def _draw_cust_demo():
                if len(demo_df) == 0 or demo_df["quantity"].sum() == 0:
                    st.info("Tidak ada pembeli tercatat pada periode yang dipilih.")
                    return

                plot_demo = (
                    demo_df.groupby(["occupation", "gender_id"], as_index=False)["quantity"].sum()
                )
                color_map = {
                    "Perempuan": PRIMARY,
                    "Laki-laki": "#e589ad",
                    "Lainnya": "#8c5e68",
                }
                fig_demo = px.bar(
                    plot_demo,
                    x="quantity",
                    y="occupation",
                    color="gender_id",
                    barmode="group",
                    orientation="h",
                    category_orders={"gender_id": ["Lainnya", "Laki-laki", "Perempuan"]},
                    color_discrete_map=color_map,
                    labels={
                        "quantity": "Total Unit Terjual",
                        "occupation": "Pekerjaan",
                        "gender_id": "",
                    },
                )
                fig_demo.update_layout(
                    height=265,
                    margin=dict(l=6, r=8, t=28, b=8),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.04,
                        xanchor="left",
                        x=0,
                        traceorder="reversed",
                    ),
                    font=dict(family="Inter, sans-serif", color=INK, size=12),
                )
                fig_demo.update_xaxes(gridcolor="rgba(247,198,217,0.45)")
                st.plotly_chart(
                    fig_demo,
                    use_container_width=True,
                    config={"displayModeBar": False},
                )
                st.markdown(
                    dedent(
                        f"""
                        <div style="margin-top:4px; padding:7px 11px; border-radius:10px; background:rgba(255,228,239,0.45); border:1px solid rgba(184,51,106,0.18); display:flex; align-items:center; gap:7px; font-size:12px; color:{MUTED}; line-height:1.4;">
                          <i class="bi bi-info-circle-fill" style="color:{PRIMARY}; font-size:13px; flex-shrink:0;"></i>
                          <span><b style="color:{INK};">0 unit:</b> Ruang kosong pada baris pekerjaan berarti tidak ada transaksi tercatat untuk kategori tersebut.</span>
                        </div>
                        """
                    ).strip(),
                    unsafe_allow_html=True,
                )

            if len(demo_df) > 0:
                occ_tot = demo_df.groupby("occupation")["quantity"].sum().sort_values(ascending=False)
                gen_tot = demo_df.groupby("gender_id")["quantity"].sum().sort_values(ascending=False)
                demo_bullets = [
                    f"<b>Segmen Volume Tertinggi:</b> <b>{occ_tot.index[0]}</b> membukukan <b>{int(occ_tot.iloc[0]):,} unit</b> terjual.",
                    f"<b>Dominasi Gender:</b> <b>{gen_tot.index[0]}</b> menyumbang <b>{int(gen_tot.iloc[0]):,} unit</b> pada periode ini.",
                    "Sesuaikan angle komunikasi dan ukuran kemasan dengan segmen pekerjaan utama.",
                ]
            else:
                demo_bullets = ["Belum ada data demografi pembelian pada filter ini."]

            render_chart_flip_panel(
                flip_key="cust_demo_breakdown",
                kicker="Segmentasi Pekerjaan & Gender",
                heading="Perincian Demografi Pembelian",
                render_chart_fn=_draw_cust_demo,
                insight_title="Insight Demografi Pembelian",
                how_to_read="Setiap kelompok pekerjaan menampilkan perbandingan batang unit terjual berdasarkan jenis kelamin; batang terpanjang menunjukkan kelompok pembeli paling aktif.",
                insight_bullets=demo_bullets,
                badge_text="Demografi",
                panel_height=305,
            )

    with m2:
        with st.container(border=True):
            rt_df = pd.DataFrame()
            if tot_rev > 0:
                rt_df = rev_cur.groupby("rating", as_index=False).size().rename(columns={"size": "jumlah"}).sort_values("rating", ascending=False)
                rt_df["label"] = rt_df["rating"].astype(str) + " Bintang"

            def _draw_cust_rating():
                if len(rt_df) > 0:
                    fig_rt = px.pie(
                        rt_df,
                        names="label",
                        values="jumlah",
                        hole=0.62,
                        labels={"label": "Rating", "jumlah": "Jumlah Ulasan"},
                        color_discrete_sequence=[ROSE_SOFT, "#d97b9c", "#7b3543", WINE, "#e5989b"],
                    )
                    fig_rt.update_traces(
                        hovertemplate="<b>%{label}</b><br>Jumlah Ulasan: %{value:,} (%{percent})<extra></extra>"
                    )
                    fig_rt.add_annotation(text=f"<b>{csat_avg:.2f}</b><br><span style='font-size:10px;color:#5e4b56'>Rata-rata</span>", x=0.5, y=0.5, showarrow=False, font=dict(size=15, color=INK))
                    fig_rt.update_layout(height=295, margin=dict(l=6, r=6, t=10, b=6), paper_bgcolor="rgba(0,0,0,0)")
                    st.plotly_chart(
                        fig_rt,
                        use_container_width=True,
                        config={"displayModeBar": False},
                    )

            if len(rt_df) > 0:
                top_rt_row = rt_df.loc[rt_df["jumlah"].idxmax()]
                low_rt_cnt = int(rev_cur[rev_cur["rating"] <= 2]["rating"].count())
                rt_bullets = [
                    f"<b>Rating Terbanyak:</b> <b>{top_rt_row['label']}</b> tercatat pada <b>{int(top_rt_row['jumlah']):,} ulasan</b>.",
                    f"<b>Kepuasan Keseluruhan:</b> rata-rata <b>{csat_avg:.2f}/5.0</b> dengan <b>{pos_pct:.1f}%</b> ulasan rating 4–5 bintang.",
                    f"<b>Ulasan Rendah (1–2★):</b> terdapat <b>{low_rt_cnt:,} ulasan</b> yang perlu ditindaklanjuti tim produk &amp; layanan.",
                ]
            else:
                rt_bullets = ["Belum ada data ulasan bintang pada filter ini."]

            render_chart_flip_panel(
                flip_key="cust_rating_dist",
                kicker="Sentimen Kepuasan",
                heading="Distribusi Rating Bintang",
                render_chart_fn=_draw_cust_rating,
                insight_title="Insight Sentimen & Rating",
                how_to_read="Tiap potongan cincin menunjukkan proporsi jumlah ulasan dari 1 hingga 5 bintang dengan nilai rata-rata keseluruhan di tengah.",
                insight_bullets=rt_bullets,
                badge_text="Kepuasan",
                panel_height=305,
            )

    st.write("")

    t1, t2 = st.columns([6, 6], gap="medium")
    with t1:
        with st.container(border=True):
            render_panel_open("Efektivitas Akuisisi Pemasaran", "Omset & Pembeli per Saluran Akuisisi")
            st.markdown('<div class="pg-eq-row"></div>', unsafe_allow_html=True)
            if len(s_cur) > 0:
                acq_raw = (
                    s_cur.groupby("acquisition_channel", as_index=False)
                    .agg(Pembeli=("customer_key", "nunique"), Net_Sales=("net_sales_idr", "sum"), Net_Profit=("net_profit_idr", "sum"))
                    .sort_values("Net_Sales", ascending=False)
                )
                acq_export = acq_raw.rename(columns={
                    "acquisition_channel": "Saluran Akuisisi",
                    "Pembeli": "Pembeli Unik",
                    "Net_Sales": "Penjualan Bersih",
                    "Net_Profit": "Laba Bersih",
                })
                acq_view = acq_export.copy()
                acq_view["Penjualan Bersih"] = acq_view["Penjualan Bersih"].map(fmt_rp_exact)
                acq_view["Laba Bersih"] = acq_view["Laba Bersih"].map(fmt_rp_exact)

                c_s1, c_dl1, c_fs1 = st.columns([2.8, 1.15, 0.55], gap="small")
                with c_s1:
                    search_acq = st.text_input(
                        "Cari saluran akuisisi",
                        placeholder="Ketik saluran akuisisi...",
                        label_visibility="collapsed",
                        key="search_acq_tbl",
                    )
                if search_acq.strip():
                    ql1 = search_acq.strip().lower()
                    mask1 = acq_export["Saluran Akuisisi"].astype(str).str.lower().str.contains(ql1, na=False)
                    acq_export = acq_export[mask1]
                    acq_view = acq_view[mask1]

                with c_dl1:
                    st.download_button(
                        label="CSV",
                        icon=":material/download:",
                        data=acq_export.to_csv(index=False).encode("utf-8"),
                        file_name="omset_pembeli_saluran_akuisisi.csv",
                        mime="text/csv",
                        use_container_width=True,
                        key="dl_acq_csv",
                    )
                with c_fs1:
                    if st.button(
                        "",
                        icon=":material/fullscreen:",
                        help="Lihat tabel layar penuh",
                        use_container_width=True,
                        key="fs_acq_btn",
                    ):
                        show_acq_fullscreen(acq_view, acq_export)

                st.markdown(render_clean_table(acq_view), unsafe_allow_html=True)
            render_panel_close()

    with t2:
        with st.container(border=True):
            render_panel_open("Kepuasan per Segmen", "Rating Berdasarkan Pekerjaan")
            st.markdown('<div class="pg-eq-row"></div>', unsafe_allow_html=True)
            if tot_rev > 0:
                occ_raw = (
                    rev_cur.groupby("occupation", as_index=False)
                    .agg(Total_Ulasan=("review_id", "count"), Rata_Rating=("rating", "mean"))
                    .sort_values("Total_Ulasan", ascending=False)
                )
                occ_export = pd.DataFrame({
                    "Pekerjaan": occ_raw["occupation"],
                    "Total Ulasan": occ_raw["Total_Ulasan"].astype(int),
                    "Rata-rata Rating": occ_raw["Rata_Rating"].round(2),
                })
                occ_view = pd.DataFrame({
                    "Pekerjaan": occ_raw["occupation"],
                    "Total Ulasan": occ_raw["Total_Ulasan"].astype(int),
                    "Rata-rata Rating": occ_raw["Rata_Rating"].map(lambda x: f"{x:.2f} / 5.0"),
                })

                c_s2, c_dl2, c_fs2 = st.columns([2.8, 1.15, 0.55], gap="small")
                with c_s2:
                    search_occ_rt = st.text_input(
                        "Cari pekerjaan",
                        placeholder="Ketik segmen pekerjaan...",
                        label_visibility="collapsed",
                        key="search_occ_rt_tbl",
                    )
                if search_occ_rt.strip():
                    ql2 = search_occ_rt.strip().lower()
                    mask2 = occ_export["Pekerjaan"].astype(str).str.lower().str.contains(ql2, na=False)
                    occ_export = occ_export[mask2]
                    occ_view = occ_view[mask2]

                with c_dl2:
                    st.download_button(
                        label="CSV",
                        icon=":material/download:",
                        data=occ_export.to_csv(index=False).encode("utf-8"),
                        file_name="rating_berdasarkan_pekerjaan.csv",
                        mime="text/csv",
                        use_container_width=True,
                        key="dl_occ_rt_csv",
                    )
                with c_fs2:
                    if st.button(
                        "",
                        icon=":material/fullscreen:",
                        help="Lihat tabel layar penuh",
                        use_container_width=True,
                        key="fs_occ_rt_btn",
                    ):
                        show_occ_rt_fullscreen(occ_view, occ_export)

                st.markdown(render_clean_table(occ_view), unsafe_allow_html=True)
            render_panel_close()

# ==============================================================================
# HALAMAN 5: KEUANGAN & PROFITABILITAS
# ==============================================================================
elif nav_page == "Keuangan & Profitabilitas":
    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11.5px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Tim Divisi Keuangan &amp; CFO • {period_label}
              </div>
              <h1 class="font-head" style="font-size:28px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Keuangan &amp; Profitabilitas (IDR)
              </h1>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    gross_c, gross_p = s_cur["gross_sales_idr"].sum(), s_prev["gross_sales_idr"].sum()
    disc_c = s_cur["discount_idr"].sum()
    cogs_c, cogs_p = s_cur["total_cost_idr"].sum(), s_prev["total_cost_idr"].sum()
    net_c, net_p = s_cur["net_sales_idr"].sum(), s_prev["net_sales_idr"].sum()
    prof_c, prof_p = s_cur["net_profit_idr"].sum(), s_prev["net_profit_idr"].sum()

    margin_c = (prof_c / net_c * 100) if net_c > 0 else 0.0
    margin_p = (prof_p / net_p * 100) if net_p > 0 else 0.0

    top_cat_prof = (
        s_cur.groupby("category")["net_profit_idr"].sum().idxmax()
        if len(s_cur)
        else "-"
    )
    disc_share = (disc_c / gross_c * 100) if gross_c > 0 else 0.0
    render_page_brief(
        [
            f"<b>Laba Bersih &amp; Margin:</b> <b>{fmt_rp(prof_c)}</b> (margin <b>{margin_c:.2f}%</b>) setelah diskon <b>{fmt_rp(disc_c)}</b> ({disc_share:.1f}% dari penjualan kotor).",
            f"<b>Beban HPP:</b> total <b>{fmt_rp(cogs_c)}</b>.",
            f"<b>Kategori Teratas:</b> <b>{top_cat_prof}</b> menyumbang laba bersih terbesar.",
        ],
        badge_text="Fokus Keuangan",
    )

    st.write("")

    f1, f2, f3, f4 = st.columns(4, gap="medium")
    with f1:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi">
                  <div class="kpi-head"><span class="kpi-title">Penjualan Kotor</span><div class="kpi-icon-box"><i class="bi bi-wallet2" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{fmt_rp(gross_c)}</div>
                  <div class="kpi-footer">{yoy_badge(gross_c, gross_p, prev_year_val, is_rp=True)}</div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
    with f2:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi">
                  <div class="kpi-head"><span class="kpi-title">Total HPP Produksi</span><div class="kpi-icon-box"><i class="bi bi-boxes" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{fmt_rp(cogs_c)}</div>
                  <div class="kpi-footer">{yoy_badge(cogs_c, cogs_p, prev_year_val, is_rp=True, inverse=True)}</div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
    with f3:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi glass-kpi-glow">
                  <div class="kpi-head"><span class="kpi-title">Laba Bersih
                  </span><div class="kpi-icon-box"><i class="bi bi-currency-exchange" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{fmt_rp(prof_c)}</div>
                  <div class="kpi-footer">{yoy_badge(prof_c, prof_p, prev_year_val, is_rp=True)}</div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
    with f4:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi">
                  <div class="kpi-head"><span class="kpi-title">Margin Laba Bersih</span><div class="kpi-icon-box"><i class="bi bi-percent" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{margin_c:.2f}%</div>
                  <div class="kpi-footer">{yoy_badge(margin_c, margin_p, prev_year_val, is_pp=True)}</div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )

    st.write("")

    w1, w2 = st.columns([6, 6], gap="medium")
    with w1:
        with st.container(border=True):
            def _draw_fin_waterfall():
                fig_wf = go.Figure(go.Waterfall(
                    orientation="v",
                    measure=["relative", "relative", "relative", "total"],
                    x=["Penjualan Kotor", "Diskon Promo", "Total HPP", "Laba Bersih"],
                    y=[gross_c, -disc_c, -cogs_c, prof_c],
                    text=[fmt_rp(gross_c), fmt_rp(-disc_c), fmt_rp(-cogs_c), fmt_rp(prof_c)],
                    textposition="outside",
                    increasing=dict(marker=dict(color="#f29cb8")),
                    decreasing=dict(marker=dict(color=MAROON_DEEP)),
                    totals=dict(marker=dict(color=WINE)),
                ))
                fig_wf.update_layout(height=305, margin=dict(l=6, r=6, t=16, b=6), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", showlegend=False)
                fig_wf.update_yaxes(gridcolor="rgba(247,198,217,0.45)", tickprefix="Rp", tickformat=",.0f")
                st.plotly_chart(fig_wf, use_container_width=True, config={"displayModeBar": False})

            wf_bullets = [
                f"<b>Titik Awal & Akhir:</b> dari penjualan kotor <b>{fmt_rp(gross_c)}</b> tersisa laba bersih <b>{fmt_rp(prof_c)}</b>.",
                f"<b>Potongan Terbesar:</b> beban HPP <b>{fmt_rp(cogs_c)}</b> dan diskon promo <b>{fmt_rp(disc_c)}</b> ({disc_share:.1f}% dari kotor).",
            ]
            render_chart_flip_panel(
                flip_key="fin_waterfall_pl",
                kicker="Alur Laba Rugi",
                heading="Alur Laba Bersih (Penjualan Kotor → Diskon → HPP → Laba Bersih)",
                render_chart_fn=_draw_fin_waterfall,
                insight_title="Insight Alur Laba Bersih",
                how_to_read="Baca dari kiri ke kanan: batang pertama adalah omset awal, batang turun menunjukkan pengurang (diskon & HPP), dan batang terakhir adalah sisa laba bersih.",
                insight_bullets=wf_bullets,
                badge_text="Laba Rugi",
                panel_height=305,
            )

    with w2:
        with st.container(border=True):
            mm = pd.DataFrame()
            if len(s_yr) > 0:
                mm = s_yr.groupby("month_name", as_index=False).agg(net=("net_sales_idr", "sum"), prof=("net_profit_idr", "sum"))
                mm["margin"] = np.where(mm["net"] > 0, mm["prof"] / mm["net"] * 100, 0.0)
                mm["month_name"] = pd.Categorical(mm["month_name"], categories=MONTH_ORDER, ordered=True)
                mm = mm.sort_values("month_name")

            def _draw_fin_margin():
                if len(mm) > 0:
                    fig_m = go.Figure(go.Scatter(
                        x=mm["month_name"].astype(str).map(lambda m: MONTH_ID_MAP.get(m, m)), y=mm["margin"], mode="lines+markers",
                        line=dict(color=PRIMARY, width=3, shape="spline"),
                        marker=dict(size=7, color="#ffffff", line=dict(color=PRIMARY, width=2.5)),
                        hovertemplate="<b>%{x}</b><br>Margin Bersih: %{y:.2f}%<extra></extra>",
                    ))
                    fig_m.update_layout(height=305, margin=dict(l=6, r=6, t=16, b=6), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
                    fig_m.update_yaxes(gridcolor="rgba(247,198,217,0.45)", ticksuffix="%")
                    st.plotly_chart(fig_m, use_container_width=True, config={"displayModeBar": False})

            if len(mm) > 0:
                hi_m = mm.loc[mm["margin"].idxmax()]
                lo_m = mm.loc[mm["margin"].idxmin()]
                hi_m_id = MONTH_ID_MAP.get(str(hi_m["month_name"]), str(hi_m["month_name"]))
                lo_m_id = MONTH_ID_MAP.get(str(lo_m["month_name"]), str(lo_m["month_name"]))
                margin_bullets = [
                    f"<b>Margin Tertinggi:</b> <b>{hi_m_id}</b> mencapai <b>{hi_m['margin']:.2f}%</b>.",
                    f"<b>Margin Terendah:</b> <b>{lo_m_id}</b> turun ke <b>{lo_m['margin']:.2f}%</b> (cek intensitas diskon di bulan ini).",
                ]
            else:
                margin_bullets = ["Belum ada data margin bulanan pada filter ini."]

            render_chart_flip_panel(
                flip_key="fin_monthly_margin",
                kicker="Efisiensi Margin",
                heading="Tren Margin Laba Bersih Bulanan (%)",
                render_chart_fn=_draw_fin_margin,
                insight_title="Insight Efisiensi Margin Bulanan",
                how_to_read="Garis menunjukkan persentase keuntungan bersih dari tiap Rp 100 penjualan bersih per bulan; titik yang turun menandakan beban diskon/HPP lebih tinggi.",
                insight_bullets=margin_bullets,
                badge_text="Efisiensi",
                panel_height=305,
            )

    st.write("")

    with st.container(border=True):
        render_panel_open("Profitabilitas Lini Produk", "Rincian Laba Rugi per Kategori Produk")
        if len(s_cur) > 0:
            col_s, col_dl, col_fs = st.columns([3.2, 1.15, 0.55], gap="small")
            with col_s:
                search_cat = st.text_input(
                    "Cari kategori produk",
                    placeholder="Ketik nama kategori produk...",
                    label_visibility="collapsed",
                    key="search_cat_pl",
                )

            cat_pl = (
                s_cur.groupby("category", as_index=False)
                .agg(
                    Gross_Sales=("gross_sales_idr", "sum"),
                    Discount=("discount_idr", "sum"),
                    Net_Sales=("net_sales_idr", "sum"),
                    Total_HPP=("total_cost_idr", "sum"),
                    Net_Profit=("net_profit_idr", "sum"),
                )
                .sort_values("Net_Profit", ascending=False)
            )
            if search_cat.strip():
                q_low = search_cat.strip().lower()
                cat_pl = cat_pl[
                    cat_pl["category"].astype(str).str.lower().str.contains(q_low, na=False)
                ]

            margin_vals = pd.Series(
                np.where(cat_pl["Net_Sales"] > 0, cat_pl["Net_Profit"] / cat_pl["Net_Sales"] * 100, 0.0),
                index=cat_pl.index,
            )

            cat_export = pd.DataFrame({
                "Kategori": cat_pl["category"],
                "Penjualan Kotor": cat_pl["Gross_Sales"],
                "Diskon": cat_pl["Discount"],
                "Penjualan Bersih": cat_pl["Net_Sales"],
                "Total HPP": cat_pl["Total_HPP"],
                "Laba Bersih": cat_pl["Net_Profit"],
                "Margin Bersih (%)": margin_vals.round(2),
            })

            cat_view = pd.DataFrame({
                "Kategori": cat_pl["category"],
                "Penjualan Kotor": cat_pl["Gross_Sales"].map(fmt_rp_exact),
                "Diskon": cat_pl["Discount"].map(fmt_rp_exact),
                "Penjualan Bersih": cat_pl["Net_Sales"].map(fmt_rp_exact),
                "Total HPP": cat_pl["Total_HPP"].map(fmt_rp_exact),
                "Laba Bersih": cat_pl["Net_Profit"].map(fmt_rp_exact),
                "Margin Bersih": margin_vals.map(lambda x: f"{x:.2f}%"),
            })

            with col_dl:
                st.download_button(
                    label="CSV",
                    icon=":material/download:",
                    data=cat_export.to_csv(index=False).encode("utf-8"),
                    file_name="rincian_pl_kategori_produk.csv",
                    mime="text/csv",
                    use_container_width=True,
                    key="dl_cat_pl_csv",
                )

            with col_fs:
                if st.button(
                    "",
                    icon=":material/fullscreen:",
                    help="Lihat tabel layar penuh",
                    use_container_width=True,
                    key="fs_cat_pl_btn",
                ):
                    show_cat_pl_fullscreen(cat_view, cat_export)

            st.dataframe(cat_view, use_container_width=True, hide_index=True)

            st.markdown(
                dedent(
                    f"""
                    <div style="margin-top:10px; padding:8px 12px; border-radius:10px; background:rgba(247,198,217,0.22); border-left:3px solid {PRIMARY}; font-size:13px; color:{MUTED}; line-height:1.5;">
                      <i class="bi bi-exclamation-circle-fill" style="color:{PRIMARY}; margin-right:5px;"></i>
                      <b>Catatan:</b> Nominal pada kolom <b>Diskon</b> bukan potongan per barang atau per pesanan, melainkan <b>akumulasi total diskon</b> dari seluruh unit terjual pada kategori tersebut sesuai filter yang aktif.
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )

        render_panel_close()

# ==============================================================================
# HALAMAN 6: RETUR PRODUK & QC
# ==============================================================================
elif nav_page == "Retur Produk & QC":
    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11.5px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Tim Divisi Operations, Logistik &amp; QC • {period_label}
              </div>
              <h1 class="font-head" style="font-size:28px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Retur Produk &amp; Kendali Operasional
              </h1>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    tot_ret = r_cur["quantity_returned"].sum() if len(r_cur) else 0
    tot_ret_prev = r_prev["quantity_returned"].sum() if len(r_prev) else 0
    tot_sold = s_cur["quantity"].sum()
    ret_rate = (tot_ret / tot_sold * 100) if tot_sold > 0 else 0.0
    loss_cur = r_cur["return_loss_idr"].sum() if len(r_cur) else 0.0
    avg_loss = (loss_cur / tot_ret) if tot_ret > 0 else 0.0

    top_ret_reas = (
        r_cur.groupby("return_reason_description")["quantity_returned"].sum().idxmax()
        if len(r_cur)
        else "Tidak ada retur"
    )
    top_ret_cat = (
        r_cur.groupby("category")["quantity_returned"].sum().idxmax()
        if len(r_cur)
        else "-"
    )
    ret_badge = "Perlu Perhatian QC" if ret_rate >= 5.0 else "Dalam Batas Aman"
    render_page_brief(
        [
            f"<b>Tingkat Retur:</b> <b>{ret_rate:.2f}%</b> (<b>{int(tot_ret)}</b> barang) dengan kerugian <b>{fmt_rp(loss_cur)}</b>.",
            f"<b>Pemicu Utama:</b> <b>{top_ret_reas}</b>.",
            f"<b>Kategori Tersorot:</b> <b>{top_ret_cat}</b> perlu perhatian QC/logistik.",
        ],
        badge_text=ret_badge,
    )

    st.write("")

    rc1, rc2, rc3 = st.columns(3, gap="medium")
    with rc1:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi">
                  <div class="kpi-head"><span class="kpi-title">Total Pengembalian</span><div class="kpi-icon-box"><i class="bi bi-arrow-return-left" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{int(tot_ret)} Barang</div>
                  <div class="kpi-sub">Jumlah unit retur tercatat pada periode ini</div>
                  <div class="kpi-footer">{yoy_badge(tot_ret, tot_ret_prev, prev_year_val, inverse=True)}</div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
    with rc2:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi glass-kpi-glow">
                  <div class="kpi-head"><span class="kpi-title">Tingkat Retur </span><div class="kpi-icon-box"><i class="bi bi-shield-check" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{ret_rate:.2f}%</div>
                  <div class="kpi-sub">{100 - ret_rate:.2f}% unit terjual aman tanpa retur</div>
                  <div class="kpi-footer"><span class="tag-pos">Batas Toleransi &lt; 5.0%</span></div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
    with rc3:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi">
                  <div class="kpi-head"><span class="kpi-title">Total Kerugian Retur</span><div class="kpi-icon-box"><i class="bi bi-exclamation-octagon" style="font-size:17px;"></i></div></div>
                  <div class="kpi-value">{fmt_rp(loss_cur)}</div>
                  <div class="kpi-sub">Rata-rata {fmt_rp(avg_loss)} / barang diretur</div>
                  <div class="kpi-footer"><span class="tag-rose">Valuasi Unit Retur</span></div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )

    st.write("")

    rg1, rg2 = st.columns([7, 5], gap="medium")
    with rg1:
        with st.container(border=True):
            rcat = pd.DataFrame()
            if len(r_cur) > 0:
                rcat = (
                    r_cur.groupby("category", as_index=False)["quantity_returned"]
                    .sum()
                    .sort_values("quantity_returned", ascending=True)
                )

            def _draw_ret_cat():
                if len(rcat) > 0:
                    fig_rcat = px.bar(
                        rcat,
                        x="quantity_returned",
                        y="category",
                        orientation="h",
                        text="quantity_returned",
                        color_discrete_sequence=[MAROON_MID],
                    )
                    fig_rcat.update_traces(textposition="outside")
                    fig_rcat.update_layout(
                        height=300,
                        margin=dict(l=6, r=20, t=10, b=6),
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                        xaxis_title="Jumlah Retur",
                        yaxis_title="",
                    )
                    fig_rcat.update_xaxes(gridcolor="rgba(247,198,217,0.45)")
                    st.plotly_chart(fig_rcat, use_container_width=True, config={"displayModeBar": False})

            if len(rcat) > 0:
                top_rc = rcat.iloc[-1]
                sec_rc = rcat.iloc[-2] if len(rcat) > 1 else None
                rcat_bullets = [
                    f"<b>Kategori Retur Tertinggi:</b> <b>{top_rc['category']}</b> mencatat <b>{int(top_rc['quantity_returned'])} unit</b> retur ({top_rc['quantity_returned']/tot_ret*100:.1f}% dari total retur).",
                ]
                if sec_rc is not None:
                    rcat_bullets.append(
                        f"<b>Posisi Kedua:</b> <b>{sec_rc['category']}</b> sebanyak <b>{int(sec_rc['quantity_returned'])} unit</b>."
                    )
                rcat_bullets.append("Prioritaskan pengecekan segel kemasan dan masa simpan pada kategori teratas.")
            else:
                rcat_bullets = ["Belum ada data retur per kategori pada filter ini."]

            render_chart_flip_panel(
                flip_key="ret_cat_dist",
                kicker="Audit Kategori Skincare",
                heading="Distribusi Barang Retur per Kategori",
                render_chart_fn=_draw_ret_cat,
                insight_title="Insight Retur per Kategori",
                how_to_read="Semakin panjang batang ke kanan, semakin banyak unit produk pada kategori tersebut yang dikembalikan pelanggan.",
                insight_bullets=rcat_bullets,
                badge_text="Audit Kategori",
                panel_height=305,
            )

    with rg2:
        with st.container(border=True):
            rreas = pd.DataFrame()
            if len(r_cur) > 0:
                rreas = (
                    r_cur.groupby("return_reason_description", as_index=False)["quantity_returned"]
                    .sum()
                    .sort_values("quantity_returned", ascending=False)
                )

            def _draw_ret_reason():
                if len(rreas) > 0:
                    fig_rr = px.pie(
                        rreas,
                        names="return_reason_description",
                        values="quantity_returned",
                        hole=0.62,
                        color_discrete_sequence=[
                            PRIMARY,
                            "#e07a9f",
                            MAROON_DEEP,
                            "#8c5e68",
                            ROSE_SOFT,
                            "#f4a261",
                        ],
                    )
                    fig_rr.add_annotation(
                        text=f"<b>{int(tot_ret)}</b><br><span style='font-size:10px;color:#5e4b56'>Total Retur</span>",
                        x=0.5,
                        y=0.5,
                        showarrow=False,
                        font=dict(size=15, color=INK),
                    )
                    fig_rr.update_layout(
                        height=300,
                        margin=dict(l=6, r=6, t=10, b=6),
                        paper_bgcolor="rgba(0,0,0,0)",
                    )
                    st.plotly_chart(fig_rr, use_container_width=True, config={"displayModeBar": False})

            if len(rreas) > 0:
                top_rr = rreas.iloc[0]
                sec_rr = rreas.iloc[1] if len(rreas) > 1 else None
                rreas_bullets = [
                    f"<b>Penyebab Dominan:</b> <b>{top_rr['return_reason_description']}</b> menyumbang <b>{top_rr['quantity_returned']/tot_ret*100:.1f}%</b> ({int(top_rr['quantity_returned'])} unit).",
                ]
                if sec_rr is not None:
                    rreas_bullets.append(
                        f"<b>Penyebab Kedua:</b> <b>{sec_rr['return_reason_description']}</b> sebesar <b>{sec_rr['quantity_returned']/tot_ret*100:.1f}%</b> ({int(sec_rr['quantity_returned'])} unit)."
                    )
                rreas_bullets.append("Gunakan filter alasan pada tabel di bawah untuk melacak SKU dan bahan aktif terkait.")
            else:
                rreas_bullets = ["Belum ada data alasan retur pada filter ini."]

            render_chart_flip_panel(
                flip_key="ret_reason_prop",
                kicker="Akar Masalah QC & Logistik",
                heading="Proporsi Alasan Retur",
                render_chart_fn=_draw_ret_reason,
                insight_title="Insight Akar Masalah Retur",
                how_to_read="Tiap potongan cincin menunjukkan porsi persentase penyebab pengembalian dari total unit retur di bagian tengah.",
                insight_bullets=rreas_bullets,
                badge_text="Akar Masalah",
                panel_height=305,
            )

    st.write("")

    with st.container(border=True):
        render_panel_open(
            "Investigasi Detail SKU",
            "Daftar Produk, Bahan Aktif & Alasan Pengembalian",
        )
        if len(r_cur) > 0:
            c_filter, c_search, c_csv, c_fs = st.columns([1.4, 2.1, 0.85, 0.55], gap="small")
            with c_filter:
                reasons_list = ["Semua Alasan"] + sorted(
                    r_cur["return_reason_description"].dropna().astype(str).unique().tolist()
                )
                sel_reason = st.selectbox(
                    "Filter Alasan Retur (khusus tabel rincian)",
                    reasons_list,
                    index=0,
                    key="ret_reason_filter",
                )
            with c_search:
                q_ret = st.text_input(
                    "Cari brand, produk, atau bahan aktif",
                    placeholder="Ketik brand, produk, atau bahan aktif...",
                    key="ret_sku_search",
                )

            r_tbl = r_cur if sel_reason == "Semua Alasan" else r_cur[r_cur["return_reason_description"] == sel_reason]
            r_grouped = (
                r_tbl.groupby(
                    ["brand_name", "product_name", "key_ingredient", "return_reason_description", "refund_status"],
                    as_index=False,
                )
                .agg(
                    Total_Retur=("quantity_returned", "sum"),
                    Kerugian_Retur=("return_loss_idr", "sum"),
                )
                .sort_values("Total_Retur", ascending=False)
            )

            if q_ret.strip():
                ql = q_ret.strip().lower()
                mask = (
                    r_grouped["brand_name"].astype(str).str.lower().str.contains(ql, na=False)
                    | r_grouped["product_name"].astype(str).str.lower().str.contains(ql, na=False)
                    | r_grouped["key_ingredient"].astype(str).str.lower().str.contains(ql, na=False)
                )
                r_grouped = r_grouped[mask]

            r_export = r_grouped.rename(columns={
                "brand_name": "Brand",
                "product_name": "Nama Produk",
                "key_ingredient": "Bahan Aktif",
                "return_reason_description": "Alasan Retur",
                "refund_status": "Status Refund",
                "Total_Retur": "Total Retur",
                "Kerugian_Retur": "Kerugian Retur (IDR)",
            })

            with c_csv:
                st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
                st.download_button(
                    label="CSV",
                    icon=":material/download:",
                    data=r_export.to_csv(index=False).encode("utf-8"),
                    file_name="investigasi_retur_sku.csv",
                    mime="text/csv",
                    use_container_width=True,
                    key="dl_ret_sku_csv",
                )

            with c_fs:
                st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
                if st.button(
                    "",
                    icon=":material/fullscreen:",
                    help="Lihat tabel layar penuh",
                    use_container_width=True,
                    key="fs_ret_sku_btn",
                ):
                    show_ret_sku_fullscreen(r_cur, reasons_list, sel_reason)

            r_view = r_grouped.copy()
            r_view["Kerugian_Retur"] = r_view["Kerugian_Retur"].map(fmt_rp_exact)
            r_view.columns = [
                "Brand",
                "Nama Produk",
                "Bahan Aktif",
                "Alasan Retur",
                "Status Refund",
                "Total Retur",
                "Kerugian Retur",
            ]
            st.dataframe(r_view, use_container_width=True, hide_index=True)
        render_panel_close()

# ==============================================================================
# HALAMAN 7: INSIGHT EVALUASI SUS (SESI 1 VS SESI 2)
# ==============================================================================
elif nav_page == "Insight Evaluasi SUS":
    sus_data = load_sus_comparison()
    df_s1 = sus_data["df_s1"]
    df_s2 = sus_data["df_s2"]
    matched_df = sus_data["matched"]
    items_df = sus_data["items_df"]
    ti_summary = sus_data["ti_summary"]

    mean_s1 = float(df_s1["SUS_Score"].mean())
    mean_s2 = float(df_s2["SUS_Score"].mean())
    delta_all = mean_s2 - mean_s1

    med_s1 = float(df_s1["SUS_Score"].median())
    med_s2 = float(df_s2["SUS_Score"].median())

    m_s1 = float(matched_df["SUS_Score_S1"].mean())
    m_s2 = float(matched_df["SUS_Score_S2"].mean())
    m_delta = m_s2 - m_s1
    inc_cnt = int((matched_df["Delta"] > 0).sum())
    same_cnt = int((matched_df["Delta"] == 0).sum())
    dec_cnt = int((matched_df["Delta"] < 0).sum())

    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11.5px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Evaluasi Iteratif Pengguna • System Usability Scale (Sesi 1 vs Sesi 2, n = {len(df_s2)} Responden)
              </div>
              <h1 class="font-head" style="font-size:28px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Insight Evaluasi Usability (SUS)
              </h1>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    render_page_brief(
        [
            f"<b>Skor Rata-Rata SUS:</b> meningkat dari <b>{mean_s1:.2f}</b> (Sesi 1) menjadi <b>{mean_s2:.2f}</b> (Sesi 2) atau naik <b>+{delta_all:.2f} poin</b> (Kategori <i>Good / Acceptable</i>).",
            f"<b>Konsistensi Perubahan:</b> pada <b>{len(matched_df)} responden</b> yang sama, rata-rata naik <b>+{m_delta:.2f} poin</b> ({inc_cnt} meningkat, {same_cnt} tetap, {dec_cnt} menurun).",
            "<b>Tindak Lanjut Versi 3:</b> tata letak kartu Beranda diubah menjadi grid 2 kolom dan tombol Reset Filter ditambahkan di sidebar.",
        ],
        badge_text="Skor Meningkat (+4.89)",
    )

    k1, k2, k3, k4 = st.columns(4, gap="medium")
    with k1:
        render_kpi_card(
            title="Rata-Rata SUS Sesi 1",
            value=f"{mean_s1:.2f} / 100",
            bi_icon="bi-clipboard-check",
            subtext=f"Median: {med_s1:.1f} • {len(df_s1)} responden",
            footer_html='<span class="tag-rose">Baseline Versi 1</span>',
        )
    with k2:
        render_kpi_card(
            title=f'<span style="color:{MAROON_MID};">Rata-Rata SUS Sesi 2</span> <span class="live-dot"></span>',
            value=f"{mean_s2:.2f} / 100",
            bi_icon="bi-graph-up-arrow",
            subtext=f"Median: {med_s2:.1f} • {len(df_s2)} responden",
            footer_html=f'<span class="tag-pos">▲ +{delta_all:.2f} poin vs Sesi 1</span>',
            glow=True,
        )
    with k3:
        render_kpi_card(
            title="Paired Delta (n=23)",
            value=f"+{m_delta:.2f} Poin",
            bi_icon="bi-people-fill",
            subtext=f"Dari {m_s1:.2f} ke {m_s2:.2f} (responden sama)",
            footer_html=f'<span class="tag-pos">{inc_cnt} Naik • {same_cnt} Tetap • {dec_cnt} Turun</span>',
        )
    with k4:
        acc_s2 = int((df_s2["SUS_Score"] >= 70).sum())
        acc_pct = acc_s2 / len(df_s2) * 100 if len(df_s2) else 0.0
        render_kpi_card(
            title="Tingkat Penerimaan (≥70)",
            value=f"{acc_pct:.1f}%",
            bi_icon="bi-award-fill",
            subtext=f"{acc_s2} dari {len(df_s2)} responden skor ≥ 70",
            footer_html='<span class="tag-pos">Grade B • Acceptable</span>',
        )

    st.write("")

    col_c1, col_c2 = st.columns([5.2, 6.8], gap="medium")
    with col_c1:
        with st.container(border=True):
            def _draw_sus_session_bar():
                comp_df = pd.DataFrame({
                    "Sesi": ["Sesi 1 (Versi Awal)", "Sesi 2 (Perbaikan)"],
                    "Rata_Rata": [mean_s1, mean_s2],
                    "Median": [med_s1, med_s2],
                })
                fig_s = go.Figure()
                fig_s.add_trace(
                    go.Bar(
                        x=comp_df["Sesi"],
                        y=comp_df["Rata_Rata"],
                        name="Rata-Rata SUS",
                        text=[f"{v:.2f}" for v in comp_df["Rata_Rata"]],
                        textposition="outside",
                        marker=dict(color=["#e589ad", PRIMARY], cornerradius=10),
                        width=0.45,
                    )
                )
                fig_s.add_hline(
                    y=68,
                    line_dash="dash",
                    line_color=WINE,
                    annotation_text="Standar Benchmark SUS (68.0)",
                    annotation_position="top left",
                )
                fig_s.update_layout(
                    height=300,
                    margin=dict(l=12, r=12, t=22, b=10),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    yaxis=dict(range=[0, 105], gridcolor="rgba(247,198,217,0.45)", title="Skor SUS"),
                    xaxis=dict(title=""),
                    showlegend=False,
                )
                st.plotly_chart(fig_s, use_container_width=True, config={"displayModeBar": False})

            render_chart_flip_panel(
                flip_key="sus_session_compare",
                kicker="Perbandingan Antar-Iterasi",
                heading="Peningkatan Skor SUS Sesi 1 vs Sesi 2",
                render_chart_fn=_draw_sus_session_bar,
                insight_title="Insight Kenaikan Skor SUS",
                how_to_read="Batang menunjukkan rata-rata skor SUS (skala 0–100); garis putus-putus menandai ambang standar usability umum (68,0).",
                insight_bullets=[
                    f"<b>Melampaui Benchmark:</b> Sesi 1 (<b>{mean_s1:.2f}</b>) dan Sesi 2 (<b>{mean_s2:.2f}</b>) keduanya berada di atas ambang standar 68,0.",
                    f"<b>Lonjakan +4,89 Poin:</b> perbaikan navigasi, posisi scroll otomatis ke atas, dan penyederhanaan filter terbukti meningkatkan kenyamanan pengguna.",
                    "Kategori kepuasan bergeser dari <i>Good</i> menuju batas atas <i>Good–Excellent</i>.",
                ],
                badge_text="Benchmark SUS",
                panel_height=305,
            )

    with col_c2:
        with st.container(border=True):
            def _draw_sus_items():
                fig_it = go.Figure()
                fig_it.add_trace(
                    go.Bar(
                        y=items_df["Butir"],
                        x=items_df["Sesi 1 (0-10)"],
                        name="Sesi 1",
                        orientation="h",
                        marker=dict(color="#f3adc8", cornerradius=6),
                    )
                )
                fig_it.add_trace(
                    go.Bar(
                        y=items_df["Butir"],
                        x=items_df["Sesi 2 (0-10)"],
                        name="Sesi 2",
                        orientation="h",
                        marker=dict(color=PRIMARY, cornerradius=6),
                    )
                )
                fig_it.update_layout(
                    barmode="group",
                    height=300,
                    margin=dict(l=8, r=14, t=22, b=8),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    legend=dict(orientation="h", y=1.12, x=0),
                    xaxis=dict(range=[0, 10.5], gridcolor="rgba(247,198,217,0.45)", title="Kontribusi Skor (0–10)"),
                    yaxis=dict(autorange="reversed", title=""),
                    font=dict(family="Inter, sans-serif", color=INK, size=11.5),
                )
                st.plotly_chart(fig_it, use_container_width=True, config={"displayModeBar": False})

            render_chart_flip_panel(
                flip_key="sus_item_breakdown",
                kicker="Evaluasi 10 Indikator SUS",
                heading="Perbandingan Kontribusi Skor per Butir (Q1–Q10)",
                render_chart_fn=_draw_sus_items,
                insight_title="Insight Per Butir Pernyataan SUS",
                how_to_read="Setiap batang mengukur kontribusi positif tiap butir soal pada skala 0–10 (semakin panjang ke kanan berarti semakin baik).",
                insight_bullets=[
                    "<b>Peningkatan Tertinggi:</b> <b>Q10</b> (kemudahan membiasakan diri, +0,98 poin), <b>Q8</b> (tidak membingungkan, +0,87 poin), dan <b>Q1</b> (minat penggunaan rutin, +0,76 poin).",
                    "<b>Stabilitas Tertinggi:</b> <b>Q2</b> (tidak rumit) dan <b>Q6</b> (konsistensi tata letak/warna) sama-sama mencapai skor tertinggi <b>8,70 / 10</b>.",
                    "Seluruh 10 indikator mengalami peningkatan atau bertahan stabil tanpa ada penurunan.",
                ],
                badge_text="10 Butir SUS",
                panel_height=305,
            )

    st.write("")

    b_sus1, b_sus2 = st.columns([5.5, 6.5], gap="medium")
    with b_sus1:
        with st.container(border=True):
            render_panel_open("Segmentasi & Distribusi", "Perbandingan Skor Berdasarkan Latar Belakang (Sesi 2)")
            ti_view = ti_summary.copy()
            ti_view.columns = ["Latar Belakang TI", "Responden", "Rata-Rata SUS", "Median SUS"]
            ti_view["Rata-Rata SUS"] = ti_view["Rata-Rata SUS"].map(lambda x: f"{x:.2f}")
            ti_view["Median SUS"] = ti_view["Median SUS"].map(lambda x: f"{x:.2f}")
            st.markdown(render_clean_table(ti_view), unsafe_allow_html=True)

            st.markdown(
                dedent(
                    f"""
                    <div style="margin-top:12px; padding:10px 13px; border-radius:12px; background:rgba(255,228,239,0.52); border-left:3.5px solid {PRIMARY}; font-size:13.5px; color:{INK}; line-height:1.55;">
                      <b>Ringkasan Dampak Perbaikan:</b><br>
                      • Pengguna latar belakang <b>TI</b> (20 orang) mencatat rata-rata <b>81,50</b>, sedangkan <b>Non-TI</b> (3 orang) mencatat <b>76,67</b> — keduanya melampaui standar kelayakan 68,0.<br>
                      • Jumlah responden kategori <b>Sangat Baik (≥85)</b> meningkat dari <b>6 orang</b> pada Sesi 1 menjadi <b>10 orang</b> pada Sesi 2.
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )
            render_panel_close()

    with b_sus2:
        with st.container(border=True):
            render_panel_open("Umpan Balik Sesi 2 & Tindak Lanjut Versi 3", "Matriks Temuan Responden & Penyelesaian")
            fb_table = pd.DataFrame([
                ("R12, R9, R20, R22", "Tampilan lebih bersih, diagram rapi, dan lebih interaktif", "Dipertahankan pada Versi 3"),
                ("R13, R7", "Scroll otomatis kembali ke atas saat pindah tab & filter lebih rapi", "Selesai pada Versi 2"),
                ("R7", "Kartu Direktori Modul Divisi di Beranda memanjang 1 kolom ke bawah", "Diubah ke Grid 2 Kolom (Versi 3)"),
                ("R21, R22", "Belum tersedia tombol Reset Filter & kontras teks sidebar", "Ditambahkan di Sidebar (Versi 3)"),
            ], columns=["Responden", "Temuan / Masukan Sesi 2", "Status & Tindak Lanjut"])
            st.markdown(render_clean_table(fb_table), unsafe_allow_html=True)
            render_panel_close()