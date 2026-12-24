% fig_bt_critical_km.m: Bab 4.x.5, critical reactor factor k_X against droop factor k_m:
% engine (M4a bracket mid) against the PSIM layer-1 bisection brackets; k_m 4 still MARGINAL at the cap 0.9.
% Data: validation/figdata/critical_kx.csv (tools/validation_figdata.py).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
C = readtable(fullfile(root, 'figdata', 'critical_kx.csv'));
P = C(~isnan(C.psim_lo), :);
cap = lower(string(P.psim_at_cap)) == "true";
mid = (P.psim_lo + P.psim_hi)/2;
f = figStyle('word', 'half', 1.0);
t = tiledlayout(f, 1, 1, 'Padding', 'loose');
ax = nexttile(t); hold(ax, 'on');
plot(ax, C.k_m, (C.engine_lo + C.engine_hi)/2, '-o', 'Color', [0 114 178]/255, 'MarkerSize', 3, 'MarkerFaceColor', [0 114 178]/255);
errorbar(ax, P.k_m(~cap), mid(~cap), mid(~cap) - P.psim_lo(~cap), P.psim_hi(~cap) - mid(~cap), 's', ...
    'Color', [0 0 0], 'MarkerFaceColor', 'w', 'MarkerSize', 5, 'LineStyle', 'none', 'CapSize', 4);
plot(ax, P.k_m(cap), mid(cap), '^', 'Color', [0 0 0], 'MarkerFaceColor', [0 0 0], 'MarkerSize', 5, 'LineStyle', 'none');
yline(ax, 0.9, ':', 'LineWidth', 0.8, 'HandleVisibility', 'off');
text(ax, 0.27, 0.88, 'batas k_X = 0,9', 'VerticalAlignment', 'top');
set(ax, 'XScale', 'log', 'XMinorGrid', 'off', 'XMinorTick', 'off'); xlim(ax, [0.2 5]); ylim(ax, [0 1]);
ax.XTick = [0.25 0.5 1 2 4]; ax.XTickLabel = strrep(compose('%g', ax.XTick), '.', ',');
ax.YTick = 0:0.2:1; ax.YTickLabel = strrep(compose('%g', ax.YTick), '.', ',');
xlabel(ax, 'Faktor droop k_m (–)'); ylabel(ax, 'k_X kritis (–)');
lg = legend(ax, '\itEngine\rm (M4a)', 'PSIM \ittier\rm 1', 'PSIM \ittier\rm 1: \geq 0,9', 'NumColumns', 1);
lg.Layout.Tile = 'north';
exportFig(f, fullfile(root, 'figures', 'bt-critical-km.png'));
