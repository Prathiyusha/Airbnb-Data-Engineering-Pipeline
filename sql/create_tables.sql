
CREATE DATABASE IF NOT EXISTS airbnb_dw;

USE airbnb_dw;

CREATE TABLE IF NOT EXISTS airbnb_listings (
    id BIGINT PRIMARY KEY,
    name VARCHAR(255),
    host_id BIGINT,
    host_name VARCHAR(255),
    neighbourhood_group VARCHAR(100),
    neighbourhood VARCHAR(100),
    latitude DECIMAL(10,6),
    longitude DECIMAL(10,6),
    room_type VARCHAR(100),
    price DECIMAL(10,2),
    minimum_nights INT,
    number_of_reviews INT,
    last_review DATE,
    reviews_per_month DECIMAL(10,2),
    calculated_host_listings_count INT,
    availability_365 INT,
    price_category VARCHAR(50),
    stay_type VARCHAR(50),
    host_type VARCHAR(50),
    has_reviews BOOLEAN
);
