% fig_delay_offset.m: Bab 4.x.3, finding F2 (RESULTS_LAYER1 §3): the PSIM one-step control-to-power delay.
% (a) steady error PSIM − engine (`m5 steady`, M1) at 5 µs divided by the one at 10 µs, D1 and D2-LR; the line
% Δt/10 µs is the prediction for an error proportional to the time step. (b)(c) NRMSE (`m5 series`, Eq. 13.6) of
% DR-01 and DR-02 on D2-LR against the PSIM time step, the signals that failed at 10 µs; dotted: limit 0.05.
% Data: validation/figdata/delay_offset.csv (tools/validation_figdata.py).
here = fileparts(mfilename('fullpath')); root = fullfile(here, '..', '..');
addpath(fullfile(getenv('USERPROFILE'),'Desktop','K-Bahan Belajar','Research','matlab-style'));
D = readtable(fullfile(root, 'figdata', 'delay_offset.csv'), 'TextType', 'string');
dec = @(v, fmt) strrep(compose(fmt, v), '.', ',');
f = figStyle('word', 'full', 0.42);
t = tiledlayout(f, 1, 3, 'TileSpacing', 'compact', 'Padding', 'loose');

% (a) ratio of the steady errors, per quantity
ax = nexttile(t); hold(ax, 'on');
S = D(D.kind == "steady", :);
recs = ["d1_M1" "d2-lr_M1"]; mk = ["o" "s"]; mc = [0 0 0; 0 114 178]/255;
plot(ax, [0 10], [0 1], ':', 'Color', [0.3 0.3 0.3], 'LineWidth', 0.8);
for k = 1:2
    R = S(S.record == recs(k), :);
    q = unique(R.quantity);
    r5 = arrayfun(@(x) R.value(R.quantity == x & R.dt_us == 5) / R.value(R.quantity == x & R.dt_us == 10), q);
    plot(ax, 5 + 0.25*(2*k - 3) + zeros(size(r5)), r5, mk(k), 'Color', mc(k,:), 'MarkerSize', 4, 'LineWidth', 0.8);
    plot(ax, 10 + 0.25*(2*k - 3), 1, mk(k), 'Color', mc(k,:), 'MarkerSize', 4, 'LineWidth', 0.8, 'HandleVisibility', 'off');
end
xlim(ax, [0 11]); ylim(ax, [0 1.1]); ax.XTick = [0 5 10]; ax.YTick = 0:0.25:1;
ax.YTickLabel = dec(ax.YTick, '%.2f');
xlabel(ax, '\Deltat PSIM (\mus)'); ylabel(ax, 'Galat tunak / galat pada 10 \mus');
lg = legend(ax, '\propto \Deltat', 'D1', 'D2-LR', 'Location', 'southeast'); lg.ItemTokenSize = [12 6];
text(ax, 0.05, 0.93, "(a)  tunak (M1)", 'Units', 'normalized', 'VerticalAlignment', 'top', 'BackgroundColor', 'w', 'Margin', 1);

% (b)(c) NRMSE against the time step
q = ["Q_INV1" "Q_INV2" "V_INV1T" "V_INV2T"];
qn = ["Q_{INV1}" "Q_{INV2}" "V_{INV1T}" "V_{INV2T}"];
oi = [230 159 0; 86 180 233; 0 158 115; 204 121 167]/255; ls = ["-" "--" "-." ":"]; mks = ["o" "s" "^" "d"];
cases = ["d2-lr_DR-01" "d2-lr_DR-02"]; tg = ["(b)  DR-01" "(c)  DR-02"];
for c = 1:2
    ax = nexttile(t); hold(ax, 'on');
    for k = 1:4
        R = D(D.kind == "nrmse" & D.record == cases(c) & D.quantity == q(k), :);
        R = sortrows(R, 'dt_us');
        plot(ax, R.dt_us, R.value, ls(k), 'Marker', mks(k), 'Color', oi(k,:), 'LineWidth', 1.0, 'MarkerSize', 4);
    end
    yline(ax, 0.05, ':', 'Color', [0 0 0], 'LineWidth', 0.8);
    ax.XScale = 'log'; ax.XMinorGrid = 'off'; ax.XMinorTick = 'off'; xlim(ax, [1 12]); ax.XTick = [1.25 2.5 5 10]; ax.XTickLabel = dec(ax.XTick, '%g');
    ylim(ax, [0 0.25]); ax.YTick = 0:0.05:0.25; ax.YTickLabel = dec(ax.YTick, '%.2f');
    xlabel(ax, '\Deltat PSIM (\mus)');
    if c == 1, ylabel(ax, 'NRMSE'); else, ax.YTickLabel = {}; end
    text(ax, 0.05, 0.93, tg(c), 'Units', 'normalized', 'VerticalAlignment', 'top', 'BackgroundColor', 'w', 'Margin', 1);
    if c == 1, lg = legend(ax, [qn "Batas 0,05"], 'NumColumns', 5); lg.Layout.Tile = 'north'; end
end
exportFig(f, fullfile(root, 'figures', 'delay-offset.png'));
