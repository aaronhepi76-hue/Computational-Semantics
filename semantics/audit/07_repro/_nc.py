"""Independent enumeration of the non-circularity quantities of spec 03 section 4.3 (rule NC-F), written from the
definitions in the hand-off. It does NOT import or call eval_noncircular, the clamp or pair closures of the kernel,
finite_proj_set, finite_sol_subnetwork, try_finite_eval_noncircular_answers, _intersecting_subnetwork_bg or
_intersecting_sub_bg. It uses only the IR classes and the 06_repro helpers effective_spec / eval_dag / port_values.

Definitions used (all from spec 03 section 4.3 unless stated):
  parts           E_all = Gamma + subnetwork_background + assembly_background (E names).
  factor          a connected cluster of E_all (shared ports, directly or through other parts) that contains a
                  queried E port; queried E ports = E ports whose pi definition depends on a queried D port
                  (checked here by brute force over the D states).
  answer          for a set of E parts S, edits (one per part), boundary: the set of query observables psi(z) over
                  the D states z whose image under pi, restricted to the bridge ports, is a solution of S; flag
                  'unmapped' if some solution has no preimage.
  target answer   Ans_p(1, b0): the same observable over the solutions of every D part at (1, b0).
  clamp (D-cur)   k in Gamma_{Q,i} whose model {k} + chained sub_bg parts of k + every part outside factor i, at
                  (tau(1), sigma(b0)), gives the target answer.
"""

from __future__ import annotations

import itertools
import json

import _h as H

C = H.C


def gval(g):
    return C._gv(g)


