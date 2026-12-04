from pathlib import Path
from textwrap import dedent
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import base64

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
EMERALD = "#006c49"
SURFACE = "#fff8fb"
INK = "#1b1421"
MUTED = "#5e4b56"

# Ikon garis SVG untuk kartu & top bar
ICONS = {
    "spa": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3c2.8 3.2 4 6.2 4 9a4 4 0 0 1-8 0c0-2.8 1.2-5.8 4-9Z"/><path d="M5 14c-1.8 0-3 1.2-3 2.8 0 2.2 2.7 3.2 6 3.2h8c3.3 0 6-1 6-3.2 0-1.6-1.2-2.8-3-2.8"/></svg>',
    "payments": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="3"/><line x1="2" y1="10" x2="22" y2="10"/><line x1="6" y1="15" x2="10" y2="15"/></svg>',
    "profit": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>',
    "orders": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>',
    "margin": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 3v9l6.5 3.8"/></svg>',
    "users": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "star": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
    "shield": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/></svg>',
    "alert": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0Z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>',
    "box": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>',
    "calendar": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>',
    "spark": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3 1.9 4.6L18.5 9.5l-4.6 1.9L12 16l-1.9-4.6L5.5 9.5l4.6-1.9L12 3Z"/></svg>',
}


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

def render_clean_table(df):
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

# dedent memastikan tidak ada indentasi >= 4 spasi yang memicu code block Markdown
css_path = Path(__file__).parent / ".streamlit" / "style.css"
css_text = css_path.read_text(encoding="utf-8") if css_path.exists() else ""

if css_text:
    st.markdown(f"<style>{css_text}</style>", unsafe_allow_html=True)

