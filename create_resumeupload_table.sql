-- Create the main_app_resumeupload table
CREATE TABLE IF NOT EXISTS `main_app_resumeupload` (
    `id` int(11) NOT NULL AUTO_INCREMENT,
    `resume` varchar(100) NOT NULL,
    `created_at` datetime(6) NOT NULL,
    `processed` tinyint(1) NOT NULL DEFAULT 0,
    `processed_at` datetime(6) DEFAULT NULL,
    `processing_error` longtext NOT NULL,
    `uploaded_by_id` int(11) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `main_app_resumeupload_uploaded_by_id_fk` (`uploaded_by_id`),
    CONSTRAINT `main_app_resumeupload_uploaded_by_id_fk` 
        FOREIGN KEY (`uploaded_by_id`) 
        REFERENCES `main_app_customuser` (`id`) 
        ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
