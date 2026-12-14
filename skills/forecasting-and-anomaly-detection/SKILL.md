---
name: forecasting-and-anomaly-detection
description: "Use when building or reviewing forecasts (demand, load, revenue) or anomaly detection on time series, including baselines, backtesting, thresholds, seasonality, and monitoring. Use para construir ou revisar previsões (demanda, carga, receita) ou detecção de anomalias em séries temporais: linhas de base, backtesting, limiares, sazonalidade e monitoramento."
---

# Time-series forecasting and anomaly detection

This skill covers **forecasting future values and detecting unusual behavior**. See [time-series-data-modeling](../time-series-data-modeling/SKILL.md) for storage, [machine-learning-development](../machine-learning-development/SKILL.md) for the model lifecycle, [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) for operational alerts, and [autoscaling-and-capacity-management](../autoscaling-and-capacity-management/SKILL.md) for capacity planning.

## Part 1 — Reading and planning

1. Define the decision the forecast supports, such as buying inventory, sizing capacity, or investigating a deviation. Record the horizon, granularity, cost of overestimation and underestimation, and required accuracy.
2. Inspect the series for trends, daily, weekly, or annual seasonality, holidays and events, gaps, level shifts, outliers, and changes to metric definitions. Check the time zone and handling of late data.
3. Establish simple baselines such as the last value, an average for the same time in the previous week, and a moving average. Require more complex models to outperform them.
4. Define backtests using rolling windows in chronological order. Select suitable metrics, such as weighted absolute percentage error, squared error, or interval coverage. Measure performance by segment and horizon.
5. For anomaly detection, define what counts as a business anomaly, the tolerance for false positives, and the expected response to an alert.

In **read-only mode**, deliver findings about existing forecasts or detectors using `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the project untouched.

## Part 2 — Implementation and validation

1. Fit the simplest models that suit the series, such as exponential smoothing, seasonal models, or regression with calendar features. Use more complex models when enough data is available and backtests demonstrate a gain.
2. Produce prediction intervals alongside point estimates and verify calibration. A 90% interval should contain about 90% of actual outcomes.
3. Detect anomalies using residuals against the expected forecast, adaptive thresholds by hour and weekday, and minimum persistence to limit isolated alerts. Account for known maintenance windows and launches as events.
4. Review alerts with the people who respond to them. Tune thresholds to the acceptable false-positive rate and record whether each alert was confirmed or false.
5. Monitor recent production error against backtest error, series drift, and changes in behavior. Schedule retraining and fall back to the baseline if the model deteriorates.

## Deliverables

Deliver the problem and supported decision, series analysis, baseline comparison, backtest results, intervals, alert thresholds, monitoring and retraining plans, and known limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To forecast a store's daily demand, compare a seasonal model with an average from the corresponding prior-week period over 12 backtest windows. Deliver 90% intervals and alert when actual sales deviate from the forecast range for the hour.

## Related skills

- [time-series-data-modeling](../time-series-data-modeling/SKILL.md) to store and aggregate measurements.
- [machine-learning-development](../machine-learning-development/SKILL.md) for training, evaluation, and deployment.
- [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) to route actionable alerts.

In a partial installation, apply the equivalent minimum checks and record any pending work.
