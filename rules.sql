-- Reference calculation; all monetary amounts in USD.
SELECT case_id, market, annual_units, survey_n, competition_index, launch_cost_usd,
       ROUND(annual_units * (price_usd-unit_variable_cost_usd)-launch_cost_usd,2) AS projected_contribution,
       CASE WHEN annual_units IS NULL OR price_usd IS NULL
                 OR unit_variable_cost_usd IS NULL OR launch_cost_usd IS NULL
                 OR survey_n IS NULL THEN 'MISSING_DATA'
            WHEN launch_cost_usd > 200000 THEN 'OVER_BUDGET'
            WHEN survey_n < 200 THEN 'LOW_SAMPLE'
            ELSE 'ELIGIBLE' END AS eligibility
FROM markets
ORDER BY case_id, projected_contribution DESC;
