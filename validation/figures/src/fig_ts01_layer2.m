% fig_ts01_layer2.m: Bab 4.x.4, TS-01 on D2-LR in PSIM layer 2 (load +81.51 kW / +32.61 kvar at 1 s; class
% CRITERIA_VIOLATED in both tools, verdict PASS): system frequency and bus-B2 voltage (line-line), engine M4b
% against PSIM layer 2, (a)(c) raw samples, (b)(d) the declared one-cycle mean (20 ms moving mean on both tools,
% RESULTS_LAYER2 §2b, diagnostic). Dotted: the guided-example limits 49.75 Hz and 0.95 p.u. = 418 V.
% Raw V_B2 carries one spike sample at the step through the load aid (RESULTS_LAYER2 tier D); it leaves the axis.
% Data: validation/figdata/ts01_waveforms.csv (tools/validation_figdata.py).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
W = readtable(fullfile(root, 'figdata', 'ts01_waveforms.csv'), 'TextType', 'string');
t_win = [0.8 5];  % step at 1 s, run ends at 5 s
W = W(W.t_s >= t_win(1) & W.t_s <= t_win(2), :);
src = ["engine" "psim_l2"; "engine_mean" "psim_l2_mean"];
col = ["mentah" "rerata satu siklus"]; tg = ["(a)" "(b)"; "(c)" "(d)"];
lim = [49.75 418];
f = figStyle('word', 'full', 0.62);
t = tiledlayout(f, 2, 2, 'TileSpacing', 'compact', 'Padding', 'loose');
for r = 1:2
    for c = 1:2
        ax = nexttile(t); hold(ax, 'on');
        E = W(W.source == src(c, 1), :); P = W(W.source == src(c, 2), :);
        if r == 1, ye = E.f_sys_hz; yp = P.f_sys_hz; else, ye = E.v_b2_v; yp = P.v_b2_v; end
        plot(ax, P.t_s, yp, '-', 'Color', [213 94 0]/255, 'LineWidth', 0.5);
        plot(ax, E.t_s, ye, '--', 'Color', [0 114 178]/255, 'LineWidth', 1.2);  % reference drawn on top
        yline(ax, lim(r), ':', 'Color', [0 0 0], 'LineWidth', 0.8);
        xlim(ax, t_win); ax.XTick = 1:1:5;
        if r == 1, ylim(ax, [49.5 49.95]); ax.YTick = 49.5:0.1:49.9; ax.YTickLabel = strrep(compose('%.1f', ax.YTick), '.', ',');
        else, ylim(ax, [400 440]); ax.YTick = 400:10:440; end  % (c): the one-sample spike at the 1 s step (through the load aid) runs off the axis
        if c == 1 && r == 1, ylabel(ax, 'Frekuensi f_{sys} (Hz)'); end
        if c == 1 && r == 2, ylabel(ax, 'Tegangan V_{B2} (V)'); end
        if r == 2, xlabel(ax, 'Waktu (s)'); else, ax.XTickLabel = {}; end
        text(ax, 0.97, 0.93, tg(r, c) + "  " + col(c), 'Units', 'normalized', 'HorizontalAlignment', 'right', ...
            'VerticalAlignment', 'top', 'BackgroundColor', 'w', 'Margin', 1);
        if r == 1 && c == 1, lg = legend(ax, 'PSIM \ittier\rm 2', '\itEngine\rm (M4b)', 'Batas', 'NumColumns', 3); lg.Layout.Tile = 'north'; end
    end
end
exportFig(f, fullfile(root, 'figures', 'ts01-layer2.png'));
