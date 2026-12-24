% fig_bt_layer2.m: Bab 4.x.5, layer 2 at k_m 1: sigma against k_X, PSIM layer 2 with and without L_c,
% engine with L_c (layer-2 prediction, at the run points only), PSIM layer 1 and engine M4a for reference.
% Data: validation/figdata/boundary_points.csv, engine_sigma_kx.csv (tools/validation_figdata.py).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
E = readtable(fullfile(root, 'figdata', 'engine_sigma_kx.csv'));
B = readtable(fullfile(root, 'figdata', 'boundary_points.csv'), 'TextType', 'string');
e = sortrows(E(E.k_m == 1 & E.k_x <= 0.6, :), 'k_x');  % CSV holds a coarse and a fine grid
L1 = sortrows(B(B.layer == 1 & B.k_m == 1, :), 'k_x');
L2 = sortrows(B(B.layer == 2 & ismissing(B.variant), :), 'k_x');
N = B(B.variant == "no_Lc", :);
f = figStyle('word', 'full', 0.55);
t = tiledlayout(f, 1, 1, 'Padding', 'loose');
ax = nexttile(t); hold(ax, 'on');
plot(ax, e.k_x, e.engine_sigma, '-', 'Color', [0 114 178]/255);
plot(ax, L2.k_x, L2.engine_sigma_m4a_or_with_lc, ':s', 'Color', [0 158 115]/255, 'MarkerSize', 4);
plot(ax, L1.k_x, L1.psim_sigma, 'o', 'Color', [0 0 0], 'LineStyle', 'none', 'MarkerFaceColor', 'w', 'MarkerSize', 4.5);
plot(ax, L2.k_x, L2.psim_sigma, '^', 'Color', [213 94 0]/255, 'LineStyle', 'none', 'MarkerFaceColor', [213 94 0]/255, 'MarkerSize', 4.5);
plot(ax, N.k_x, N.psim_sigma, 'v', 'Color', [204 121 167]/255, 'LineStyle', 'none', 'MarkerFaceColor', [204 121 167]/255, 'MarkerSize', 5);
plot(ax, N.k_x, N.a1a4_sigma, 'd', 'Color', [0 0 0], 'LineStyle', 'none', 'MarkerSize', 5);
yline(ax, 0, 'k-', 'LineWidth', 0.5, 'HandleVisibility', 'off');
xlim(ax, [0.1 0.6]); ylim(ax, [-8 16]);
xlabel(ax, 'Faktor reaktansi k_X (–)'); ylabel(ax, '\itDecay rate\rm \sigma (s^{-1})');
lg = legend(ax, '\itEngine\rm M4a (tanpa L_c)', '\itEngine\rm dengan L_c', 'PSIM \ittier\rm 1', 'PSIM \ittier\rm 2', ...
    'PSIM \ittier\rm 2 tanpa L_c', 'Model diagnostik tanpa L_c', 'NumColumns', 3); lg.ItemTokenSize = [18 8];
lg.Layout.Tile = 'north';
ax.XTick = 0.1:0.1:0.6; ax.XTickLabel = strrep(compose('%g', ax.XTick), '.', ',');
ax.YTick = -8:4:16;
exportFig(f, fullfile(root, 'figures', 'bt-layer2.png'));