class NC:
    def __init__(self, case):
        self.case = case
        d, e, q, cand = case.d, case.e, case.q, case.cand
        self.d, self.e, self.q, self.cand = d, e, q, cand
        query = q.query
        assert query.kind == "production", query.kind
        self.q_d = list(dict.fromkeys(query.target_ports))
        self.partition = None
        if query.partition_map is not None:
            self.partition = [([gval(v) for v in vals], label) for vals, label in query.partition_map]
        self.id_d = d.identity_edit
        self.b0 = q.baseline_boundary
        self.tau = {m.src_edit: m.dst_edit for m in cand.transport.tau}
        self.sig = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
        self.t1 = self.tau[self.id_d]
        self.sb0 = self.sig[self.b0]
        self.gamma = list(cand.active_gamma)
        self.sub_bg = list(cand.subnetwork_background)
        self.asm_bg = list(cand.assembly_background)
        self.e_all = list(dict.fromkeys(self.gamma + self.sub_bg + self.asm_bg))
        self.d_dom = C.port_values(d)
        self.e_dom = C.port_values(e)
        self.d_ports = [p.port_id for p in d.ports]
        self.e_fp = H.fp_map(e)
        self.d_fp = H.fp_map(d)
        self.d_edits = {x.edit_id: x for x in d.edits}
        self.e_edits = {x.edit_id: x for x in e.edits}
        self.pairs = [tuple(p) for p in q.contract_pairs]
        self.pair_set = set(self.pairs)
        self.pi = {pm.target_port: pm for pm in cand.transport.pi}
        self.v_e_sub = sorted({p for c in self.e_all for p in self.e_fp[c]}) or [p.port_id for p in e.ports]
        # D states
        self.states = [dict(zip(self.d_ports, combo)) for combo in itertools.product(*[self.d_dom[p] for p in self.d_ports])]
        self._pi_cache = {}
        self._pre_cache = {}
        self.v_q_e = self._queried_e_ports()

    # ---------------------------------------------------------------- pi and observables
    def pi_value(self, w, z):
        pm = self.pi[w]
        if pm.value_map:
            key = tuple(z[p] for p in pm.source_ports)
            for src, tgt in pm.value_map:
                if tuple(gval(s) for s in src) == key:
                    return gval(tgt)
            raise KeyError((w, key))
        return C.eval_dag(pm.expr_map, z)

    def pi_image(self, i, ports):
        key = (i, tuple(ports))
        if key not in self._pi_cache:
            z = self.states[i]
            self._pi_cache[key] = tuple(self.pi_value(w, z) for w in ports)
        return self._pi_cache[key]

    def psi(self, z):
        tup = tuple(z[p] for p in self.q_d)
        if self.partition is None:
            return tup
        for vals, label in self.partition:
            if tuple(vals) == tup:
                return label
        return None

    def _queried_e_ports(self):
        qset = set(self.q_d)
        non_q = [p for p in self.d_ports if p not in qset]
        res = []
        # group states by their non-queried part; E port w is queried iff pi_w differs inside some group
        groups = {}
        for i, z in enumerate(self.states):
            groups.setdefault(tuple(z[p] for p in non_q), []).append(i)
        for w in self.v_e_sub:
            sens = False
            for idxs in groups.values():
                vals = {self.pi_image(i, [w]) for i in idxs}
                if len(vals) > 1:
                    sens = True
                    break
            if sens:
                res.append(w)
        return res

    def preimage(self, ports):
        """Map: tuple of pi-values over `ports` -> set of observables psi(z) of D states with that image."""
        key = tuple(ports)
        if key not in self._pre_cache:
            pre = {}
            for i, z in enumerate(self.states):
                pre.setdefault(self.pi_image(i, ports), set()).add(self.psi(z))
            self._pre_cache[key] = pre
        return self._pre_cache[key]

    # ---------------------------------------------------------------- solutions
    def e_solutions(self, parts, edit_by_part, bnd, ports):
        """E solutions of `parts` (edit per part from edit_by_part) projected on sorted `ports`; own evaluator."""
        e = self.e
        touched = sorted({p for c in parts for p in self.e_fp[c]} | set(ports))
        specs = [(c, self.e_fp[c], C.effective_spec(e, c, edit_by_part[c], bnd)) for c in parts]
        out = set()
        for combo in itertools.product(*[self.e_dom[p] for p in touched]):
            env = dict(zip(touched, combo))
            ok = True
            for _c, fp, spec in specs:
                if spec.kind == "full_rel":
                    continue
                if spec.kind == "ext_rel":
                    rows = {tuple(gval(g) for g in row) for row in spec.rows}
                    if tuple(env[p] for p in fp) not in rows:
                        ok = False
                        break
                elif spec.kind == "sym_finite_rel":
                    if not C.eval_dag(spec.expr, env):
                        ok = False
                        break
                else:
                    raise NotImplementedError(spec.kind)
            if ok:
                out.add(tuple(env[p] for p in ports))
        return out

    def pulled_answer(self, parts, edit_by_part, bnd, ports):
        """(unmapped, answer set of observables) of E parts under the edits, bridged by pi over `ports`."""
        ports = sorted(ports)
        sols = self.e_solutions(parts, edit_by_part, bnd, ports)
        pre = self.preimage(ports)
        unmapped = any(y not in pre for y in sols)
        ans = set()
        for y in sols:
            ans |= pre.get(y, set())
        return unmapped, ans

    def target_answer(self, edit, bnd):
        """Ans_p(edit, bnd): observables of the solutions of every D part."""
        d = self.d
        comps = [c.comp_id for c in d.components]
        sols = H.solve(d, comps, edit, bnd, self.q_d)
        return {self.psi(s) for s in sols} if self.partition else {tuple(s[p] for p in self.q_d) for s in sols}

    # ---------------------------------------------------------------- structure
    def clusters(self):
        parts = list(self.e_all)
        seen, out = set(), []
        for c in parts:
            if c in seen:
                continue
            grp, ports, stack = [], set(), [c]
            seen.add(c)
            while stack:
                x = stack.pop()
                grp.append(x)
                ports |= set(self.e_fp[x])
                for y in parts:
                    if y not in seen and set(self.e_fp[y]) & set(self.e_fp[x]):
                        seen.add(y)
                        stack.append(y)
            out.append((sorted(grp), sorted(ports)))
        return out

    def factors(self):
        out, covered = [], set()
        for grp, ports in self.clusters():
            vq = [w for w in self.v_e_sub if w in ports and w in self.v_q_e]
            if vq:
                covered |= set(vq)
                out.append({"comps": grp, "ports": ports, "v_q": vq})
        for w in self.v_q_e:
            if w not in covered:
                out.append({"comps": [], "ports": [w], "v_q": [w]})
        return out

    def codomain(self):
        if self.partition is not None:
            return sorted({lab for _, lab in self.partition})
        return [tuple(t) for t in itertools.product(*[self.d_dom[p] for p in self.q_d])]

    # ---------------------------------------------------------------- clamp definitions
    def clamp_model(self, k, fac, definition):
        """Parts of the clamp model of k in factor `fac`, and the bridge ports, for a clamp definition."""
        outside = [c for c in self.e_all if c not in set(fac["comps"])]
        if definition in ("cur", "proper"):
            bg = H.chain_bg(self.e, [k], self.sub_bg)
            parts = list(dict.fromkeys([k, *bg, *outside]))
        elif definition == "nobg":
            bg = []
            parts = list(dict.fromkeys([k, *outside]))
        elif definition == "own":
            bg, parts = [], [k]
        else:
            raise ValueError(definition)
        ports = sorted({p for c in parts for p in self.e_fp[c]} | set(self.v_q_e if definition != "own" else fac["v_q"]))
        return parts, bg, outside, ports

    def clamp_info(self, k, fac, definition="cur"):
        parts, bg, outside, ports = self.clamp_model(k, fac, definition)
        edit = {c: self.t1 for c in parts}
        base_t = self.target_answer(self.id_d, self.b0)
        rec = {"k": k, "definition": definition, "model_parts": parts, "chained_sub_bg": bg,
               "outside_factor": outside, "bridge_ports": ports}
        if definition == "own":
            own_parts = list(self.e_all)
            own_edit = {c: self.t1 for c in own_parts}
            vq = fac["v_q"]
            ans_k = self.e_solutions(parts, edit, self.sb0, vq)
            ans_own = self.e_solutions(own_parts, own_edit, self.sb0, vq)
            rec.update({"answer_of_model_on_queried_E_ports": H.sset(ans_k),
                        "own_baseline_answer_of_E_on_queried_E_ports": H.sset(ans_own),
                        "is_clamp": ans_k == ans_own})
            return rec
        unmapped, ans = self.pulled_answer(parts, edit, self.sb0, ports)
        rec.update({"answer_of_model": _ans_json(ans), "unmapped": unmapped, "target_baseline_answer": _ans_json(base_t)})
        is_clamp = (not unmapped) and ans == base_t
        if definition == "proper":
            proper = base_t < set(self.codomain())
            rec["target_answer_is_proper_subset_of_codomain"] = proper
            is_clamp = is_clamp and proper
        rec["is_clamp"] = is_clamp
        return rec

    # ---------------------------------------------------------------- the whole NC++ computation
    def edit_sets_ports(self, edit_tag):
        if edit_tag.kind == "port_set":
            return {edit_tag.port_id}
        if edit_tag.kind == "composite":
            res = set()
            for st in edit_tag.sub_tags:
                res |= self.edit_sets_ports(st)
            return res
        return set()

    def run(self, definition="cur", baseline_wording=False):
        rec = {"definition": definition, "queried_D_ports": self.q_d, "queried_E_ports": self.v_q_e,
               "gamma": self.gamma, "sub_bg": self.sub_bg, "asm_bg": self.asm_bg, "E_parts": self.e_all,
               "codomain_of_queried_ports": _ans_json(set(self.codomain())),
               "target_baseline_answer": _ans_json(self.target_answer(self.id_d, self.b0))}
        base_t = self.target_answer(self.id_d, self.b0)
        gamma_set = set(self.gamma)
        facs = self.factors()
        rec["factors"] = []
        verdict = {"status": None, "clause": None, "reason": None}
        boundary = set(self.cand.boundary_ans_ports_e)
        q_d_set = set(self.q_d)
        for fac in facs:
            fr = {"factor_parts": fac["comps"], "factor_ports": fac["ports"], "v_q_i": fac["v_q"]}
            gamma_q = sorted(set(fac["comps"]) & gamma_set)
            fr["gamma_Qi"] = gamma_q
            v_q_i = set(fac["v_q"])
            fr["NC-1_gamma_Qi_nonempty"] = bool(gamma_q)
            fr["NC-2a_overlap_with_boundary_ans_ports"] = sorted(v_q_i & boundary)
            fr["clamps_detail"] = [self.clamp_info(k, fac, definition) for k in gamma_q]
            clamps = [x["k"] for x in fr["clamps_detail"] if x["is_clamp"]]
            fr["clamp_set"] = clamps
            v_aux = sorted(set(fac["ports"]) - v_q_i)
            fr["V_aux"] = v_aux
            # auxiliary-port variation across C (all parts under the pair's edit)
            aux = {}
            for p in v_aux:
                vals = set()
                for (a, b) in self.pairs:
                    ed = {c: self.tau[a] for c in self.e_all}
                    for y in self.e_solutions(self.e_all, ed, self.sig[b], [p]):
                        vals.add(y[0])
                aux[p] = sorted(vals, key=lambda v: json.dumps(v))
            fr["aux_port_values_across_C"] = aux
            fr["aux_port_varies"] = any(len(v) >= 2 for v in aux.values())
            # upstream port-set clause
            up = []
            comp_net = set(fac["comps"])
            for (a, b) in self.pairs:
                if a == self.id_d or (self.id_d, b) not in self.pair_set:
                    continue
                dtag = self.d_edits[a].edit_tag
                if dtag.kind != "port_set" or dtag.port_id in q_d_set:
                    continue
                ta = self.tau[a]
                ed = self.e_edits[ta]
                repl_net = set(ed.repl) & comp_net
                ps_e = self.edit_sets_ports(ed.edit_tag)
                hit = bool(repl_net) and all(set(self.e_fp[c]) <= v_q_i for c in repl_net) and not (ps_e - v_q_i)
                up.append({"edit": a, "repl_in_factor": sorted(repl_net), "E_edit_sets_ports": sorted(ps_e),
                           "queried_only_replacement": hit})
            fr["upstream_port_set_clause"] = up
            # pair loop
            plist = []
            has_var, has_nc3 = False, False
            clampset = set(clamps)
            unedited = {}
            for (a, b) in self.pairs:
                row = {"pair": [a, b]}
                if a == self.id_d:
                    row["skipped"] = "identity edit"
                    plist.append(row)
                    continue
                if (self.id_d, b) not in self.pair_set:
                    row["skipped"] = "(identity, b) not in C"
                    plist.append(row)
                    continue
                dps = self.edit_sets_ports(self.d_edits[a].edit_tag)
                if dps & q_d_set:
                    row["skipped"] = "D edit sets a queried port"
                    row["D_edit_sets"] = sorted(dps)
                    plist.append(row)
                    continue
                ta, sb = self.tau[a], self.sig[b]
                eds = self.e_edits[ta]
                ps_e = self.edit_sets_ports(eds.edit_tag)
                if ps_e & v_q_i:
                    row["skipped"] = "E edit sets a queried port"
                    row["E_edit_sets"] = sorted(ps_e)
                    plist.append(row)
                    continue
                restricted = {c: (ta if c in set(fac["comps"]) else self.t1) for c in self.e_all}
                full_edit = {c: self.t1 for c in self.e_all}
                ans_edit = self.pulled_answer(self.e_all, restricted, sb, self.v_e_sub)
                ans_unedit = self.pulled_answer(self.e_all, full_edit, sb, self.v_e_sub)
                # per-factor projection (the kernel's 1-to-1 shortcut compares this), recorded as an extra
                pj_edit = self.e_solutions(self.e_all, restricted, sb, sorted(v_q_i))
                pj_unedit = self.e_solutions(self.e_all, full_edit, sb, sorted(v_q_i))
                repl_q = sorted(set(eds.repl) & set(gamma_q))
                touches_non_q = bool(ps_e - v_q_i)
                touches_only = bool(repl_q) and set(repl_q) <= clampset and not touches_non_q
                differs = ans_edit != ans_unedit
                row.update({"skipped": None, "edit_replaces": sorted(eds.repl), "Repl_inter_Gamma_Qi": repl_q,
                            "E_edit_sets": sorted(ps_e),
                            "answer_under_factor_restricted_edit": {"unmapped": ans_edit[0], "answer": _ans_json(ans_edit[1])},
                            "answer_of_unedited_model_at_boundary": {"unmapped": ans_unedit[0], "answer": _ans_json(ans_unedit[1])},
                            "answers_differ": differs,
                            "per_factor_projection_differs(extra)": pj_edit != pj_unedit,
                            "touches_only_clamps": touches_only,
                            "counts_as_variation": bool(differs and not touches_only),
                            "counts_as_NC3_witness": bool(differs and repl_q)})
                if differs and not touches_only:
                    has_var = True
                if differs and repl_q:
                    has_nc3 = True
                plist.append(row)
            fr["pairs"] = plist
            fr["has_variation_outside_clamps"] = has_var
            fr["has_NC3_witness"] = has_nc3
            rec["factors"].append(fr)
        rec["predicted_strengthened_v1"] = self.predict(rec)
        rec["predicted_strict_baseline"] = self.predict_strict(rec)
        if baseline_wording:
            rec["baseline_wording"] = self.baseline_wording(rec)
        return rec

    def predict(self, rec):
        """Spec 03 section 4.3 order: NC-1, NC-2a, V_aux, aux variation, upstream clause, variation, NC-3."""
        if not self.v_q_e:
            return {"status": "refuted", "clause": "NC-1", "reason": "no queried E port"}
        for fr in rec["factors"]:
            if not fr["NC-1_gamma_Qi_nonempty"]:
                return {"status": "refuted", "clause": "NC-1"}
            if fr["NC-2a_overlap_with_boundary_ans_ports"]:
                return {"status": "refuted", "clause": "NC-2a"}
            if not fr["V_aux"]:
                return {"status": "refuted", "clause": "NC-2b", "branch": "(i)", "clamps": fr["clamp_set"]}
            if not fr["aux_port_varies"]:
                return {"status": "refuted", "clause": "NC-2b", "branch": "(ii)", "clamps": fr["clamp_set"]}
            if any(u["queried_only_replacement"] for u in fr["upstream_port_set_clause"]):
                return {"status": "refuted", "clause": "NC-2b", "branch": "(iii)", "clamps": fr["clamp_set"]}
            if not fr["has_variation_outside_clamps"]:
                return {"status": "refuted", "clause": "NC-2b", "branch": "(iv)", "clamps": fr["clamp_set"]}
            if not fr["has_NC3_witness"]:
                return {"status": "refuted", "clause": "NC-3", "clamps": fr["clamp_set"]}
        return {"status": "certified", "clause": None}

    def predict_strict(self, rec):
        """Spec 03: NC-2a, naive len(V_aux) > 0 (spec text; the code has no such test), global NC-3 over Gamma;
        warning whenever the strengthened rule would reject."""
        out = {"NC-2a_overlap": sorted(set(self.v_q_e) & set(self.cand.boundary_ans_ports_e))}
        out["V_aux_nonempty_per_factor(spec_text_only)"] = [bool(fr["V_aux"]) for fr in rec["factors"]]
        witness = []
        q_d_set = set(self.q_d)
        for (a, b) in self.pairs:
            if a == self.id_d or (self.id_d, b) not in self.pair_set:
                continue
            if self.edit_sets_ports(self.d_edits[a].edit_tag) & q_d_set:
                continue
            ta, sb = self.tau[a], self.sig[b]
            eds = self.e_edits[ta]
            if not (set(eds.repl) & set(self.gamma)):
                continue
            if self.edit_sets_ports(eds.edit_tag) & set(self.v_q_e):
                continue
            ans_a = self.pulled_answer(self.e_all, {c: ta for c in self.e_all}, sb, self.v_e_sub)
            ans_1 = self.pulled_answer(self.e_all, {c: self.t1 for c in self.e_all}, sb, self.v_e_sub)
            if ans_a != ans_1:
                witness.append(a)
        out["block_witness_edits"] = witness
        ncpp = rec["predicted_strengthened_v1"]
        if out["NC-2a_overlap"]:
            out.update({"status": "refuted", "clause": "NC-2a", "warnings": []})
        elif not witness:
            out.update({"status": "refuted", "clause": "NC-3", "warnings": []})
        else:
            out.update({"status": "certified", "clause": None,
                        "warnings": ["BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK"] if ncpp["status"] == "refuted" else []})
        return out

    def baseline_wording(self, rec):
        """Experiment 3 step 5: the wording of CFS Part V (line 325) evaluated, values only."""
        base_t = self.target_answer(self.id_d, self.b0)
        q_d_set = set(self.q_d)
        out = {"target_baseline_answer": _ans_json(base_t)}
        # (a) existential clause
        ex = []
        for (a, b) in self.pairs:
            if a == self.id_d:
                continue
            ta, sb = self.tau[a], self.sig[b]
            eds = self.e_edits[ta]
            repl_g = sorted(set(eds.repl) & set(self.gamma))
            d_sets = self.edit_sets_ports(self.d_edits[a].edit_tag)
            e_sets = self.edit_sets_ports(eds.edit_tag)
            ans_a = self.pulled_answer(self.e_all, {c: ta for c in self.e_all}, sb, self.v_e_sub)
            ans_1 = self.pulled_answer(self.e_all, {c: self.t1 for c in self.e_all}, sb, self.v_e_sub)
            d_prof_a = self.target_answer(a, b)
            d_prof_1 = self.target_answer(self.id_d, b)
            ex.append({"pair": [a, b], "replaces_nonempty_block_of_Gamma": repl_g,
                       "D_edit_sets": sorted(d_sets), "E_edit_sets": sorted(e_sets),
                       "sets_a_queried_port": bool((d_sets & q_d_set) or (e_sets & set(self.v_q_e))),
                       "E_answer_edited": {"unmapped": ans_a[0], "answer": _ans_json(ans_a[1])},
                       "E_answer_unedited": {"unmapped": ans_1[0], "answer": _ans_json(ans_1[1])},
                       "E_answer_changes": ans_a != ans_1,
                       "D_answer_edited": _ans_json(d_prof_a), "D_answer_unedited_same_boundary": _ans_json(d_prof_1),
                       "satisfies_existential_clause": bool(repl_g) and not (d_sets & q_d_set or e_sets & set(self.v_q_e))
                       and ans_a != ans_1})
        out["a_existential_clause_pairs"] = ex
        out["a_pairs_satisfying"] = [x["pair"] for x in ex if x["satisfies_existential_clause"]]
        # (b) the answer given by each single part alone
        alone = {}
        for c in self.e_all:
            r = self.pulled_answer([c], {c: self.t1}, self.sb0, sorted(set(self.e_fp[c]) | set(self.v_q_e)))
            alone[c] = {"unmapped": r[0], "answer": _ans_json(r[1]), "equals_baseline_answer": (not r[0]) and r[1] == base_t}
        out["b_each_part_alone"] = alone
        # (c) the background alone
        bg = self.sub_bg + self.asm_bg
        if bg:
            r = self.pulled_answer(bg, {c: self.t1 for c in bg}, self.sb0, sorted({p for c in bg for p in self.e_fp[c]} | set(self.v_q_e)))
            out["c_background_alone"] = {"parts": bg, "unmapped": r[0], "answer": _ans_json(r[1]), "equals_baseline_answer": (not r[0]) and r[1] == base_t}
        else:
            out["c_background_alone"] = {"parts": [], "note": "no declared background"}
        out["d_queried_ports_in_boundary_ans_ports_e"] = sorted(set(self.v_q_e) & set(self.cand.boundary_ans_ports_e))
        return out


def _ans_json(ans):
    out = []
    for x in ans:
        out.append(list(x) if isinstance(x, tuple) else x)
    return sorted(out, key=lambda v: json.dumps(v, default=str))


def clamp_names(rec):
    return [fr["clamp_set"] for fr in rec["factors"]]


def kernel_nc(case, mode):
    return H.guarded(H.eval_nc, case, mode)
