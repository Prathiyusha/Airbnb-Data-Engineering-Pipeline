
USE airbnb_dw;

-- Query 1: Number of listings by neighbourhood group
SELECT
    neighbourhood_group,
    COUNT(*) AS total_listings
FROM airbnb_listings
GROUP BY neighbourhood_group
ORDER BY total_listings DESC;


-- Query 2: Average price by room type
SELECT
    room_type,
    COUNT(*) AS total_listings,
    ROUND(AVG(price), 2) AS average_price
FROM airbnb_listings
GROUP BY room_type
ORDER BY average_price DESC;


-- Query 3: Top 10 expensive neighbourhoods
SELECT
    neighbourhood,
    COUNT(*) AS total_listings,
    ROUND(AVG(price), 2) AS average_price
FROM airbnb_listings
GROUP BY neighbourhood
HAVING COUNT(*) >= 100
ORDER BY average_price DESC
LIMIT 10;


-- Query 4: Top 10 hosts managing multiple listings
SELECT
    host_id,
    host_name,
    calculated_host_listings_count,
    COUNT(*) AS actual_listings
FROM airbnb_listings
GROUP BY
    host_id,
    host_name,
    calculated_host_listings_count
HAVING COUNT(*) > 1
ORDER BY actual_listings DESC
LIMIT 10;


-- Query 5: Listings by price category
SELECT
    price_category,
    COUNT(*) AS total_listings,
    ROUND(AVG(price), 2) AS average_price
FROM airbnb_listings
GROUP BY price_category
ORDER BY average_price;


-- Query 6: Review activity by room type
SELECT
    room_type,
    COUNT(*) AS total_listings,
    SUM(CASE WHEN has_reviews = 1 THEN 1 ELSE 0 END)
        AS listings_with_reviews,
    ROUND(
        SUM(CASE WHEN has_reviews = 1 THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS review_percentage
FROM airbnb_listings
GROUP BY room_type
ORDER BY review_percentage DESC;


-- Query 7: Availability analysis by neighbourhood group
SELECT
    neighbourhood_group,
    COUNT(*) AS total_listings,
    ROUND(AVG(availability_365), 2) AS average_available_days,
    SUM(CASE WHEN availability_365 = 365 THEN 1 ELSE 0 END)
        AS available_all_year
FROM airbnb_listings
GROUP BY neighbourhood_group
ORDER BY average_available_days DESC;
