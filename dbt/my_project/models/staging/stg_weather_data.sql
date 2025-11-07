{{ config(materialized='table') }}

WITH source AS (
    SELECT * FROM {{ source('dev', 'raw_weather_data') }}
),

dedup AS (
    SELECT *,
        ROW_NUMBER() OVER (PARTITION BY id ORDER BY inserted_at DESC) AS row_num
    FROM source
)

SELECT
    id,
    city,
    temperature,
    wind_descriptions,
    wind_speed,
    time AS weather_time_local,
    inserted_at + (utc_offset::numeric * interval '1 hour') AS inserted_at_local
FROM dedup
WHERE row_num = 1
