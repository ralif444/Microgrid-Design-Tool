% fig_wp1_indicators.m: Bab 4.x.6, WP-1 calibration: decay-rate error |dsigma| over its tolerance
% (0.5 + 0.1|sigma_PSIM|, policy v2 layer 1) against the indicators r_tau and kappa; PASS/FAIL of `m5 mode`.
% Data: validation/figdata/calibration_wp1.csv (tools/validation_figdata.py).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath('C:\Users\Rifky Alif\Desktop\K-Bahan Belajar\Research\matlab-style');
T = readtable(fullfile(root, 'figdata', 'calibration_wp1.csv'), 'TextType', 'string', 'VariableNamingRule', 'preserve');
T.ratio = T.abs_dsigma ./ T.sigma_tol;
lab = erase(T.("case"), "CAL_"); lab = replace(lab, ["tau0p01" "tau0p02" "tau0p10"], ["\tau 0,01" "\tau 0,02" "\tau 0,10"]);
pass = T.verdict == "PASS";
f = figStyle('word', 'full', 0.4);
t = tiledlayout(f, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
xs = {T.r_tau, T.kappa}; xl = {'Indikator r_\tau (–)', 'Indikator \kappa (–)'}; tg = ["(a)", "(b)"];
for i = 1:2
    ax = nexttile(t); hold(ax, 'on');
    plot(ax, xs{i}(pass), T.ratio(pass), 'o', 'Color', [0 158 115]/255, 'MarkerFaceColor', [0 158 115]/255, 'LineStyle', 'none', 'MarkerSize', 5);
    plot(ax, xs{i}(~pass), T.ratio(~pass), 'x', 'Color', [213 94 0]/255, 'LineStyle', 'none', 'MarkerSize', 6, 'LineWidth', 1.2);
    yline(ax, 1, '--', 'LineWidth', 0.8, 'HandleVisibility', 'off');
    va = repmat("middle", height(T), 1); if i == 2, va(T.("case") == "D2-LR") = "top"; end
    for k = 1:height(T), text(ax, xs{i}(k), T.ratio(k), "  " + lab(k), 'VerticalAlignment', va(k), 'FontSize', 8); end
    set(ax, 'XScale', 'log'); ylim(ax, [0 3.2]);
    if i == 1, xlim(ax, [1.5 40]); ax.XTick = [2 5 10 20]; else, xlim(ax, [3 40]); ax.XTick = [3 5 10 20]; end
    ax.XTickLabel = compose('%g', ax.XTick);
    ax.YTick = 0:0.5:3; ax.YTickLabel = strrep(compose('%g', ax.YTick), '.', ',');
    xlabel(ax, xl{i});
    if i == 1, ylabel(ax, '|\Delta\sigma| / toleransi (–)'); end
    text(ax, 0.03, 0.95, tg(i), 'Units', 'normalized', 'VerticalAlignment', 'top');
end
lg = legend(nexttile(t, 1), 'PASS', 'FAIL', 'NumColumns', 2); lg.Layout.Tile = 'north';
exportFig(f, fullfile(root, 'figures', 'wp1-indicators.png'));
