#!/usr/bin/env python3
"""
statistical_test.py — Análisis estadístico inferencial (informe v3, sección 5.6) — Integrante 5.

Entradas
  --results  CSV con una fila por expediente y columnas:
               exp_id, t_base_s, base_decision, t_proto_s, proto_decision
             (t_* en segundos; *_decision ∈ APROBADO | RECHAZADO_NO_ELEGIBLE |
              RECHAZADO_DUPLICADO | OBSERVADO_INCONSISTENTE)
  --gt       ground_truth.csv generado por generate_dataset.py
  --pii      (opcional) JSON {"tokens_pii": k, "tokens_total": N} de la auditoría de prompts

Contrastes (α = 0.05, IC 95 %)
  C1  Latencia, t de Student pareada unilateral (scipy.stats.ttest_rel, alternative='greater')
      + Shapiro-Wilk sobre las diferencias + Wilcoxon (sensibilidad) + reducción relativa R (bootstrap)
  C2  Exactitud global, McNemar pareado (statsmodels.mcnemar), H1: c > b
  C3  Sensibilidad de duplicidad, McNemar pareado sobre los duplicados reales
  C4  Exactitud global > 0.95, binomial exacta unilateral + Clopper-Pearson
  C5  Sensibilidad de duplicidad > 0.95, binomial exacta unilateral + Clopper-Pearson
  Familia Holm: C1, C2, C3, C4, C5 (R y la tasa de exclusión errónea se reportan aparte)

  --demo genera resultados SINTÉTICOS de prueba del script; la salida queda marcada
  "DATOS DEMO" y NO debe usarse en el artículo.

Uso
  python statistical_test.py --results results.csv --gt data/ground_truth.csv --pii pii.json
  python statistical_test.py --gt data/ground_truth.csv --demo
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.contingency_tables import mcnemar
from statsmodels.stats.multitest import multipletests

DECISIONES = ["APROBADO", "RECHAZADO_NO_ELEGIBLE", "RECHAZADO_DUPLICADO", "OBSERVADO_INCONSISTENTE"]


# ------------------------------------------------------------------ utilidades
def fmt_p(p: float) -> str:
    """Contenido LaTeX (sin $) del valor p exacto calculado por el software."""
    if p == 0:
        return r"{<}10^{-300}"
    if p >= 1e-4:
        return f"{p:.4f}"
    m, e = f"{p:.2e}".split("e")
    return rf"{m}\times 10^{{{int(e)}}}"


def fmt_ci(lo: float, hi: float, pct: bool = False) -> str:
    return f"[{lo*100:.2f}\\%, {hi*100:.2f}\\%]" if pct else f"[{lo:.3f}, {hi:.3f}]"


def desc(x: np.ndarray) -> dict:
    return {"media": float(np.mean(x)), "sd": float(np.std(x, ddof=1)), "mediana": float(np.median(x)),
            "p95": float(np.percentile(x, 95)), "p99": float(np.percentile(x, 99))}


def mcnemar_pareado(base_ok: np.ndarray, proto_ok: np.ndarray) -> dict:
    """b = base correcta y prototipo incorrecto; c = base incorrecta y prototipo correcto.
    H0: P(b) = P(c).  H1: c > b (unilateral)."""
    b = int(np.sum(base_ok & ~proto_ok))
    c = int(np.sum(~base_ok & proto_ok))
    tabla = [[int(np.sum(base_ok & proto_ok)), b], [c, int(np.sum(~base_ok & ~proto_ok))]]
    exacto = (b + c) < 25
    if b + c == 0:
        return {"b": b, "c": c, "exacto": exacto, "chi2": float("nan"), "p_bilateral": 1.0,
                "p_unilateral": 1.0, "nota": "sin discordancias"}
    res = mcnemar(tabla, exact=exacto, correction=True)
    p2 = float(res.pvalue)
    if exacto:
        p1 = float(stats.binomtest(c, b + c, 0.5, alternative="greater").pvalue)
        chi2 = float("nan")
    else:
        chi2 = float(res.statistic)
        p1 = p2 / 2 if c > b else 1 - p2 / 2
    return {"b": b, "c": c, "exacto": exacto, "chi2": chi2, "p_bilateral": p2, "p_unilateral": p1}


def binom_umbral(k: int, n: int, umbral: float = 0.95, alpha: float = 0.05) -> dict:
    t = stats.binomtest(k, n, umbral, alternative="greater")
    ci = stats.binomtest(k, n).proportion_ci(confidence_level=1 - alpha, method="exact")
    return {"k": k, "n": n, "prop": k / n, "p": float(t.pvalue), "ic": (float(ci.low), float(ci.high))}


def n_minimo(prop: float, umbral: float = 0.95, alpha: float = 0.05, n0: int = 50, tope: int = 5000):
    for n in range(n0, tope + 1, 10):
        k = round(prop * n)
        if stats.binomtest(k, n, umbral, alternative="greater").pvalue < alpha:
            return n
    return None


def generar_demo(gt: pd.DataFrame, seed: int = 7) -> pd.DataFrame:
    """Resultados SINTÉTICOS solo para probar el script (parámetros de las metas del informe)."""
    rng = np.random.default_rng(seed)
    n = len(gt)
    t_base = np.clip(rng.normal(870, 192, n), 120, None)
    t_proto = np.clip(rng.normal(1.24, 0.18, n), 0.3, None)
    es_dup = gt["gt_duplicado"].to_numpy() == 1
    p_base = np.where(es_dup, 0.872, 0.90)
    p_proto = np.where(es_dup, 0.98, 0.984)
    def decide(p):
        ok = rng.random(n) < p
        otras = rng.choice(DECISIONES, size=n)
        return np.where(ok, gt["gt_decision"].to_numpy(), otras)
    return pd.DataFrame({"exp_id": gt["exp_id"], "t_base_s": t_base, "base_decision": decide(p_base),
                         "t_proto_s": t_proto, "proto_decision": decide(p_proto)})


# ------------------------------------------------------------------ análisis
def analizar(df: pd.DataFrame, alpha: float, B: int, seed: int, pii: dict | None) -> dict:
    out: dict = {"n": int(len(df)), "alpha": alpha}
    rng = np.random.default_rng(seed)

    # --- C1: latencia
    tb, tp = df["t_base_s"].to_numpy(float), df["t_proto_s"].to_numpy(float)
    d = tb - tp
    t_stat, p_t = stats.ttest_rel(tb, tp, alternative="greater")
    ic = stats.t.interval(1 - alpha, len(d) - 1, loc=d.mean(), scale=stats.sem(d))
    sh = stats.shapiro(d if len(d) <= 5000 else rng.choice(d, 5000, replace=False))
    w = stats.wilcoxon(tb, tp, alternative="greater")
    idx = rng.integers(0, len(d), size=(B, len(d)))
    R = 1 - tp[idx].mean(axis=1) / tb[idx].mean(axis=1)
    R_hat = 1 - tp.mean() / tb.mean()
    r_ic = (float(np.percentile(R, 100 * alpha / 2)), float(np.percentile(R, 100 * (1 - alpha / 2))))
    out["latencia"] = {"base": desc(tb), "proto": desc(tp), "diff_media": float(d.mean()),
                       "ic_diff": (float(ic[0]), float(ic[1])), "dz": float(d.mean() / d.std(ddof=1)),
                       "t": float(t_stat), "gl": len(d) - 1, "p": float(p_t),
                       "shapiro_W": float(sh.statistic), "shapiro_p": float(sh.pvalue),
                       "wilcoxon_p": float(w.pvalue), "R": float(R_hat), "R_ic": r_ic,
                       "R_respalda_80": bool(r_ic[0] >= 0.80)}

    # --- correctitud por expediente
    base_ok = (df["base_decision"] == df["gt_decision"]).to_numpy()
    proto_ok = (df["proto_decision"] == df["gt_decision"]).to_numpy()
    dup = (df["gt_duplicado"] == 1).to_numpy()
    out["exactitud_global"] = {"base": float(base_ok.mean()), "proto": float(proto_ok.mean())}
    out["sensibilidad_dup"] = {"n_dup": int(dup.sum()), "base": float(base_ok[dup].mean()),
                               "proto": float(proto_ok[dup].mean())}

    # --- C2, C3: McNemar
    out["mcnemar_global"] = mcnemar_pareado(base_ok, proto_ok)
    out["mcnemar_dup"] = mcnemar_pareado(base_ok[dup], proto_ok[dup])

    # --- C4, C5: umbrales absolutos
    out["binom_global"] = binom_umbral(int(proto_ok.sum()), int(len(proto_ok)))
    out["binom_dup"] = binom_umbral(int(proto_ok[dup].sum()), int(dup.sum()))

    # --- Holm sobre la familia C1..C5
    familia = {"C1_latencia": p_t, "C2_mcnemar_global": out["mcnemar_global"]["p_unilateral"],
               "C3_mcnemar_dup": out["mcnemar_dup"]["p_unilateral"],
               "C4_binom_global": out["binom_global"]["p"], "C5_binom_dup": out["binom_dup"]["p"]}
    rej, p_adj, _, _ = multipletests(list(familia.values()), alpha=alpha, method="holm")
    out["holm"] = {k: {"p": float(v), "p_holm": float(pa), "rechaza_H0": bool(r)}
                   for (k, v), pa, r in zip(familia.items(), p_adj, rej)}

    # --- exploratorio: tasa de exclusión errónea (hogares elegibles = decisión correcta APROBADO)
    eleg = (df["gt_decision"] == "APROBADO").to_numpy()
    tee_b = float((df["base_decision"][eleg] != "APROBADO").mean())
    tee_p = float((df["proto_decision"][eleg] != "APROBADO").mean())
    out["tee"] = {"n_elegibles": int(eleg.sum()), "base": tee_b, "proto": tee_p,
                  "mcnemar": mcnemar_pareado(base_ok[eleg], proto_ok[eleg])}

    # --- advertencia de potencia (5.6.5)
    sd = out["sensibilidad_dup"]
    out["potencia_dup"] = {"p_binomial": out["binom_dup"]["p"],
                           "n_min_para_proporcion_observada": n_minimo(sd["proto"]) if sd["proto"] > 0.95 else None}

    # --- PII
    if pii:
        k, N = int(pii["tokens_pii"]), int(pii["tokens_total"])
        ub = float(stats.beta.ppf(1 - alpha, k + 1, N - k)) if k < N else 1.0   # Clopper-Pearson unilateral
        out["pii"] = {"k": k, "N": N, "tasa": k / N, "limite_sup_95": ub}

    # --- matrices de confusión (filas = gt, columnas = decisión)
    def cm(col):
        return pd.crosstab(df["gt_decision"], df[col]).reindex(index=DECISIONES, columns=DECISIONES, fill_value=0)
    out["confusion_base"] = cm("base_decision").to_dict()
    out["confusion_proto"] = cm("proto_decision").to_dict()
    return out


def render_md(r: dict, demo: bool) -> str:
    L, g, s = r["latencia"], r["exactitud_global"], r["sensibilidad_dup"]
    mg, md = r["mcnemar_global"], r["mcnemar_dup"]
    bg, bd = r["binom_global"], r["binom_dup"]
    def mc(m):
        chi = "exacto (binomial)" if m["exacto"] else f"$\\chi^2 = {m['chi2']:.3f}$"
        return f"{chi}, $b = {m['b']}$, $c = {m['c']}$, $p = {fmt_p(m['p_unilateral'])}$ (Test de McNemar)"
    h = r["holm"]
    md_ = []
    if demo:
        md_.append("> **DATOS DEMO — resultados sintéticos para probar el script. NO usar en el artículo.**\n")
    md_ += [
        f"## 5.6.3 Resultados inferenciales ($n = {r['n']}$, $\\alpha = {r['alpha']}$)\n",
        "| Contraste | Prueba | Estadístico y significancia | IC 95 % | $p$ ajustado (Holm) | Decisión |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
        f"| Latencia (base vs. proto) | $t$-Student pareado | $t = {L['t']:.3f}$, $gl = {L['gl']}$, $p = {fmt_p(L['p'])}$ ($t$-Student pareado) | diferencia media {fmt_ci(*L['ic_diff'])} s | ${fmt_p(h['C1_latencia']['p_holm'])}$ | {'Rechaza' if h['C1_latencia']['rechaza_H0'] else 'No rechaza'} $H_0$ |",
        f"| Reducción relativa $R \\geq 80\\%$ | *Bootstrap* percentil | $\\hat R = {L['R']*100:.2f}\\%$ | {fmt_ci(*L['R_ic'], pct=True)} | n/a | {'Respalda' if L['R_respalda_80'] else 'No respalda'} |",
        f"| Exactitud global (base vs. proto) | McNemar | {mc(mg)} | n/a | ${fmt_p(h['C2_mcnemar_global']['p_holm'])}$ | {'Rechaza' if h['C2_mcnemar_global']['rechaza_H0'] else 'No rechaza'} $H_0$ |",
        f"| Sensibilidad de duplicidad (base vs. proto) | McNemar | {mc(md)} | n/a | ${fmt_p(h['C3_mcnemar_dup']['p_holm'])}$ | {'Rechaza' if h['C3_mcnemar_dup']['rechaza_H0'] else 'No rechaza'} $H_0$ |",
        f"| Exactitud global $> 95\\%$ | Binomial exacta | $k = {bg['k']}/{bg['n']}$ ($\\hat\\pi = {bg['prop']*100:.2f}\\%$), $p = {fmt_p(bg['p'])}$ | {fmt_ci(*bg['ic'], pct=True)} | ${fmt_p(h['C4_binom_global']['p_holm'])}$ | {'Respalda' if h['C4_binom_global']['rechaza_H0'] else 'No respalda'} |",
        f"| Sensibilidad de duplicidad $> 95\\%$ | Binomial exacta | $k = {bd['k']}/{bd['n']}$ ($\\hat\\pi = {bd['prop']*100:.2f}\\%$), $p = {fmt_p(bd['p'])}$ | {fmt_ci(*bd['ic'], pct=True)} | ${fmt_p(h['C5_binom_dup']['p_holm'])}$ | {'Respalda' if h['C5_binom_dup']['rechaza_H0'] else 'No respalda'} |",
        "",
        "## 5.3 Indicadores observados\n",
        "| Indicador | Línea base | Prototipo |", "| :--- | :--- | :--- |",
        f"| $T_{{proc}}$ (s), media $\\pm$ DE | ${L['base']['media']:.2f} \\pm {L['base']['sd']:.2f}$ | ${L['proto']['media']:.2f} \\pm {L['proto']['sd']:.2f}$ |",
        f"| $T_{{proc}}$ mediana / P95 / P99 (s) | {L['base']['mediana']:.2f} / {L['base']['p95']:.2f} / {L['base']['p99']:.2f} | {L['proto']['mediana']:.2f} / {L['proto']['p95']:.2f} / {L['proto']['p99']:.2f} |",
        f"| Exactitud Global | ${g['base']*100:.1f}\\%$ | ${g['proto']*100:.1f}\\%$ |",
        f"| Sensibilidad de duplicidad ($D = {s['n_dup']}$) | ${s['base']*100:.1f}\\%$ | ${s['proto']*100:.1f}\\%$ |",
        f"| Tasa de Exclusión Errónea ($n_{{eleg}} = {r['tee']['n_elegibles']}$) | ${r['tee']['base']*100:.1f}\\%$ | ${r['tee']['proto']*100:.1f}\\%$ (McNemar exploratorio: {mc(r['tee']['mcnemar'])}) |",
    ]
    if "pii" in r:
        p = r["pii"]
        md_.append(f"| Fuga de PII | n/a | ${p['tasa']*100:.4f}\\%$ ($k = {p['k']}$ de $N = {p['N']}$); límite superior exacto 95 % $= {p['limite_sup_95']*100:.4f}\\%$ |")
    md_ += ["", "**Supuestos y sensibilidad.** "
            f"Shapiro-Wilk sobre las diferencias: $W = {L['shapiro_W']:.3f}$, $p = {fmt_p(L['shapiro_p'])}$; "
            f"Wilcoxon pareado (sensibilidad): $p = {fmt_p(L['wilcoxon_p'])}$; tamaño del efecto $d_z = {L['dz']:.2f}$."]
    pw = r["potencia_dup"]
    if bd["p"] >= r["alpha"]:
        nm = pw["n_min_para_proporcion_observada"]
        md_.append(f"\n**Advertencia de potencia (5.6.5).** Con $D = {s['n_dup']}$ duplicados, la meta $> 95\\%$ no se respalda "
                   f"($p = {fmt_p(bd['p'])}$)." + (f" Con la misma proporción observada harían falta $D \\approx {nm}$." if nm else
                   " La proporción observada no supera 95 %: aumentar $D$ no cambiaría la conclusión."))
    return "\n".join(md_) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results")
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pii")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--boot", type=int, default=10_000)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="resultados_5_6")
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()

    gt = pd.read_csv(a.gt)
    if a.demo:
        res = generar_demo(gt)
    else:
        if not a.results:
            ap.error("falta --results (o use --demo)")
        res = pd.read_csv(a.results)
        faltan = {"exp_id", "t_base_s", "base_decision", "t_proto_s", "proto_decision"} - set(res.columns)
        if faltan:
            ap.error(f"faltan columnas en --results: {sorted(faltan)}")
    df = res.merge(gt, on="exp_id", how="inner", validate="one_to_one")
    if len(df) != len(res):
        raise SystemExit(f"{len(res) - len(df)} expedientes de --results no están en el ground truth")
    pii = json.loads(Path(a.pii).read_text()) if a.pii else None

    r = analizar(df, a.alpha, a.boot, a.seed, pii)
    sufijo = "_DEMO" if a.demo else ""
    Path(f"{a.out}{sufijo}.json").write_text(json.dumps(r, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    md = render_md(r, a.demo)
    Path(f"{a.out}{sufijo}.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
