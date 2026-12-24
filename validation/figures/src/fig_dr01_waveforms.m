% fig_dr01_waveforms.m: Bab 4.x.3 / 4.x.4, DR-01 on D2-LR (load step +2717 W / +1087 VAR at 1 s):
% inverter-1 frequency and active power and bus-B1 voltage (line-line; the layer-2 FAIL rests on V), engine M4b against PSIM layer 1 (2.5 us, verdict PASS) and
% layer 2 (switching model, raw samples; ripple-only FAIL, RESULTS_LAYER2 cause (3)).
% Data: validation/figdata/dr01_waveforms.csv (tools/validation_figdata.py, same readers as `m5 series`).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
W = readtable(fullfile(root, 'figdata', 'dr01_waveforms.csv'), 'TextType', 'string');
t_win = [0.8 2.5];  % layer-2 run ends at 2.5 s; layer-2 aids released at 0.3 s (D-134)
W = W(W.t_s >= t_win(1) & W.t_s <= t_win(2), :);
E = W(W.source == "engine", :);
P = {W(W.source == "psim_l1", :), W(W.source == "psim_l2", :)};
lay = ["PSIM {\ittier} 1", "PSIM {\ittier} 2"]; tg = ["(a)" "(b)"; "(c)" "(d)"; "(e)" "(f)"];
f = figStyle('word', 'full', 0.85);
t = tiledlayout(f, 3, 2, 'TileSpacing', 'compact', 'Padding', 'loose');
for r = 1:3
    for c = 1:2
        ax = nexttile(t); hold(ax, 'on');
        switch r
            case 1, ye = E.f_inv1_hz; yp = P{c}.f_inv1_hz;
            case 2, ye = E.p_inv1_kw; yp = P{c}.p_inv1_kw;
            case 3, ye = E.v_b1_v; yp = P{c}.v_b1_v;
        end
        plot(ax, P{c}.t_s, yp, '-', 'Color', [213 94 0]/255, 'LineWidth', 0.5);
        plot(ax, E.t_s, ye, '--', 'Color', [0 114 178]/255, 'LineWidth', 1.2);  % reference drawn on top
        xlim(ax, t_win);
        if r == 1, ylim(ax, [49.876 49.894]); ax.YTick = 49.876:0.006:49.894; ax.YTickLabel = strrep(compose('%.3f', ax.YTick), '.', ',');
        elseif r == 2, ylim(ax, [15.5 19]); ax.YTick = 16:1:19;
        else, ylim(ax, [429 439]); ax.YTick = 430:2:438; end
        ax.XTick = 0.8:0.4:2.4; ax.XTickLabel = strrep(compose('%g', ax.XTick), '.', ',');
        if c == 1 && r == 1, ylabel(ax, 'Frekuensi f_{INV1} (Hz)'); end
        if c == 1 && r == 2, ylabel(ax, 'Daya aktif P_{INV1} (kW)'); end
        if c == 1 && r == 3, ylabel(ax, 'Tegangan V_{B1} (V)'); end
        if r == 3, xlabel(ax, 'Waktu (s)'); else, ax.XTickLabel = {}; end
        yt = [0.93 0.07 0.07]; va = ["top" "bottom" "bottom"];  % P, V rows: tag at the bottom, clear of the layer-2 ripple
        text(ax, 0.97, yt(r), tg(r, c) + "  " + lay(c), 'Units', 'normalized', 'HorizontalAlignment', 'right', ...
            'VerticalAlignment', va(r), 'BackgroundColor', 'w', 'Margin', 1);
        if r == 1 && c == 1, lg = legend(ax, 'PSIM', '\itEngine\rm (M4b)', 'NumColumns', 2); lg.Layout.Tile = 'north'; end
    end
end
exportFig(f, fullfile(root, 'figures', 'dr01-waveforms.png'));
