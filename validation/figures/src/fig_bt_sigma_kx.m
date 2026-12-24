% fig_bt_sigma_kx.m: Bab 4.x.5, decay rate sigma of the dominant mode against reactor factor k_X,
% layer 1, k_m 1 / 2 / 4: engine (M4a), A1A4 diagnostic and PSIM layer 1.
% Critical k_X marked along the bottom of each panel (sigma -9, off the data): engine bracket mid and PSIM bracket mid (k_m 4: PSIM still MARGINAL at 0.9, no mark).
% Data: validation/figdata/engine_sigma_kx.csv, boundary_points.csv, critical_kx.csv (tools/validation_figdata.py).
% Engine points at k_m 4 carry steady-state status INFEASIBLE; their sigma is valid (figdata/README.md).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
E = readtable(fullfile(root, 'figdata', 'engine_sigma_kx.csv'));
B = readtable(fullfile(root, 'figdata', 'boundary_points.csv'), 'TextType', 'string');
B = B(B.layer == 1, :);
C = readtable(fullfile(root, 'figdata', 'critical_kx.csv'));
kms = [1 2 4]; tags = ["(a)", "(b)", "(c)"];
f = figStyle('word', 'full', 0.45);
t = tiledlayout(f, 1, 3, 'TileSpacing', 'compact', 'Padding', 'loose');
for i = 1:3
    ax = nexttile(t); hold(ax, 'on');
    e = sortrows(E(E.k_m == kms(i) & E.k_x <= 1.0, :), 'k_x');  % CSV holds a coarse and a fine grid
    b = sortrows(B(B.k_m == kms(i), :), 'k_x');
    plot(ax, e.k_x, e.engine_sigma, '-', 'Color', [0 114 178]/255);
    plot(ax, b.k_x, b.a1a4_sigma, '--', 'Color', [213 94 0]/255);
    plot(ax, b.k_x, b.psim_sigma, 'o', 'Color', [0 0 0], 'LineStyle', 'none', 'MarkerFaceColor', 'w', 'MarkerSize', 4.5);
    c = C(C.k_m == kms(i), :);
    plot(ax, (c.engine_lo + c.engine_hi)/2, -9, '^', 'Color', [0 114 178]/255, 'MarkerFaceColor', [0 114 178]/255, 'MarkerSize', 5);
    psim_mid = (c.psim_lo + c.psim_hi)/2; if lower(string(c.psim_at_cap)) == "true", psim_mid = NaN; end
    plot(ax, psim_mid, -9, 'd', 'Color', [0 0 0], 'MarkerFaceColor', [0 0 0], 'MarkerSize', 5);
    yline(ax, 0, 'k-', 'LineWidth', 0.5, 'HandleVisibility', 'off');
    xline(ax, 0.9, ':', 'LineWidth', 0.8, 'HandleVisibility', 'off');
    text(ax, 0.88, 17, 'batas 0,9', 'HorizontalAlignment', 'right');
    xlim(ax, [0.2 1.0]); ylim(ax, [-10 25]);
    xlabel(ax, 'Faktor reaktansi k_X (–)');
    if i == 1, ylabel(ax, '\itDecay rate\rm \sigma (s^{-1})'); end
    text(ax, 0.97, 0.96, sprintf('%s  k_m = %d', tags(i), kms(i)), 'Units', 'normalized', ...
        'HorizontalAlignment', 'right', 'VerticalAlignment', 'top', 'BackgroundColor', 'w', 'Margin', 1);
    ax.XTick = 0.2:0.2:1.0; ax.YTick = -10:5:25;
    ax.XTickLabel = strrep(compose('%g', ax.XTick), '.', ',');
end
lg = legend(nexttile(t, 1), '\itEngine\rm (M4a)', 'Model diagnostik', 'PSIM \ittier\rm 1', 'k_X kritis \itengine\rm', 'k_X kritis PSIM', 'NumColumns', 3); lg.ItemTokenSize = [18 8];
lg.Layout.Tile = 'north';
exportFig(f, fullfile(root, 'figures', 'bt-sigma-kx.png'));
