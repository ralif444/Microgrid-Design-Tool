% fig_growth.m: growing modes, inverter-1 frequency, PSIM against the engine eigenvalue.
% growth-layer1 (Bab 4.x.3): (a) D2-AB (SS-02, reported only, D-123), (b) D2-LF (SS-02, finding F1).
% growth-layer2 (Bab 4.x.4): SM-01 on D2-AB, (a) with L_c (tier A, FAIL cause (4)), (b) without L_c
% (SM-01-NLC, diagnostic); shown from the 0.3 s droop release, up to the first LIM = 1. Fit window shaded; envelopes
% f_ref +/- A e^{sigma (t - t_from)} with sigma from the PSIM matrix-pencil fit (m5 eig, the verdict call)
% and from the engine M4a eigenvalue; f_ref = engine M1 frequency, A = largest |f - f_ref| in the last fitted cycle, at t_to (drawing aid, both envelopes share it).
% Data: validation/figdata/growth_series.csv, growth_fits.csv (tools/validation_figdata.py).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
S = readtable(fullfile(root, 'figdata', 'growth_series.csv'), 'TextType', 'string');
F = readtable(fullfile(root, 'figdata', 'growth_fits.csv'), 'TextType', 'string');
make(S, F, ["d2ab_l1" "d2lf_l1"], ["(a)  D2-AB" "(b)  D2-LF"], {[0 0.3], [0 5]}, {0:0.05:0.3, 0:1:5}, ...
    'PSIM \ittier\rm 1', fullfile(root, 'figures', 'growth-layer1.png'));  % (a) ends with the fit window: past 0.3 s the swing leaves any useful scale
make(S, F, ["d2ab_l2" "d2ab_l2_nolc"], ["(a)  dengan L_c" "(b)  tanpa L_c"], {[0.3 0.85], [0.3 0.53]}, ...
    {0.3:0.1:0.8, 0.3:0.05:0.5}, 'PSIM \ittier\rm 2', fullfile(root, 'figures', 'growth-layer2.png'));

function make(S, F, cases, tag, xr, xt, psimName, out)
f = figStyle('word', 'full', 0.75);
t = tiledlayout(f, 2, 1, 'TileSpacing', 'compact', 'Padding', 'loose');
for k = 1:2
    ax = nexttile(t); growthTile(ax, S(S.id == cases(k), :), F(F.id == cases(k), :), xr{k}, xt{k}, tag(k), k == 1, psimName);
end
xlabel(ax, 'Waktu (s)');
exportFig(f, out);
end

function growthTile(ax, s, fit, xr, xt, tag, withLegend, psimName)
hold(ax, 'on'); ax.Layer = 'top';  % grid over the shaded fit window
te = linspace(fit.t_from_s, fit.t_to_s, 400);
yl = fit.f_ref_hz + 1.15 * fit.amp_hz * [-1 1];
patch(ax, [fit.t_from_s fit.t_to_s fit.t_to_s fit.t_from_s], yl([1 1 2 2]), [0.9 0.9 0.9], 'EdgeColor', 'none', 'HandleVisibility', 'off');
h1 = plot(ax, s.t_s, s.f_inv1_hz, '-', 'Color', [213 94 0]/255, 'LineWidth', 0.5);
envP = fit.amp_hz * exp(fit.sigma_psim * (te - fit.t_to_s));
envE = fit.amp_hz * exp(fit.sigma_m4a * (te - fit.t_to_s));
h2 = plot(ax, te, fit.f_ref_hz + [envP; -envP], ':', 'Color', [0 158 115]/255, 'LineWidth', 1.2);
h3 = plot(ax, te, fit.f_ref_hz + [envE; -envE], '--', 'Color', [0 114 178]/255, 'LineWidth', 1.2);  % engine on top
xlim(ax, xr); ylim(ax, yl); ax.XTick = xt; ax.XTickLabel = strrep(compose('%g', xt), '.', ',');
nd = max(0, -floor(log10(min(diff(ax.YTick))) + 1e-9));  % decimals from the tick step
ax.YTickLabel = strrep(compose(sprintf('%%.%df', nd), ax.YTick), '.', ',');
ylabel(ax, 'Frekuensi f_{INV1} (Hz)');
txt = sprintf('%s   \\sigma_{PSIM} = %+.2f s^{-1},  \\sigma_{M4a} = %+.2f s^{-1}', tag, fit.sigma_psim, fit.sigma_m4a);
text(ax, 0.02, 0.93, strrep(txt, '.', ','), 'Units', 'normalized', 'VerticalAlignment', 'top', 'BackgroundColor', 'w', 'Margin', 1);
if withLegend
    lg = legend(ax, [h1 h2(1) h3(1)], psimName, '\itEnvelope\rm fit PSIM', '\itEnvelope engine\rm (M4a)', 'NumColumns', 3);
    lg.Layout.Tile = 'north';
end
end
