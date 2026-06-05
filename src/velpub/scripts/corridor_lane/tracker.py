import warnings

import numpy as np

from lane_local_core import (
    CURVE_SHARP_THRESHOLD,
    CURVE_TURN_THRESHOLD,
    FAR_FIELD_END_Y,
    FIT_INLIER_THRESHOLD,
    FIT_MAX_RMSE,
    FIT_MIN_INLIER_RATIO,
    HEADING_GAIN,
    HEADING_LIMIT_SHARP,
    HISTORY_WEIGHT,
    HISTORY_WEIGHT_SHARP,
    LANE_WIDTH_MAX,
    LANE_WIDTH_MIN,
    LANE_WIDTH_PIXELS,
    LANE_WIDTH_SMOOTH,
    LOOKAHEAD_Y_SHARP,
    LOOKAHEAD_Y_STRAIGHT,
    LOOKAHEAD_Y_TURN,
    MAX_TARGET_STEP,
    MAX_TARGET_STEP_SHARP,
    SLICE_HALF_HEIGHT,
    SLICE_Y_LEVELS,
    TOP_MASK_ROW,
    UTURN_CURVE_THRESHOLD,
    ZONE_END,
    ZONE_START,
)


class CorridorLaneTracker:
    """
    Top-down dual-boundary tracker for a bounded lane corridor.

    The legacy tracker locks to one edge first, then tries to infer the other side.
    This tracker does the opposite: it scans both boundaries, builds a centerline
    from the safe corridor, and only falls back to single-edge inference when one
    side is temporarily missing.
    """

    ROBOT_HALF_WIDTH_PX = 38.0
    SAFETY_MARGIN_PX = 14.0
    MIN_SEGMENT_PIXELS = 8
    MIN_COLUMN_HITS = 2
    SINGLE_LINE_GATE = 78.0
    WIDTH_REJECT_PAD = 36.0
    CENTER_HISTORY_WEIGHT = 0.58
    COEF_HISTORY_WEIGHT = 0.62
    LOW_CONFIDENCE_STOP_FRAMES = 8
    MIN_USABLE_CONFIDENCE = 0.20
    RECOVERY_SENTINEL_DEVIATION = 128.0

    def __init__(self):
        self.last_target = 128.0
        self.tracked_x = 128.0
        self.estimated_lane_width = float(LANE_WIDTH_PIXELS)
        self.last_center_coef = None
        self.last_left_coef = None
        self.last_right_coef = None
        self.last_good_left_x = None
        self.last_good_right_x = None
        self.lost_counter = 0
        self.mode = "SEARCH"
        self.turn_indicator = 0.0
        self.prev_curve_score = 0.0
        self.vis_data = {}

    @staticmethod
    def _clip(value, low, high):
        return float(np.clip(float(value), float(low), float(high)))

    @staticmethod
    def _poly_x(coef, y):
        return float(np.polyval(np.asarray(coef, dtype=np.float32), float(y)))

    @staticmethod
    def _poly_heading(coef, y):
        coef = np.asarray(coef, dtype=np.float32)
        return float((2.0 * coef[0] * float(y)) + coef[1])

    def _extract_segments(self, binary_warped, y_center):
        h, w = binary_warped.shape[:2]
        y0 = max(0, int(y_center - SLICE_HALF_HEIGHT))
        y1 = min(h, int(y_center + SLICE_HALF_HEIGHT))
        if y1 <= y0:
            return []

        band = binary_warped[y0:y1, :]
        col_hits = np.count_nonzero(band > 0, axis=0)
        active = col_hits >= self.MIN_COLUMN_HITS
        segments = []
        start = None

        for x, is_active in enumerate(active):
            if is_active and start is None:
                start = x
            elif (not is_active) and start is not None:
                self._append_segment(segments, col_hits, start, x - 1, y_center)
                start = None
        if start is not None:
            self._append_segment(segments, col_hits, start, w - 1, y_center)

        return segments

    def _append_segment(self, segments, col_hits, start, end, y_center):
        xs = np.arange(start, end + 1, dtype=np.float32)
        weights = col_hits[start : end + 1].astype(np.float32)
        pixels = float(np.sum(weights))
        if pixels < self.MIN_SEGMENT_PIXELS:
            return
        centroid = float(np.sum(xs * weights) / max(1.0, pixels))
        segments.append(
            {
                "x": centroid,
                "y": float(y_center),
                "pixels": pixels,
                "start": int(start),
                "end": int(end),
            }
        )

    def _predicted_edges(self, y, center_screen):
        width = float(self.estimated_lane_width)
        if self.last_left_coef is not None:
            left_x = self._poly_x(self.last_left_coef, y)
        elif self.last_center_coef is not None:
            left_x = self._poly_x(self.last_center_coef, y) - (width * 0.5)
        elif self.last_good_left_x is not None:
            left_x = float(self.last_good_left_x)
        else:
            left_x = float(center_screen) - (width * 0.5)

        if self.last_right_coef is not None:
            right_x = self._poly_x(self.last_right_coef, y)
        elif self.last_center_coef is not None:
            right_x = self._poly_x(self.last_center_coef, y) + (width * 0.5)
        elif self.last_good_right_x is not None:
            right_x = float(self.last_good_right_x)
        else:
            right_x = float(center_screen) + (width * 0.5)

        if right_x <= left_x:
            center_x = (
                self._poly_x(self.last_center_coef, y)
                if self.last_center_coef is not None
                else float(self.last_target)
            )
            left_x = center_x - (width * 0.5)
            right_x = center_x + (width * 0.5)

        return left_x, right_x, (left_x + right_x) * 0.5

    def _select_points(self, binary_warped):
        h, w = binary_warped.shape[:2]
        center_screen = w * 0.5
        left_points = []
        right_points = []
        center_points = []
        raw_points = []
        pair_widths = []

        for y in SLICE_Y_LEVELS:
            if y < max(TOP_MASK_ROW, ZONE_START) or y >= min(h, ZONE_END):
                continue

            segments = self._extract_segments(binary_warped, y)
            if not segments:
                continue

            raw_points.extend((seg["x"], float(y)) for seg in segments)
            pred_left, pred_right, pred_center = self._predicted_edges(y, center_screen)
            best_pair = None
            best_score = -1e9

            for i, left in enumerate(segments):
                for right in segments[i + 1 :]:
                    width = right["x"] - left["x"]
                    if width < (LANE_WIDTH_MIN - self.WIDTH_REJECT_PAD):
                        continue
                    if width > (LANE_WIDTH_MAX + self.WIDTH_REJECT_PAD):
                        continue

                    pair_center = (left["x"] + right["x"]) * 0.5
                    pixel_score = min(55.0, (left["pixels"] + right["pixels"]) * 0.03)
                    score = (
                        -1.20 * abs(width - self.estimated_lane_width)
                        -0.88 * abs(pair_center - pred_center)
                        -0.32 * abs(left["x"] - pred_left)
                        -0.32 * abs(right["x"] - pred_right)
                        + pixel_score
                    )
                    if score > best_score:
                        best_score = score
                        best_pair = (left, right, width, pair_center)

            if best_pair is not None:
                left, right, width, pair_center = best_pair
                left_points.append((left["x"], float(y)))
                right_points.append((right["x"], float(y)))
                center_points.append((pair_center, float(y)))
                pair_widths.append(width)
                continue

            left_candidate = min(segments, key=lambda seg: abs(seg["x"] - pred_left))
            right_candidate = min(segments, key=lambda seg: abs(seg["x"] - pred_right))
            left_dist = abs(left_candidate["x"] - pred_left)
            right_dist = abs(right_candidate["x"] - pred_right)
            side_gate = self.SINGLE_LINE_GATE + min(22.0, abs(pred_center - center_screen) * 0.18)

            if left_dist <= side_gate and left_dist <= right_dist:
                left_points.append((left_candidate["x"], float(y)))
                center_points.append((left_candidate["x"] + (self.estimated_lane_width * 0.5), float(y)))
            elif right_dist <= side_gate:
                right_points.append((right_candidate["x"], float(y)))
                center_points.append((right_candidate["x"] - (self.estimated_lane_width * 0.5), float(y)))

        return left_points, right_points, center_points, raw_points, pair_widths

    def _fit_curve(self, points, history_coef=None):
        if len(points) == 0:
            if history_coef is None:
                return None, "none", 0.0, 0.0, 0.0
            return np.asarray(history_coef, dtype=np.float32), "history", 0.0, 0.0, 0.0

        ys = np.array([p[1] for p in points], dtype=np.float32)
        xs = np.array([p[0] for p in points], dtype=np.float32)

        if len(points) == 1:
            if history_coef is None:
                coef = np.array([0.0, 0.0, xs[0]], dtype=np.float32)
                return coef, "point", 0.0, 1.0, 0.0
            coef = np.asarray(history_coef, dtype=np.float32).copy()
            coef[2] += (xs[0] - self._poly_x(coef, ys[0])) * 0.42
            coef = (np.asarray(history_coef, dtype=np.float32) * 0.58) + (coef * 0.42)
            return coef, "point_hist", 0.0, 1.0, 0.0

        degree = 2 if len(points) >= 3 else 1
        y_min = float(np.min(ys))
        y_max = float(np.max(ys))
        y_span = max(1.0, y_max - y_min)
        weights = 0.65 + (0.35 * ((ys - y_min) / y_span))

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            coef = np.polyfit(ys, xs, degree, w=weights)
        if degree == 1:
            coef = np.array([0.0, coef[0], coef[1]], dtype=np.float32)
        else:
            coef = np.asarray(coef, dtype=np.float32)

        pred0 = np.polyval(coef, ys)
        residual = np.abs(xs - pred0)
        inlier_mask = residual <= FIT_INLIER_THRESHOLD
        min_inliers = max(2, int(np.ceil(len(points) * FIT_MIN_INLIER_RATIO)))

        if len(points) >= 3 and int(np.count_nonzero(inlier_mask)) >= min_inliers:
            ys_fit = ys[inlier_mask]
            xs_fit = xs[inlier_mask]
            y_min = float(np.min(ys_fit))
            y_max = float(np.max(ys_fit))
            y_span = max(1.0, y_max - y_min)
            weights = 0.65 + (0.35 * ((ys_fit - y_min) / y_span))
            degree = 2 if len(ys_fit) >= 3 else 1
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                coef = np.polyfit(ys_fit, xs_fit, degree, w=weights)
            if degree == 1:
                coef = np.array([0.0, coef[0], coef[1]], dtype=np.float32)
            else:
                coef = np.asarray(coef, dtype=np.float32)
        else:
            ys_fit = ys
            xs_fit = xs

        pred = np.polyval(coef, ys_fit)
        rmse = float(np.sqrt(np.mean(np.square(xs_fit - pred)))) if len(xs_fit) else 0.0
        inlier_ratio = float(np.count_nonzero(inlier_mask)) / float(max(1, len(points)))
        curve_score = float(max(abs(xs[0] - xs[-1]), (float(np.max(xs)) - float(np.min(xs))) * 0.8))

        fit_source = "new"
        fit_is_soft = len(points) < 3 or rmse > FIT_MAX_RMSE
        if history_coef is not None:
            history = np.asarray(history_coef, dtype=np.float32)
            blend = self.COEF_HISTORY_WEIGHT if fit_is_soft else 0.35
            coef = (history * blend) + (coef * (1.0 - blend))
            if fit_is_soft:
                fit_source = "weak"

        return coef, fit_source, rmse, inlier_ratio, curve_score

    def _resolve_center_coef(self, left_coef, right_coef, center_points):
        if left_coef is not None and right_coef is not None:
            return (np.asarray(left_coef) + np.asarray(right_coef)) * 0.5, "CENTER_DUAL"
        if left_coef is not None:
            coef = np.asarray(left_coef, dtype=np.float32).copy()
            coef[2] += self.estimated_lane_width * 0.5
            return coef, "CENTER_LEFT"
        if right_coef is not None:
            coef = np.asarray(right_coef, dtype=np.float32).copy()
            coef[2] -= self.estimated_lane_width * 0.5
            return coef, "CENTER_RIGHT"
        if center_points:
            coef, _, _, _, _ = self._fit_curve(center_points, self.last_center_coef)
            return coef, "CENTER_POINTS"
        if self.last_center_coef is not None:
            return np.asarray(self.last_center_coef, dtype=np.float32), "CENTER_GHOST"
        return None, "CENTER_LOST"

    def _far_strength(self, binary_warped, left_half=True):
        h, w = binary_warped.shape[:2]
        y0 = max(TOP_MASK_ROW, 0)
        y1 = min(h, FAR_FIELD_END_Y)
        if y1 <= y0:
            return 0
        if left_half:
            roi = binary_warped[y0:y1, : int(w * 0.5)]
        else:
            roi = binary_warped[y0:y1, int(w * 0.5) :]
        return int(np.count_nonzero(roi > 0))

    def _set_vis(
        self,
        *,
        target,
        tracked_x,
        opp_x,
        mode,
        lock_mode,
        curve,
        points,
        ctrl_points,
        fit_source,
        edge_fit_source,
        fit_rmse,
        fit_inlier,
        turn_ind,
        h_lim,
        step_lim,
        hist_w,
        lane_w,
        single_bias,
        dual_hits,
        dual_ok,
        clear_l,
        clear_r,
        fit_coef,
        fit_points,
        raw_points,
        opp_points,
        dual_left_points,
        dual_right_points,
        recover=0,
        spin=0,
        recover_dir=0,
        far_l=0,
        far_r=0,
        edge_dx=0.0,
    ):
        self.vis_data = {
            "target": int(target),
            "tracked_x": int(tracked_x) if tracked_x is not None else -1,
            "opp_x": int(opp_x) if opp_x is not None else -1,
            "mode": mode,
            "lock_mode": lock_mode,
            "curve": round(float(curve), 1),
            "points": int(points),
            "ctrl_points": int(ctrl_points),
            "fit_source": fit_source,
            "edge_fit_source": edge_fit_source,
            "fit_rmse": round(float(fit_rmse), 1),
            "fit_inlier": round(float(fit_inlier), 2),
            "coherence": 1.0,
            "turn_ind": round(float(turn_ind), 2),
            "h_lim": round(float(h_lim), 2),
            "step_lim": round(float(step_lim), 1),
            "hist_w": round(float(hist_w), 2),
            "lane_w": round(float(lane_w), 1),
            "single_bias": round(float(single_bias), 1),
            "dual_hits": int(dual_hits),
            "dual_ok": 1 if dual_ok else 0,
            "junction": 0,
            "uturn": 1 if curve >= UTURN_CURVE_THRESHOLD else 0,
            "uturn_cd": 0,
            "recover": int(recover),
            "spin": int(spin),
            "recover_dir": int(recover_dir),
            "pref_mode": "CORRIDOR",
            "pend_mode": "NONE",
            "frag_guard": 0,
            "sem_flip": 0,
            "edge_dx": round(float(edge_dx), 1),
            "frags": 0,
            "far_l": int(far_l),
            "far_r": int(far_r),
            "clear_l": round(float(clear_l), 1),
            "clear_r": round(float(clear_r), 1),
            "fit_coef": fit_coef.tolist() if fit_coef is not None else [],
            "fit_points": [(int(p[0]), int(p[1])) for p in fit_points],
            "raw_points": [(int(p[0]), int(p[1])) for p in raw_points],
            "opp_points": [(int(p[0]), int(p[1])) for p in opp_points],
            "dual_left_points": [(int(p[0]), int(p[1])) for p in dual_left_points],
            "dual_right_points": [(int(p[0]), int(p[1])) for p in dual_right_points],
        }

    def process_lane_lock_on(self, binary_warped):
        h, w = binary_warped.shape[:2]
        center_screen = w * 0.5
        self.last_target = self._clip(self.last_target, 0.0, w - 1.0)

        left_points, right_points, center_points, raw_points, pair_widths = self._select_points(binary_warped)
        pair_hits = min(len(left_points), len(right_points))
        single_hits = max(len(left_points), len(right_points))
        total_slices = max(1, len([y for y in SLICE_Y_LEVELS if y < h]))

        if pair_widths:
            measured_width = float(np.median(pair_widths))
            measured_width = self._clip(measured_width, LANE_WIDTH_MIN, LANE_WIDTH_MAX)
            self.estimated_lane_width = (
                self.estimated_lane_width * LANE_WIDTH_SMOOTH
            ) + (measured_width * (1.0 - LANE_WIDTH_SMOOTH))

        left_coef, left_source, left_rmse, left_inlier, left_curve = self._fit_curve(
            left_points, self.last_left_coef
        )
        right_coef, right_source, right_rmse, right_inlier, right_curve = self._fit_curve(
            right_points, self.last_right_coef
        )
        center_coef, center_source = self._resolve_center_coef(left_coef, right_coef, center_points)

        if center_coef is None:
            self.lost_counter += 1
            target = (self.last_target * 0.94) + (center_screen * 0.06)
            deviation = target - center_screen
            if self.lost_counter >= self.LOW_CONFIDENCE_STOP_FRAMES:
                deviation = -self.RECOVERY_SENTINEL_DEVIATION
            self.last_target = target
            self.mode = "SEARCH"
            self._set_vis(
                target=target,
                tracked_x=None,
                opp_x=None,
                mode="CENTER_LOST",
                lock_mode=self.mode,
                curve=0.0,
                points=0,
                ctrl_points=0,
                fit_source="none",
                edge_fit_source="none",
                fit_rmse=0.0,
                fit_inlier=0.0,
                turn_ind=0.0,
                h_lim=HEADING_LIMIT_SHARP,
                step_lim=MAX_TARGET_STEP,
                hist_w=HISTORY_WEIGHT,
                lane_w=self.estimated_lane_width,
                single_bias=0.0,
                dual_hits=0,
                dual_ok=False,
                clear_l=0.0,
                clear_r=0.0,
                fit_coef=None,
                fit_points=[],
                raw_points=raw_points,
                opp_points=[],
                dual_left_points=[],
                dual_right_points=[],
                recover=1,
                spin=1 if self.lost_counter >= self.LOW_CONFIDENCE_STOP_FRAMES else 0,
                recover_dir=-1,
                far_l=self._far_strength(binary_warped, True),
                far_r=self._far_strength(binary_warped, False),
            )
            return float(deviation), 1.0

        fit_coef = np.asarray(center_coef, dtype=np.float32)
        curve_score = max(float(left_curve), float(right_curve))
        if center_points:
            _, _, center_rmse, center_inlier, center_curve = self._fit_curve(
                center_points, self.last_center_coef
            )
            curve_score = max(curve_score, float(center_curve))
        else:
            center_rmse = max(left_rmse, right_rmse)
            center_inlier = min(left_inlier if left_points else 1.0, right_inlier if right_points else 1.0)

        if curve_score > CURVE_SHARP_THRESHOLD:
            lookahead_y = LOOKAHEAD_Y_SHARP
            target_step_limit = MAX_TARGET_STEP_SHARP
            history_weight = HISTORY_WEIGHT_SHARP
            heading_gain = HEADING_GAIN * 1.24
        elif curve_score > CURVE_TURN_THRESHOLD:
            lookahead_y = LOOKAHEAD_Y_TURN
            target_step_limit = MAX_TARGET_STEP + 10.0
            history_weight = min(HISTORY_WEIGHT, 0.48)
            heading_gain = HEADING_GAIN
        else:
            lookahead_y = LOOKAHEAD_Y_STRAIGHT
            target_step_limit = MAX_TARGET_STEP
            history_weight = self.CENTER_HISTORY_WEIGHT
            heading_gain = HEADING_GAIN * 0.72

        lookahead_y = self._clip(lookahead_y, TOP_MASK_ROW, h - 1)
        heading = self._clip(self._poly_heading(fit_coef, lookahead_y), -HEADING_LIMIT_SHARP, HEADING_LIMIT_SHARP)
        # Image y grows downward, while the car moves toward smaller y in the
        # overhead view.  Steering preview must therefore use -dx/dy.
        target_x = self._poly_x(fit_coef, lookahead_y) - (heading * heading_gain)

        if left_coef is not None:
            left_x = self._poly_x(left_coef, lookahead_y)
        else:
            left_x = target_x - (self.estimated_lane_width * 0.5)

        if right_coef is not None:
            right_x = self._poly_x(right_coef, lookahead_y)
        else:
            right_x = target_x + (self.estimated_lane_width * 0.5)

        if right_x <= left_x:
            left_x = target_x - (self.estimated_lane_width * 0.5)
            right_x = target_x + (self.estimated_lane_width * 0.5)

        keepout = self.ROBOT_HALF_WIDTH_PX + self.SAFETY_MARGIN_PX
        safe_left = left_x + keepout
        safe_right = right_x - keepout
        if safe_right >= safe_left:
            target_x = self._clip(target_x, safe_left, safe_right)
        else:
            target_x = (left_x + right_x) * 0.5

        target_x = self._clip(target_x, 8.0, w - 8.0)
        confidence = max(
            min(1.0, pair_hits / 3.0),
            min(0.72, single_hits / max(1.0, total_slices) + 0.10),
        )
        if pair_hits >= 2:
            confidence = max(confidence, 0.86)
        if center_source == "CENTER_GHOST":
            confidence *= 0.55

        if confidence < self.MIN_USABLE_CONFIDENCE:
            self.lost_counter += 1
        else:
            self.lost_counter = 0

        history_weight = min(0.82, history_weight + max(0.0, 0.45 - confidence) * 0.35)
        bounded_step = self._clip(target_x - self.last_target, -target_step_limit, target_step_limit)
        bounded_target = self.last_target + bounded_step
        final_target = (self.last_target * history_weight) + (bounded_target * (1.0 - history_weight))
        final_target = self._clip(final_target, 8.0, w - 8.0)
        self.last_target = final_target
        self.tracked_x = final_target

        deviation = final_target - center_screen
        clearance_left = max(0.0, final_target - left_x)
        clearance_right = max(0.0, right_x - final_target)
        min_clearance = min(clearance_left, clearance_right)

        dev_score = min(1.0, abs(deviation) / 110.0)
        curve_score_norm = min(1.0, curve_score / 55.0)
        clearance_score = max(0.0, (keepout + 8.0 - min_clearance) / (keepout + 8.0))
        lost_score = min(1.0, self.lost_counter / float(max(1, self.LOW_CONFIDENCE_STOP_FRAMES)))
        uncertainty = 1.0 - confidence
        turn_severity = max(
            dev_score,
            curve_score_norm * 0.78,
            clearance_score * 0.88,
            uncertainty * 0.72,
            lost_score,
            min(1.0, abs(heading) / max(1.0, HEADING_LIMIT_SHARP)) * 0.55,
        )

        if self.lost_counter >= self.LOW_CONFIDENCE_STOP_FRAMES:
            deviation = -self.RECOVERY_SENTINEL_DEVIATION
            turn_severity = 1.0

        self.last_center_coef = fit_coef
        if left_coef is not None and left_points:
            self.last_left_coef = np.asarray(left_coef, dtype=np.float32)
            self.last_good_left_x = left_x
        if right_coef is not None and right_points:
            self.last_right_coef = np.asarray(right_coef, dtype=np.float32)
            self.last_good_right_x = right_x

        self.prev_curve_score = curve_score
        self.turn_indicator = max(self.turn_indicator * 0.84, min(1.0, curve_score / max(1.0, CURVE_SHARP_THRESHOLD)))
        dual_ok = pair_hits >= 2
        if dual_ok:
            self.mode = "CORRIDOR_DUAL"
        elif len(left_points) >= len(right_points) and left_points:
            self.mode = "CORRIDOR_LEFT"
        elif right_points:
            self.mode = "CORRIDOR_RIGHT"
        else:
            self.mode = "CORRIDOR_GHOST"

        edge_fit_source = "{}|{}".format(left_source, right_source)
        fit_source = center_source
        opp_points = right_points if len(left_points) >= len(right_points) else left_points
        opp_x = right_x if len(left_points) >= len(right_points) else left_x
        edge_dx = right_x - left_x

        self._set_vis(
            target=final_target,
            tracked_x=final_target,
            opp_x=opp_x,
            mode=fit_source,
            lock_mode=self.mode,
            curve=curve_score,
            points=len(raw_points),
            ctrl_points=len(center_points),
            fit_source=fit_source,
            edge_fit_source=edge_fit_source,
            fit_rmse=center_rmse,
            fit_inlier=center_inlier,
            turn_ind=self.turn_indicator,
            h_lim=HEADING_LIMIT_SHARP,
            step_lim=target_step_limit,
            hist_w=history_weight,
            lane_w=self.estimated_lane_width,
            single_bias=0.0 if dual_ok else self.estimated_lane_width * 0.5,
            dual_hits=pair_hits if dual_ok else single_hits,
            dual_ok=dual_ok,
            clear_l=clearance_left,
            clear_r=clearance_right,
            fit_coef=fit_coef,
            fit_points=center_points,
            raw_points=raw_points,
            opp_points=opp_points,
            dual_left_points=left_points,
            dual_right_points=right_points,
            recover=1 if self.lost_counter > 0 else 0,
            spin=1 if self.lost_counter >= self.LOW_CONFIDENCE_STOP_FRAMES else 0,
            recover_dir=-1 if self.lost_counter > 0 else 0,
            far_l=self._far_strength(binary_warped, True),
            far_r=self._far_strength(binary_warped, False),
            edge_dx=edge_dx,
        )

        return float(deviation), float(turn_severity)
