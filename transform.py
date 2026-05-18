import logging
import pandas as pd
import os

log = logging.getLogger("etl.transform")

def _drop_invalid_rows(df):
    """Hapus baris yang name atau email nya kosong"""
    before = len(df)
    df = df.dropna(subset=["name", "email"])
    if len(df) < before:
        log.warning(f"Hapus {before - len(df)} baris karena name/email kosong")
    return df


def _validate_email(df):
    """Hapus baris yang emailnya mengandung @"""
    before = len(df)
    df = df[df["email"].str.contains("@", na=False)]
    if len(df) < before:
        log.warning((f"hapus {before - len(df)} baris karena email tidak valid"))
    return df


def _validate_age(df):
    """hapus baris di luar umur 0-120 yahun"""
    before = len(df)
    df = df[df["age"].between(0,120)]
    if len(df) < before:
        log.warning(f"Hapus {before - len(df)} baris karena usia tidak valid")
    return df


def _fill_missing(df):
    """Isi nilai kosong dengan nilai defult"""
    df["city"]      = df["city"].fillna("tidak diketahui")
    df["salary"]    = df["salary"].fillna(0.0)
    return df


def _normalize_types(df):
    """normalisasi tipe data dan format string"""
    df["age"]       = df["age"].astype(int)
    df["salary"]    = df["salary"].astype(float)
    df["name"]      = df["name"].str.strip().str.title()
    df["email"]     = df["email"].str.strip().str.lower()
    df["city"]      = df["city"].str.strip().str.title()

    return df


def _remove_duplicates(df):
    """Hapus duplikat berdasafrkan email"""
    before = len(df)
    df = df.drop_duplicates(subset=["email"], keep="first")
    if len(df) < before:
        log.warning(f"Hapus {before - len(df)} baris duplikat")
    return df


def transform(df):
    log.info("Mulai transformasi data...")
    awal = len(df)

    #.pipe biar berurutan aja
    df = (
        df
        .pipe(_drop_invalid_rows)
        .pipe(_validate_email)
        .pipe(_validate_age)
        .pipe(_fill_missing)
        .pipe(_normalize_types)
        .pipe(_remove_duplicates)
        .reset_index(drop=True)
    )

    log.info(f"transform selesai: {awal} baris masuk => {len(df)} baris valid")
    return df