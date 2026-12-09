% fig_km_lambda.m: Bab 4.x.7, engine lambda x k_m study on D2-LR (729 points, D-136): (a) minimum damping
% ratio against loading factor lambda for k_m 0.25 / 1 / 4 (INFEASIBLE steady state drawn thin; zeta_min there is valid); (b) largest FEASIBLE
% lambda against k_m (FEASIBLE set is contiguous from lambda 0.5 at every k_m, checked in the generator run).
% Data: validation/figdata/km_lambda.csv (tools/validation_figdata.py, from validation/parametric/km_lambda.json).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
K = readtable(fullfile(root, 'figdata', 'km_lambda.csv'), 'TextType', 'string');
f = figStyle('word', 'full', 0.42);
t = tiledlayout(f, 1, 2, 'TileSpacing', 'compact', 'Padding', 'loose');
ax = nexttile(t); hold(ax, 'on');
sel = [0.25 1 4]; col = [0 114 178; 0 0 0; 213 94 0]/255; ls = ["-" "--" "-."]; mk = ["o" "s" "^"];
for i = 1:3
    k = sortrows(K(K.k_m == sel(i), :), 'lambda'); fe = k.status == "FEASIBLE";
    plot(ax, k.lambda(fe), k.zeta_min(fe), ls(i), 'Color', col(i, :));
    plot(ax, k.lambda(~fe), k.zeta_min(~fe), ':', 'Color', col(i, :), 'LineWidth', 0.6, 'HandleVisibility', 'off');
    fe = fe & abs(mod(k.lambda + 1e-9, 0.25)) < 1e-6;  % mark every 0.25 in lambda so markers stay apart
    plot(ax, k.lambda(fe), k.zeta_min(fe), mk(i), 'Color', col(i, :), 'MarkerFaceColor', col(i, :), ...
        'MarkerSize', 4, 'LineStyle', 'none', 'HandleVisibility', 'off');
end
xlim(ax, [0.5 4.5]); ylim(ax, [0 0.6]);
ax.XTick = 0.5:1:4.5; ax.XTickLabel = strrep(compose('%g', ax.XTick), '.', ',');
ax.YTick = 0:0.1:0.6; ax.YTickLabel = strrep(compose('%g', ax.YTick), '.', ',');
xlabel(ax, 'Faktor pembebanan \lambda (–)'); ylabel(ax, 'Rasio redaman minimum \zeta_{min} (–)');
lg = legend(ax, 'k_m = 0,25', 'k_m = 1', 'k_m = 4', 'NumColumns', 3); lg.Location = 'northoutside';
text(ax, 0.03, 0.96, '(a)', 'Units', 'normalized', 'VerticalAlignment', 'top');
text(ax, 0.97, 0.04, 'garis titik tipis: INFEASIBLE', 'Units', 'normalized', 'HorizontalAlignment', 'right', 'VerticalAlignment', 'bottom');
ax = nexttile(t); hold(ax, 'on');
km = unique(K.k_m); lmax = arrayfun(@(m) max(K.lambda(K.k_m == m & K.status == "FEASIBLE")), km);
plot(ax, km, lmax, '-o', 'Color', [0 0 0], 'MarkerFaceColor', 'w', 'MarkerSize', 4);
set(ax, 'XScale', 'log', 'XMinorGrid', 'off', 'XMinorTick', 'off'); xlim(ax, [0.2 5]); ylim(ax, [0 3.5]);
ax.XTick = [0.25 0.5 1 2 4]; ax.XTickLabel = strrep(compose('%g', ax.XTick), '.', ',');
ax.YTick = 0:0.5:3.5; ax.YTickLabel = strrep(compose('%g', ax.YTick), '.', ',');
xlabel(ax, 'Faktor droop k_m (–)'); ylabel(ax, '\lambda FEASIBLE maksimum (–)');
text(ax, 0.97, 0.96, '(b)', 'Units', 'normalized', 'HorizontalAlignment', 'right', 'VerticalAlignment', 'top');
exportFig(f, fullfile(root, 'figures', 'km-lambda.png'));