st.markdown(
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">'
    '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">'
    "<style>"
    "div.nav-active-marker + div button {"
    "background: linear-gradient(135deg, #591632 0%, #b8336a 100%) !important;"
    "color: #ffffff !important;"
    "border-color: #591632 !important;"
    "}"
    "</style>",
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
        f'<div style="font-size:11.5px; color:{MUTED}; margin-bottom:10px; line-height:1.4;">{subtext}</div>'
        if subtext
        else ""
    )
    html = dedent(
        f"""
        <div style="
            background:{bg};
            border:1px solid {border_c};
            border-radius:18px;
            padding:18px 18px 15px 18px;
            box-shadow:0 12px 26px -10px rgba(184, 51, 106, 0.16), inset 0 1px 0 rgba(255,255,255,0.9);
            margin-bottom:4px;
        ">
          <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:10px;">
            <span style="font-size:11px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">{title}</span>
            <div style="width:34px; height:34px; border-radius:10px; background:rgba(247,198,217,0.48); color:{PRIMARY}; display:flex; align-items:center; justify-content:center;">
              <i class="bi {bi_icon}" style="font-size:17px;"></i>
            </div>
          </div>
          <div style="font-family:'Plus Jakarta Sans', sans-serif; font-size:25px; font-weight:800; color:{INK}; letter-spacing:-0.02em; line-height:1.15; margin-bottom:8px;">
            {value}
          </div>
          {sub_html}
          <div style="border-top:1px solid rgba(247,198,217,0.75); padding-top:9px; display:flex; align-items:center; justify-content:space-between; gap:8px; font-size:11.5px;">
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
          <div style="font-size:10.5px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">{kicker}</div>
          <div style="font-family:'Plus Jakarta Sans', sans-serif; font-size:17px; font-weight:700; color:{INK}; margin:2px 0 6px 0;">{heading}</div>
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
                <div style="display:flex; align-items:flex-start; gap:8px; line-height:1.55; font-size:12.5px;">
                  <i class="bi bi-info-circle-fill" style="color:{PRIMARY}; font-size:15px; margin-top:2px;"></i>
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

@st.dialog("Panduan Lengkap Portal & Kamus Istilah Bisnis", width="large")
def show_full_guide():
    tab1, tab2, tab3 = st.tabs(["Cara Menggunakan Portal", "Kamus Metrik & Istilah", "Panduan Per Divisi"])

    with tab1:
        st.markdown(
            """
            1. **Atur Filter Periode Global (Panel Kiri):** Pilih **Tahun**, **Bulan**, dan **Kanal Penjualan** (*Website*, *Mobile App*, atau *Marketplace*). Seluruh kartu ringkasan, grafik, dan tabel akan otomatis menyesuaikan filter ini.
            2. **Pilih Ruang Kerja Divisi:** Gunakan menu navigasi di sidebar atau klik tombol **Buka Halaman** pada kartu modul di halaman Beranda.
            3. **Filter & Pencarian Tabel:** Pada tabel rincian (Produk Terlaris, Kinerja Brand, Laba Rugi Kategori, dan Daftar Retur), gunakan kotak pencarian untuk menyaring data, tombol **CSV** untuk mengunduh laporan ke Excel, serta tombol **Layar Penuh** untuk tampilan tabel yang lebih luas.
            4. **Eksplorasi Grafik:** Arahkan kursor (*hover*) ke titik atau batang grafik untuk melihat angka presisi per periode atau kategori.
            """
        )

    with tab2:
        kamus_df = pd.DataFrame([
            ("Penjualan Kotor (Gross Sales)", "Total nilai transaksi sebelum dikurangi potongan diskon promo."),
            ("Penjualan Bersih (Net Sales)", "Total pendapatan bersih yang diterima setelah dikurangi diskon promo."),
            ("HPP (Harga Pokok Penjualan)", "Biaya langsung produksi atau pengadaan barang yang terjual (sebelumnya tertulis COGS)."),
            ("Laba Bersih (Net Profit)", "Keuntungan bersih setelah Penjualan Bersih dikurangi HPP."),
            ("Margin Laba Bersih (%)", "Persentase keuntungan bersih dibandingkan Penjualan Bersih (Laba Bersih ÷ Penjualan Bersih × 100%)."),
            ("Rata-Rata Nilai Pesanan (AOV)", "Rata-rata nominal belanja per transaksi pesanan (Penjualan Bersih ÷ Jumlah Pesanan)."),
            ("Skor Kepuasan Pelanggan (CSAT)", "Rata-rata penilaian ulasan pelanggan pada skala 1,0 hingga 5,0 bintang."),
            ("Tingkat Retur (Return Rate)", "Persentase unit barang yang dikembalikan dibanding total unit terjual (batas toleransi < 5,0%)."),
            ("Saluran Akuisisi", "Sumber pertama kali pelanggan mengenal PureGlow Beauty (misalnya Google Search, Instagram, YouTube)."),
        ], columns=["Istilah", "Penjelasan"])
        st.dataframe(kamus_df, use_container_width=True, hide_index=True)

    with tab3:
        st.markdown(
            """
            * **Ringkasan Eksekutif (Direksi & Manajemen):** Memantau capaian penjualan bersih, laba bersih, tren bulanan, dan peringatan operasional utama.
            * **Penjualan & Marketplace (Divisi Sales):** Mengevaluasi kontribusi tiap kanal penjualan, metode pembayaran favorit, pola hari ramai transaksi, dan 10 produk terlaris.
            * **Analitik Pelanggan (Divisi Marketing):** Menganalisis segmen pekerjaan pelanggan, efektivitas saluran akuisisi, serta sebaran rating ulasan.
            * **Keuangan & Profitabilitas (Divisi Finance):** Membedah alur pembentukan laba bersih (*waterfall*) dan margin keuntungan per kategori produk.
            * **Retur Produk & Kendali Mutu (Divisi Operations & QC):** Melacak tingkat pengembalian barang, alasan retur terbesar, serta detail SKU dan bahan aktif yang bermasalah.
            """
        )

st.markdown(
    """
    <style>
    @keyframes floatSoft {
      0%, 100% { transform: translateY(0px); }
      50% { transform: translateY(-5px); }
    }
    [class*="st-key-nav_active_"] button {
        background: linear-gradient(135deg, #591632 0%, #b8336a 100%) !important;
        color: #ffffff !important;
        border: 1px solid #591632 !important;
        font-weight: 700 !important;
        box-shadow: 0 8px 18px -5px rgba(184, 51, 106, 0.42) !important;
    }
    [class*="st-key-nav_active_"] button p,
    [class*="st-key-nav_active_"] button span {
        color: #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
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


def yoy_badge(cur: float, prev: float, prev_yr: int, is_rp: bool = False, is_pp: bool = False, inverse: bool = False) -> str:
    if prev == 0 or pd.isna(prev):
        return f'<span class="tag-rose">Periode {prev_yr + 1}</span>'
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
# 3. STATE NAVIGASI & SIDEBAR DENGAN IKON BOOTSTRAP
# ==============================================================================
NAV_ITEMS = [
    ("Home", ":material/home:"),
    ("Executive Overview", ":material/monitoring:"),
    ("Sales & Marketplace", ":material/storefront:"),
    ("Customer Analytics", ":material/groups:"),
    ("Finance & Profitability", ":material/payments:"),
    ("Product Returns & QC", ":material/verified_user:"),
]
PAGES = [item[0] for item in NAV_ITEMS]

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Home"

st.markdown(
    """
    <style>
    [class*="st-key-nav_active_"] button {
        background: linear-gradient(135deg, #591632 0%, #b8336a 100%) !important;
        color: #ffffff !important;
        border: 1px solid #591632 !important;
        font-weight: 700 !important;
        box-shadow: 0 8px 18px -5px rgba(184, 51, 106, 0.42) !important;
    }
    [class*="st-key-nav_active_"] button p,
    [class*="st-key-nav_active_"] button span {
        color: #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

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

    years = sorted([y for y in df_sales_all["year"].unique() if y > 0], reverse=True) or [2025]
    default_yr_idx = years.index(2025) if 2025 in years else 0
    sel_year = st.selectbox("Select Period (Tahun)", years, index=default_yr_idx)
    sel_month = st.selectbox("Pilih Bulan", ["All Months (Consolidated)"] + MONTH_ORDER, index=0)

    all_channels = sorted(df_sales_all["sales_channel_name"].dropna().unique().tolist())
    sel_channels = st.multiselect("Kanal Penjualan", all_channels, default=all_channels)

    st.markdown(
        dedent(
            f"""
            <div class="sb-meta">
              <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:5px;">
                <span style="font-weight:700; color:#1b1421; font-size:11px;"><i class="bi bi-database-check" style="color:{PRIMARY}; margin-right:4px;"></i>PT PUREGLOW BEAUTY</span>
                <span style="background:rgba(0,108,73,0.12); color:#006c49; font-size:10px; font-weight:700; padding:2px 7px; border-radius:999px;">ETL Ready</span>
              </div>
              <div>Single Source of Truth: Website, Mobile App &amp; Marketplace</div>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )


def filter_period(df: pd.DataFrame, yr: int, mo: str, apply_channel: bool = False) -> pd.DataFrame:
    sub = df[df["year"] == yr].copy()
    if mo != "All Months (Consolidated)":
        sub = sub[sub["month_name"] == mo]
    if apply_channel and "sales_channel_name" in sub.columns and sel_channels:
        sub = sub[sub["sales_channel_name"].isin(sel_channels)]
    return sub


period_label = f"FY {sel_year}" + (f" • {sel_month}" if sel_month != "All Months (Consolidated)" else " • Full Year")
s_cur = filter_period(df_sales_all, sel_year, sel_month, apply_channel=True)
s_prev = filter_period(df_sales_all, sel_year - 1, sel_month, apply_channel=True)
s_yr = df_sales_all[(df_sales_all["year"] == sel_year) & (df_sales_all["sales_channel_name"].isin(sel_channels or all_channels))].copy()

r_cur = filter_period(df_returns_all, sel_year, sel_month)
r_prev = filter_period(df_returns_all, sel_year - 1, sel_month)

rev_cur = filter_period(df_reviews_all, sel_year, sel_month)
rev_prev = filter_period(df_reviews_all, sel_year - 1, sel_month)

nav_page = st.session_state["nav_page"]

# ==============================================================================
# HALAMAN 1: HOME
# ==============================================================================
if nav_page == "Home":
    st.markdown(
        dedent(
            f"""
            <div class="hero-banner">
              <span style="display:inline-flex; align-items:center; gap:6px; background:#b8336a; color:#ffffff; font-size:10.5px; font-weight:700; letter-spacing:0.06em; padding:4px 11px; border-radius:999px; margin-bottom:10px;">
                <i class="bi bi-stars"></i> PORTAL LAPORAN KINERJA &amp; ANALITIK BISNIS
              </span>
              <h1 class="font-head" style="font-size:27px; font-weight:800; letter-spacing:-0.02em; line-height:1.25; margin:0 0 8px 0; color:{MAROON_DEEP};">
                Laporan Performa Bisnis PT PureGlow Beauty Indonesia
              </h1>
              <p style="font-size:13.5px; line-height:1.65; color:#3b2733; margin:0 0 14px 0;">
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

    row1 = st.columns(3, gap="medium")
    cards_info = [
        (
            row1[0],
            "Executive Overview",
            "Direksi & Manajemen",
            "Ringkasan makro omset, laba bersih IDR, alert kritikal, tren bulanan, serta peringkat kinerja brand.",
            f"Net Profit: {fmt_rp(net_prof_v)}",
            f"Margin {margin_v:.1f}%",
            "bi-graph-up-arrow",
            True,
        ),
        (
            row1[1],
            "Sales & Marketplace",
            "Divisi Sales & Channel",
            "Pemantauan perputaran omset omnichannel (Website, App, Marketplace), konversi metode bayar, dan SKU terlaris.",
            f"Kanal Utama: {top_chan}",
            f"{top_chan_pct:.1f}% Omset",
            "bi-shop",
            False,
        ),
        (
            row1[2],
            "Customer Analytics",
            "Divisi Marketing & Brand",
            "Segmentasi demografi pekerjaan pelanggan, efektivitas saluran akuisisi (IG/YT/Google), dan sentimen ulasan.",
            f"CSAT Rating: {avg_rating:.2f}/5.0",
            f"{len(rev_cur)} Ulasan",
            "bi-people-fill",
            False,
        ),
    ]

    for col_box, target_pg, role_lbl, desc, metric_txt, badge_txt, bi_cls, glow in cards_info:
        with col_box:
            glow_cls = "glass-kpi glass-kpi-glow" if glow else "glass-kpi"
            st.markdown(
                dedent(
                    f"""
                    <div class="{glow_cls}">
                      <div class="kpi-head">
                        <span class="tag-rose">{role_lbl}</span>
                        <div class="kpi-icon-box"><i class="bi {bi_cls}" style="font-size:17px;"></i></div>
                      </div>
                      <div class="font-head" style="font-size:18px; font-weight:800; color:{INK}; margin-bottom:6px;">{target_pg}</div>
                      <div style="font-size:12.5px; color:{MUTED}; line-height:1.5; min-height:56px; margin-bottom:12px;">{desc}</div>
                      <div class="kpi-footer">
                        <span style="font-weight:700; font-size:12.5px; color:{INK};">{metric_txt}</span>
                        <span class="tag-pos">{badge_txt}</span>
                      </div>
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )
            if st.button(f"Buka {target_pg} →", key=f"btn_{target_pg}", use_container_width=True):
                st.session_state["nav_page"] = target_pg
                st.rerun()

    st.write("")
    row2 = st.columns([4, 4, 4], gap="medium")
    cards_row2 = [
        (
            row2[0],
            "Finance & Profitability",
            "Divisi Keuangan & Akuntansi",
            "Evaluasi laba bersih riil Rupiah setelah potong diskon promo dan HPP per kategori produk.",
            f"Penjualan Bersih: {fmt_rp(net_sales_v)}",
            f"HPP: {fmt_rp(s_cur['total_cost_idr'].sum())}",
            "bi-wallet2",
        ),
        (
            row2[1],
            "Product Returns & QC",
            "Divisi Operasional & Kendali Mutu",
            "Pemantauan persentase retur, investigasi kerusakan kemasan, dan klaim logistik.",
            f"Tingkat Retur: {ret_rate:.2f}%",
            f"{int(tot_ret_qty)} Barang Retur",
            "bi-shield-check",
        ),
    ]

    for col_box, target_pg, role_lbl, desc, metric_txt, badge_txt, bi_cls in cards_row2:
        with col_box:
            st.markdown(
                dedent(
                    f"""
                    <div class="glass-kpi" style="display:flex; flex-direction:column; justify-content:space-between; min-height:225px;">
                      <div>
                        <div class="kpi-head">
                          <span class="tag-rose">{role_lbl}</span>
                          <div class="kpi-icon-box"><i class="bi {bi_cls}" style="font-size:17px;"></i></div>
                        </div>
                        <div class="font-head" style="font-size:18px; font-weight:800; color:{INK}; margin-bottom:6px;">{target_pg}</div>
                        <div style="font-size:12.5px; color:{MUTED}; line-height:1.5; margin-bottom:12px;">{desc}</div>
                      </div>
                      <div class="kpi-footer">
                        <span style="font-weight:700; font-size:12.5px; color:{INK};">{metric_txt}</span>
                        <span class="tag-rose">{badge_txt}</span>
                      </div>
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )
            if st.button(f"Buka {target_pg} →", key=f"btn_{target_pg}", use_container_width=True):
                st.session_state["nav_page"] = target_pg
                st.rerun()

    with row2[2]:
        st.markdown(
            dedent(
                f"""
                <div class="glass-kpi" style="display:flex; flex-direction:column; justify-content:space-between; min-height:225px;">
                  <div>
                    <div class="kpi-head">
                      <span class="tag-rose">Panduan Cepat</span>
                      <div class="kpi-icon-box"><i class="bi bi-compass" style="font-size:17px;"></i></div>
                    </div>
                    <div class="font-head" style="font-size:16.5px; font-weight:800; color:{INK}; line-height:1.3; margin-bottom:8px;">Cara Menggunakan Dasbor</div>
                    <div style="font-size:12px; color:{MUTED}; line-height:1.55;">
                      <b>1. Saringan Global:</b> Pilih Tahun, Bulan &amp; Kanal di kiri.<br>
                      <b>2. Modul Divisi:</b> Klik kartu atau menu navigasi.<br>
                      <b>3. Tabel &amp; Grafik:</b> Arahkan kursor, cari, unduh CSV, atau buka layar penuh.
                    </div>
                  </div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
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
                    <div class="prod-card" style="display:flex; flex-direction:column; justify-content:space-between; min-height:300px;">
                      <div>
                        {media_html}
                        <div style="margin-top:6px;"><span class="tag-rose">{cat_lbl}</span></div>
                        <div class="font-head" style="font-size:14.5px; font-weight:800; color:{INK}; margin:8px 0 4px 0; line-height:1.3;">{title}</div>
                        <div style="font-size:11.5px; color:{MUTED}; line-height:1.45;">{desc}</div>
                      </div>
                      <div style="margin-top:12px; padding-top:8px; border-top:1px solid rgba(247,198,217,0.6); font-weight:800; color:{PRIMARY}; font-size:14px;">
                        {price_text}
                      </div>
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )

# ==============================================================================
# HALAMAN 2: EXECUTIVE OVERVIEW
# ==============================================================================
elif nav_page == "Executive Overview":
    scope_pill = st.pills(
        "Scope",
        ["All Months", "Q1", "Q2", "Q3", "Q4"],
        default="All Months",
        label_visibility="collapsed",
    )

    df_cur = s_cur.copy()
    df_prev = s_prev.copy()
    if sel_month == "All Months (Consolidated)":
        quarter_ranges = {
            "Q1": (1, 3),
            "Q2": (4, 6),
            "Q3": (7, 9),
            "Q4": (10, 12),
        }
        if scope_pill in quarter_ranges:
            m_start, m_end = quarter_ranges[scope_pill]
            df_cur = df_cur[df_cur["month_number"].between(m_start, m_end)]
            df_prev = df_prev[df_prev["month_number"].between(m_start, m_end)]

    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Direksi &amp; Manajemen Eksekutif • {period_label}
              </div>
              <h1 class="font-head" style="font-size:27px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Executive Overview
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
            footer_html=yoy_badge(net_cur, net_prev, sel_year - 1, is_rp=True),
        )
    with c2:
        render_kpi_card(
            title=f'<span style="color:{MAROON_MID};">Laba Bersih</span> <span class="live-dot"></span>',
            value=fmt_rp(prof_cur),
            bi_icon="bi-graph-up-arrow",
            footer_html=yoy_badge(prof_cur, prof_prev, sel_year - 1, is_rp=True),
            glow=True,
        )
    with c3:
        render_kpi_card(
            title="Pesanan Selesai",
            value=f"{ord_cur:,}",
            bi_icon="bi-bag-check",
            footer_html=yoy_badge(ord_cur, ord_prev, sel_year - 1),
        )
    with c4:
        render_kpi_card(
            title="Margin Laba Bersih",
            value=f"{margin_cur:.2f}%",
            bi_icon="bi-pie-chart-fill",
            footer_html=yoy_badge(margin_cur, margin_prev, sel_year - 1, is_pp=True),
        )

    st.write("")

    left_col, right_col = st.columns([8, 4], gap="medium")
    with left_col:
        with st.container(border=True):
            render_panel_open("Tren Bulanan", "Net Sales & Net Profit (IDR)")
            series_opt = st.segmented_control(
                "Seri",
                ["Net Sales & Net Profit", "Net Sales", "Net Profit"],
                default="Net Sales & Net Profit",
                label_visibility="collapsed",
            )
            if len(s_yr) > 0:
                m_df = s_yr.groupby("month_name", as_index=False).agg(
                    net=("net_sales_idr", "sum"), profit=("net_profit_idr", "sum")
                )
                m_df["month_name"] = pd.Categorical(
                    m_df["month_name"], categories=MONTH_ORDER, ordered=True
                )
                m_df = m_df.sort_values("month_name")

                fig_line = go.Figure()
                if series_opt in ("Net Sales & Net Profit", "Net Sales"):
                    fig_line.add_trace(
                        go.Scatter(
                            x=m_df["month_name"],
                            y=m_df["net"],
                            name="Net Sales",
                            mode="lines+markers",
                            line=dict(color=PRIMARY, width=3, shape="spline"),
                            marker=dict(
                                size=7,
                                color="#ffffff",
                                line=dict(color=PRIMARY, width=2.5),
                            ),
                            fill="tozeroy",
                            fillcolor="rgba(247, 198, 217, 0.35)",
                            hovertemplate="<b>%{x}</b><br>Net Sales: Rp%{y:,.0f}<extra></extra>",
                        )
                    )
                if series_opt in ("Net Sales & Net Profit", "Net Profit"):
                    fig_line.add_trace(
                        go.Scatter(
                            x=m_df["month_name"],
                            y=m_df["profit"],
                            name="Net Profit",
                            mode="lines+markers",
                            line=dict(color=EMERALD, width=2.8, shape="spline"),
                            marker=dict(
                                size=7,
                                color="#ffffff",
                                line=dict(color=EMERALD, width=2.5),
                            ),
                            fill="tozeroy",
                            fillcolor="rgba(0, 108, 73, 0.10)",
                            hovertemplate="<b>%{x}</b><br>Net Profit: Rp%{y:,.0f}<extra></extra>",
                        )
                    )
                fig_line.update_layout(
                    height=290,
                    margin=dict(l=24, r=18, t=12, b=16),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    hovermode="x unified",
                    legend=dict(orientation="h", y=1.12, x=0),
                    font=dict(family="Inter, sans-serif", color=INK, size=12),
                )
                fig_line.update_xaxes(showgrid=False)
                fig_line.update_yaxes(
                    showgrid=True,
                    gridcolor="rgba(247,198,217,0.45)",
                    tickprefix="Rp",
                    tickformat=",.0f",
                )
                st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})

    with right_col:
        with st.container(border=True):
            render_panel_open("Distribusi Kanal", "Pangsa Kanal Penjualan")
            if len(df_cur) > 0:
                ch_df = (
                    df_cur.groupby("sales_channel_name", as_index=False)["net_sales_idr"]
                    .sum()
                    .sort_values("net_sales_idr", ascending=False)
                )
                fig_pie = px.pie(
                    ch_df,
                    names="sales_channel_name",
                    values="net_sales_idr",
                    hole=0.65,
                    color_discrete_sequence=[
                        PRIMARY,
                        ROSE_SOFT,
                        EMERALD,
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
                    text=f"<b>{fmt_rp(net_cur)}</b><br><span style='font-size:10px;color:#5e4b56'>Penjualan Bersih</span>",
                    x=0.5,
                    y=0.5,
                    showarrow=False,
                    font=dict(size=14, color=INK),
                )
                fig_pie.update_layout(
                    height=320,  
                    margin=dict(l=16, r=16, t=12, b=12),
                    paper_bgcolor="rgba(0,0,0,0)",
                    showlegend=False,
                    font=dict(family="Inter, sans-serif", color=INK, size=11.5),
                )
                st.plotly_chart(
                    fig_pie,
                    use_container_width=True,
                    config={"displayModeBar": False},
                )
            render_panel_close()

    st.write("")

    b_left, b_right = st.columns([5, 7], gap="medium")
    with b_left:
        with st.container(border=True):
            render_panel_open(
                "Produk Unggulan",
                f'<i class="bi bi-award-fill" style="color:{PRIMARY}; margin-right:6px;"></i>Hero SKU',
            )
            if len(df_cur) > 0:
                sku_df = (
                    df_cur.groupby(["brand_name", "product_name", "category"], as_index=False)
                    .agg(omzet=("net_sales_idr", "sum"), qty=("quantity", "sum"))
                    .sort_values("omzet", ascending=False)
                )
                top = sku_df.iloc[0]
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
                    'style="width:104px; height:104px; object-fit:contain; '
                    'border-radius:14px; background:#ffffff; padding:6px; '
                    'border:1px solid rgba(184,51,106,0.18); box-shadow:0 6px 14px -6px rgba(184,51,106,0.18);" />'
                    if hero_uri
                    else f'<div class="prod-svg-wrap">{product_illustration_svg(cat_var)}</div>'
                )
                st.markdown(
                    dedent(
                        f"""
                        <div style="min-height:225px; display:flex; flex-direction:column; justify-content:space-between; background:linear-gradient(135deg, rgba(255,228,239,0.65), rgba(255,255,255,0.94)); border:1px solid rgba(247,198,217,0.9); border-radius:16px; padding:16px;">
                            <div style="display:flex; align-items:center; justify-content:space-between; gap:12px;">
                                <div style="min-width:0;">
                                    <span class="tag-rose">{top['brand_name']}</span>
                                    <div class="font-head" style="font-size:17px; font-weight:800; color:{INK}; margin:8px 0 4px 0; line-height:1.25;">{top['product_name']}</div>
                                    <div style="font-size:12px; color:{MUTED};">Kategori: <b style="color:{INK};">{top['category']}</b> • Rata-rata <b style="color:{INK};">{fmt_rp(avg_unit_rp)}</b>/unit</div>
                                    </div>
                                {hero_visual}
                            </div>
                                <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin-top:16px; padding-top:12px; border-top:1px solid rgba(247,198,217,0.75);">
                                <div><div style="font-size:11px; color:{MUTED};">Omzet SKU</div><div class="font-head" style="font-size:15px; font-weight:800; color:{PRIMARY};">{fmt_rp(top['omzet'])}</div></div>
                                <div><div style="font-size:11px; color:{MUTED};">Terjual</div><div class="font-head" style="font-size:15px; font-weight:800; color:{INK};">{int(top['qty']):,} Unit</div></div>
                                <div><div style="font-size:11px; color:{MUTED};">Share</div><div class="font-head" style="font-size:15px; font-weight:800; color:{EMERALD};">{share:.1f}%</div></div>
                            </div>
                        </div>
                        """
                    ).strip(),
                    unsafe_allow_html=True,
                )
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

                st.dataframe(brand_view, use_container_width=True, hide_index=True, height=155)
            render_panel_close()

# ==============================================================================
# HALAMAN 3: SALES & MARKETPLACE
# ==============================================================================
elif nav_page == "Sales & Marketplace":
    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Tim Divisi Sales &amp; Channel Manager • {period_label}
              </div>
              <h1 class="font-head" style="font-size:27px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Sales &amp; Marketplace Analytics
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
            footer_html=yoy_badge(tot_qty, tot_qty_prev, sel_year - 1),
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
            footer_html=yoy_badge(aov_cur, aov_prev, sel_year - 1, is_rp=True),
        )

    st.write("")

    g1, g2 = st.columns([7, 5], gap="medium")
    with g1:
        with st.container(border=True):
            render_panel_open(
                "Pergerakan Omnichannel", "Tren Penjualan Bulanan per Kanal"
            )
            if len(s_yr) > 0:
                ch_m = s_yr.groupby(
                    ["month_name", "sales_channel_name"], as_index=False
                )["net_sales_idr"].sum()
                ch_m["month_name"] = pd.Categorical(
                    ch_m["month_name"], categories=MONTH_ORDER, ordered=True
                )
                ch_m = ch_m.sort_values("month_name")
                ch_m["month_short"] = ch_m["month_name"].astype(str).str[:3]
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
            render_panel_close()

    with g2:
        with st.container(border=True):
            render_panel_open(
                "Preferensi Transaksi", "Distribusi Metode Pembayaran"
            )
            if len(s_cur) > 0:
                pay_df = (
                    s_cur.groupby("payment_method_name", as_index=False)["net_sales_idr"]
                    .sum()
                    .sort_values("net_sales_idr", ascending=True)
                )
                pay_df["label_singkat"] = pay_df["net_sales_idr"].map(fmt_rp)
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
            render_panel_close()

    st.write("")

    b1, b2 = st.columns([5, 7], gap="medium")
    with b1:
        with st.container(border=True):
            render_panel_open("Seasonality Mingguan", "Tren Penjualan per Hari")
            if len(s_cur) > 0:
                day_df = s_cur.groupby("day_name", as_index=False)["net_sales_idr"].sum()
                day_df["day_name"] = pd.Categorical(
                    day_df["day_name"], categories=DAY_ORDER, ordered=True
                )
                day_df = day_df.sort_values("day_name")
                fig_day = go.Figure(
                    go.Scatter(
                        x=day_df["day_name"],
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
            render_panel_close()

    with b2:
        with st.container(border=True):
            render_panel_open("Produk Terlaris", "Rincian Top 10 Produk Terlaris")
            if len(s_cur) > 0:
                st.markdown(
                    """
                    <style>
                    [data-testid="stElementToolbar"] {
                        display: none !important;
                    }
                    /* Styling tombol Download CSV warna hijau khas Excel */
                    div[data-testid="stDownloadButton"] > button {
                        background-color: #107C41 !important;
                        color: #ffffff !important;
                        border: 1px solid #0d6635 !important;
                        border-radius: 10px !important;
                        font-weight: 600 !important;
                        transition: all 0.18s ease !important;
                    }
                    div[data-testid="stDownloadButton"] > button:hover {
                        background-color: #0d6635 !important;
                        border-color: #0a522a !important;
                        color: #ffffff !important;
                    }
                    div[data-testid="stDownloadButton"] > button p,
                    div[data-testid="stDownloadButton"] > button span {
                        color: #ffffff !important;
                    }
                    </style>
                    """,
                    unsafe_allow_html=True,
                )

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
                        "Net_Sales": "Net Sales",
                    }
                )
                top10_view = top10_export.copy()
                top10_view["Net Sales"] = top10_view["Net Sales"].map(fmt_rp_exact)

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
# HALAMAN 4: CUSTOMER ANALYTICS
# ==============================================================================
elif nav_page == "Customer Analytics":
    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Tim Divisi Marketing &amp; Brand Manager • {period_label}
              </div>
              <h1 class="font-head" style="font-size:27px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Customer Demographics &amp; Product Reviews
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
                  <div class="kpi-footer">{yoy_badge(tot_rev, tot_rev_prev, sel_year - 1)}</div>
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
                  <div class="kpi-value" style="font-size:21px;">{top_occ}</div>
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
            render_panel_open("Segmentasi Pekerjaan & Gender", "Perincian Demografi Pembelian")
            if len(s_cur) > 0:
                demo_df = s_cur.groupby(["occupation", "gender"], as_index=False)["quantity"].sum()
                fig_demo = px.bar(
                    demo_df, x="quantity", y="occupation", color="gender", barmode="group", orientation="h",
                    color_discrete_sequence=[PRIMARY, "#e589ad", "#8c5e68"],
                    labels={"quantity": "Total Unit", "occupation": "", "gender": "Gender"},
                )
                fig_demo.update_layout(
                    height=295,
                    margin=dict(l=6, r=8, t=28, b=8),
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
                fig_demo.update_xaxes(gridcolor="rgba(247,198,217,0.45)")
                st.plotly_chart(
                       fig_demo,
                       use_container_width=True,
                       config={"displayModeBar": False},
                    )
            render_panel_close()

    with m2:
        with st.container(border=True):
            render_panel_open("Sentimen Kepuasan", "Distribusi Rating Bintang")
            if tot_rev > 0:
                rt_df = rev_cur.groupby("rating", as_index=False).size().rename(columns={"size": "jumlah"}).sort_values("rating", ascending=False)
                rt_df["label"] = rt_df["rating"].astype(str) + " Bintang"
                fig_rt = px.pie(rt_df, names="label", values="jumlah", hole=0.62, color_discrete_sequence=[ROSE_SOFT, "#d97b9c", "#7b3543", EMERALD, "#6ee7b7"])
                fig_rt.add_annotation(text=f"<b>{csat_avg:.2f}</b><br><span style='font-size:10px;color:#5e4b56'>Rata-rata</span>", x=0.5, y=0.5, showarrow=False, font=dict(size=15, color=INK))
                fig_rt.update_layout(height=295, margin=dict(l=6, r=6, t=10, b=6), paper_bgcolor="rgba(0,0,0,0)")
                st.plotly_chart(
                    fig_rt,
                    use_container_width=True,
                    config={"displayModeBar": False},
                )
            render_panel_close()

    st.write("")

    t1, t2 = st.columns([6, 6], gap="medium")
    with t1:
        with st.container(border=True):
            render_panel_open("Efektivitas Akuisisi Pemasaran", "Omset & Pembeli per Saluran Akuisisi")
            st.markdown('<div class="pg-eq-row"></div>', unsafe_allow_html=True)
            if len(s_cur) > 0:
                acq_df = (
                    s_cur.groupby("acquisition_channel", as_index=False)
                    .agg(Pembeli=("customer_key", "nunique"), Net_Sales=("net_sales_idr", "sum"), Net_Profit=("net_profit_idr", "sum"))
                    .sort_values("Net_Sales", ascending=False)
                )
                acq_df["Net_Sales"] = acq_df["Net_Sales"].map(fmt_rp_exact)
                acq_df["Net_Profit"] = acq_df["Net_Profit"].map(fmt_rp_exact)
                acq_df.columns = ["Saluran Akuisisi", "Pembeli Unik", "Net Sales", "Net Profit"]
                st.markdown(render_clean_table(acq_df), unsafe_allow_html=True)
            render_panel_close()

    with t2:
        with st.container(border=True):
            render_panel_open("Kepuasan per Segmen", "Rating Berdasarkan Pekerjaan")
            st.markdown('<div class="pg-eq-row"></div>', unsafe_allow_html=True)
            if tot_rev > 0:
                occ_rt = (
                    rev_cur.groupby("occupation", as_index=False)
                    .agg(Total_Ulasan=("review_id", "count"), Rata_Rating=("rating", "mean"))
                    .sort_values("Total_Ulasan", ascending=False)
                )
                occ_rt["Rata_Rating"] = occ_rt["Rata_Rating"].map(lambda x: f"{x:.2f} / 5.0")
                occ_rt.columns = ["Pekerjaan", "Total Ulasan", "Rata-rata Rating"]
                st.markdown(render_clean_table(occ_rt), unsafe_allow_html=True)
            render_panel_close()

# ==============================================================================
# HALAMAN 5: FINANCE & PROFITABILITY
# ==============================================================================
elif nav_page == "Finance & Profitability":
    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Tim Divisi Keuangan &amp; CFO • {period_label}
              </div>
              <h1 class="font-head" style="font-size:27px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Finance &amp; Profitability (IDR)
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
                  <div class="kpi-footer">{yoy_badge(gross_c, gross_p, sel_year - 1, is_rp=True)}</div>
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
                  <div class="kpi-footer">{yoy_badge(cogs_c, cogs_p, sel_year - 1, is_rp=True, inverse=True)}</div>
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
                  <div class="kpi-footer">{yoy_badge(prof_c, prof_p, sel_year - 1, is_rp=True)}</div>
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
                  <div class="kpi-footer">{yoy_badge(margin_c, margin_p, sel_year - 1, is_pp=True)}</div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )

    st.write("")

    w1, w2 = st.columns([6, 6], gap="medium")
    with w1:
        with st.container(border=True):
            render_panel_open("Alur Laba Rugi", "Alur Laba Bersih (Gross → Diskon → HPP → Net Profit)")
            fig_wf = go.Figure(go.Waterfall(
                orientation="v",
                measure=["relative", "relative", "relative", "total"],
                x=["Gross Sales", "Diskon Promo", "Total HPP (COGS)", "Net Profit"],
                y=[gross_c, -disc_c, -cogs_c, prof_c],
                text=[fmt_rp(gross_c), fmt_rp(-disc_c), fmt_rp(-cogs_c), fmt_rp(prof_c)],
                textposition="outside",
                increasing=dict(marker=dict(color="#f29cb8")),
                decreasing=dict(marker=dict(color=MAROON_DEEP)),
                totals=dict(marker=dict(color=EMERALD)),
            ))
            fig_wf.update_layout(height=305, margin=dict(l=6, r=6, t=16, b=6), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", showlegend=False)
            fig_wf.update_yaxes(gridcolor="rgba(247,198,217,0.45)", tickprefix="Rp", tickformat=",.0f")
            st.plotly_chart(fig_wf, use_container_width=True, config={"displayModeBar": False})
            render_panel_close()

    with w2:
        with st.container(border=True):
            render_panel_open("Efisiensi Margin", "Tren Margin Laba Bersih Bulanan (%)")
            if len(s_yr) > 0:
                mm = s_yr.groupby("month_name", as_index=False).agg(net=("net_sales_idr", "sum"), prof=("net_profit_idr", "sum"))
                mm["margin"] = np.where(mm["net"] > 0, mm["prof"] / mm["net"] * 100, 0.0)
                mm["month_name"] = pd.Categorical(mm["month_name"], categories=MONTH_ORDER, ordered=True)
                mm = mm.sort_values("month_name")
                fig_m = go.Figure(go.Scatter(
                    x=mm["month_name"], y=mm["margin"], mode="lines+markers",
                    line=dict(color=PRIMARY, width=3, shape="spline"),
                    marker=dict(size=7, color="#ffffff", line=dict(color=PRIMARY, width=2.5)),
                    hovertemplate="<b>%{x}</b><br>Margin Bersih: %{y:.2f}%<extra></extra>",
                ))
                fig_m.update_layout(height=305, margin=dict(l=6, r=6, t=16, b=6), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
                fig_m.update_yaxes(gridcolor="rgba(247,198,217,0.45)", ticksuffix="%")
                st.plotly_chart(fig_m, use_container_width=True, config={"displayModeBar": False})
            render_panel_close()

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
                "Gross Sales": cat_pl["Gross_Sales"],
                "Diskon": cat_pl["Discount"],
                "Net Sales": cat_pl["Net_Sales"],
                "Total HPP (COGS)": cat_pl["Total_HPP"],
                "Net Profit": cat_pl["Net_Profit"],
                "Margin Bersih (%)": margin_vals.round(2),
            })

            cat_view = pd.DataFrame({
                "Kategori": cat_pl["category"],
                "Gross Sales": cat_pl["Gross_Sales"].map(fmt_rp_exact),
                "Diskon": cat_pl["Discount"].map(fmt_rp_exact),
                "Net Sales": cat_pl["Net_Sales"].map(fmt_rp_exact),
                "Total HPP (COGS)": cat_pl["Total_HPP"].map(fmt_rp_exact),
                "Net Profit": cat_pl["Net_Profit"].map(fmt_rp_exact),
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
                    <div style="margin-top:10px; padding:8px 12px; border-radius:10px; background:rgba(247,198,217,0.22); border-left:3px solid {PRIMARY}; font-size:11.5px; color:{MUTED}; line-height:1.45;">
                      <i class="bi bi-exclamation-circle-fill" style="color:{PRIMARY}; margin-right:5px;"></i>
                      <b>Catatan:</b> Nominal pada kolom <b>Diskon</b> bukan potongan per barang atau per pesanan, melainkan <b>akumulasi total diskon</b> dari seluruh unit terjual pada kategori tersebut sesuai filter yang aktif.
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )

        render_panel_close()

# ==============================================================================
# HALAMAN 6: PRODUCT RETURNS & QC
# ==============================================================================
elif nav_page == "Product Returns & QC":
    st.markdown(
        dedent(
            f"""
            <div style="margin: 2px 0 12px 0;">
              <div style="font-size:11px; font-weight:700; letter-spacing:0.06em; text-transform:uppercase; color:{MUTED};">
                Target Pengguna: Tim Divisi Operations, Logistik &amp; QC • {period_label}
              </div>
              <h1 class="font-head" style="font-size:27px; font-weight:800; letter-spacing:-0.02em; margin:2px 0 0 0; color:{INK};">
                Product Returns &amp; Operations Control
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
                  <div class="kpi-footer">{yoy_badge(tot_ret, tot_ret_prev, sel_year - 1, inverse=True)}</div>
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
            render_panel_open("Audit Kategori Skincare", "Distribusi Barang Retur per Kategori")
            if len(r_cur) > 0:
                rcat = (
                    r_cur.groupby("category", as_index=False)["quantity_returned"]
                    .sum()
                    .sort_values("quantity_returned", ascending=True)
                )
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
            render_panel_close()

    with rg2:
        with st.container(border=True):
            render_panel_open("Akar Masalah QC & Logistik", "Proporsi Alasan Retur")
            if len(r_cur) > 0:
                rreas = (
                    r_cur.groupby("return_reason_description", as_index=False)["quantity_returned"]
                    .sum()
                    .sort_values("quantity_returned", ascending=False)
                )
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
            render_panel_close()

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
