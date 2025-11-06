-- Update staff member name from incorrect parsing to correct name
-- User email: kanishkakanagaraj23102005@gmail.com
-- Correct name: KANISHKA K

-- Update CustomUser table
UPDATE main_app_customuser 
SET first_name = 'KANISHKA', last_name = 'K'
WHERE email = 'kanishkakanagaraj23102005@gmail.com';

-- Update Staff table name field
UPDATE main_app_staff 
SET name = 'KANISHKA K'
WHERE admin_id = (
    SELECT id FROM main_app_customuser 
    WHERE email = 'kanishkakanagaraj23102005@gmail.com'
);

-- Verify the changes
SELECT 
    u.email,
    u.first_name,
    u.last_name,
    s.name as staff_name,
    s.course_id
FROM main_app_customuser u
LEFT JOIN main_app_staff s ON s.admin_id = u.id
WHERE u.email = 'kanishkakanagaraj23102005@gmail.com';