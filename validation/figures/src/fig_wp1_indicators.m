% fig_wp1_indicators.m: Bab 4.x.6, WP-1 calibration: decay-rate error |dsigma| over its tolerance
% (0.5 + 0.1|sigma_PSIM|, policy v2 layer 1) against the indicators r_tau and kappa; PASS/FAIL of `m5 mode`.
% Data: validation/figdata/calibration_wp1.csv (tools/validation_figdata.py).
% Point labels = the change against D2-LR (validation/RESULTS_CALIBRATION.md §1).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
T = readtable(fullfile(root, 'figdata', 'calibration_wp1.csv'), 'TextType', 'string', 'VariableNamingRule', 'preserve');
T.ratio = T.abs_dsigma ./ T.sigma_tol;
ids = ["CAL_tau0p01" "CAL_tau0p02" "CAL_tau0p10" "CAL_kR2" "CAL_kR8" "CAL_km2" "D2-LR"];
names = ["\tau_{p,q} = 0,01 s" "\tau_{p,q} = 0,02 s" "\tau_{p,q} = 0,10 s" "R_{kabel} \times 2" "R_{kabel} \times 8" "k_m \times 2" "D2-LR (acuan)"];
[~, j] = ismember(T.("case"), ids); lab = names(j)';
pass = T.verdict == "PASS";
f = figStyle('word', 'full', 0.45);
t = tiledlayout(f, 1, 2, 'TileSpacing', 'compact', 'Padding', 'loose');
xs = {T.r_tau, T.kappa}; xl = {'Indikator r_\tau (–)', 'Indikator \kappa (–)'}; tg = ["(a)", "(b)"];
% label side per point, chosen so labels clear each other and the axes
% order as ids: tau0p01 tau0p02 tau0p10 kR2 kR8 km2 D2-LR
ha = {["left" "left" "left" "left" "left" "left" "left"], ["left" "right" "right" "left" "left" "right" "left"]};
va = {["middle" "middle" "bottom" "middle" "middle" "middle" "middle"], repmat("middle", 1, 7)};
for i = 1:2
    ax = nexttile(t); hold(ax, 'on');
    plot(ax, xs{i}(pass), T.ratio(pass), 'o', 'Color', [0 158 115]/255, 'MarkerFaceColor', [0 158 115]/255, 'LineStyle', 'none', 'MarkerSize', 5);
    plot(ax, xs{i}(~pass), T.ratio(~pass), 'x', 'Color', [213 94 0]/255, 'LineStyle', 'none', 'MarkerSize', 6, 'LineWidth', 1.2);
    yline(ax, 1, '--', 'LineWidth', 0.8, 'HandleVisibility', 'off');
    for k = 1:height(T)
        m = ids == T.("case")(k); h = ha{i}(m); pad = "  "; if h == "right", s = lab(k) + pad; else, s = pad + lab(k); end
        text(ax, xs{i}(k), T.ratio(k), s, 'HorizontalAlignment', h, 'VerticalAlignment', va{i}(m));
    end
    set(ax, 'XScale', 'log', 'XMinorGrid', 'off', 'XMinorTick', 'off'); ylim(ax, [0 3.2]);
    if i == 1, xlim(ax, [1.5 60]); ax.XTick = [2 5 10 20 50]; else, xlim(ax, [2 60]); ax.XTick = [2 5 10 20 50]; end
    ax.XTickLabel = compose('%g', ax.XTick);
    ax.YTick = 0:0.5:3; ax.YTickLabel = strrep(compose('%g', ax.YTick), '.', ',');
    xlabel(ax, xl{i});
    if i == 1, ylabel(ax, '|\Delta\sigma| / toleransi (–)'); end
    text(ax, 0.03, 0.96, tg(i), 'Units', 'normalized', 'VerticalAlignment', 'top');
    text(ax, 0.97, 1.03, 'batas lulus', 'Units', 'data', 'Position', [max(xlim(ax))*0.95 1.03], ...
        'HorizontalAlignment', 'right', 'VerticalAlignment', 'bottom');
end
lg = legend(nexttile(t, 1), 'Lulus', 'Gagal', 'NumColumns', 2); lg.ItemTokenSize = [18 8]; lg.Layout.Tile = 'north';
exportFig(f, fullfile(root, 'figures', 'wp1-indicators.png'));
