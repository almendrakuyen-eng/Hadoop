USE evaluacion;

-- I1: Cantidad de aeronaves por rango de altitud
SELECT
    CASE
        WHEN LOWER(TRIM(alt_baro)) = 'ground' THEN 'Ground'
        WHEN CAST(alt_baro AS DOUBLE) < 10000 THEN 'Baja'
        WHEN CAST(alt_baro AS DOUBLE) < 25000 THEN 'Media'
        ELSE 'Alta'
    END AS rango_altitud,
    COUNT(*) AS cantidad_aeronaves
FROM aeronaves
WHERE LOWER(TRIM(alt_baro)) = 'ground'
   OR alt_baro RLIKE '^[0-9]+(\\.[0-9]+)?$'
GROUP BY
    CASE
        WHEN LOWER(TRIM(alt_baro)) = 'ground' THEN 'Ground'
        WHEN CAST(alt_baro AS DOUBLE) < 10000 THEN 'Baja'
        WHEN CAST(alt_baro AS DOUBLE) < 25000 THEN 'Media'
        ELSE 'Alta'
    END
ORDER BY rango_altitud;

-- I2: Velocidad promedio en nudos por rango de altitud
SELECT
    CASE
        WHEN CAST(alt_baro AS DOUBLE) < 10000 THEN 'Baja'
        WHEN CAST(alt_baro AS DOUBLE) < 25000 THEN 'Media'
        ELSE 'Alta'
    END AS rango_altitud,
    ROUND(AVG(gs), 2) AS velocidad_promedio_nudos
FROM aeronaves
WHERE alt_baro RLIKE '^[0-9]+(\\.[0-9]+)?$'
  AND gs IS NOT NULL
  AND gs >= 0
GROUP BY
    CASE
        WHEN CAST(alt_baro AS DOUBLE) < 10000 THEN 'Baja'
        WHEN CAST(alt_baro AS DOUBLE) < 25000 THEN 'Media'
        ELSE 'Alta'
    END
ORDER BY rango_altitud;
EOFcd ~/Evaluacion_Recuperativa

cat > codigo/indicadores.hql <<'EOF'
USE evaluacion;

-- I1: Cantidad de aeronaves por rango de altitud
SELECT
    CASE
        WHEN LOWER(TRIM(alt_baro)) = 'ground' THEN 'Ground'
        WHEN CAST(alt_baro AS DOUBLE) < 10000 THEN 'Baja'
        WHEN CAST(alt_baro AS DOUBLE) < 25000 THEN 'Media'
        ELSE 'Alta'
    END AS rango_altitud,
    COUNT(*) AS cantidad_aeronaves
FROM aeronaves
WHERE LOWER(TRIM(alt_baro)) = 'ground'
   OR alt_baro RLIKE '^[0-9]+(\\.[0-9]+)?$'
GROUP BY
    CASE
        WHEN LOWER(TRIM(alt_baro)) = 'ground' THEN 'Ground'
        WHEN CAST(alt_baro AS DOUBLE) < 10000 THEN 'Baja'
        WHEN CAST(alt_baro AS DOUBLE) < 25000 THEN 'Media'
        ELSE 'Alta'
    END
ORDER BY rango_altitud;

-- I2: Velocidad promedio en nudos por rango de altitud
SELECT
    CASE
        WHEN CAST(alt_baro AS DOUBLE) < 10000 THEN 'Baja'
        WHEN CAST(alt_baro AS DOUBLE) < 25000 THEN 'Media'
        ELSE 'Alta'
    END AS rango_altitud,
    ROUND(AVG(gs), 2) AS velocidad_promedio_nudos
FROM aeronaves
WHERE alt_baro RLIKE '^[0-9]+(\\.[0-9]+)?$'
  AND gs IS NOT NULL
  AND gs >= 0
GROUP BY
    CASE
        WHEN CAST(alt_baro AS DOUBLE) < 10000 THEN 'Baja'
        WHEN CAST(alt_baro AS DOUBLE) < 25000 THEN 'Media'
        ELSE 'Alta'
    END
ORDER BY rango_altitud;
