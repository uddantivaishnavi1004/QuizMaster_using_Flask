-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: quiz_db
-- ------------------------------------------------------
-- Server version	8.0.43

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `admindata`
--

DROP TABLE IF EXISTS `admindata`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `admindata` (
  `adminid` binary(16) NOT NULL,
  `admin_username` varchar(50) DEFAULT NULL,
  `admin_email` varchar(50) DEFAULT NULL,
  `admin_password` varbinary(255) DEFAULT NULL,
  PRIMARY KEY (`adminid`),
  UNIQUE KEY `admin_email` (`admin_email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `admindata`
--

LOCK TABLES `admindata` WRITE;
/*!40000 ALTER TABLE `admindata` DISABLE KEYS */;
INSERT INTO `admindata` VALUES (_binary '+\Ê/\×\î\ğµÂ´ŒÛª','Vaishnavi','uddantivaishnavi1004@gmail.com',_binary '$2b$12$GQffpunvgFT.Bw/gpdFLoeGBU9sO19BQ3Klw9g2XewcGqemke7G7S');
/*!40000 ALTER TABLE `admindata` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `questions`
--

DROP TABLE IF EXISTS `questions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `questions` (
  `question_id` int NOT NULL AUTO_INCREMENT,
  `question` text NOT NULL,
  `opt1` text NOT NULL,
  `opt2` text NOT NULL,
  `opt3` text NOT NULL,
  `opt4` text NOT NULL,
  `correct_opt` int NOT NULL,
  `created_by` binary(16) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `category` varchar(50) NOT NULL,
  PRIMARY KEY (`question_id`),
  KEY `created_by` (`created_by`),
  CONSTRAINT `questions_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `admindata` (`adminid`)
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `questions`
--

LOCK TABLES `questions` WRITE;
/*!40000 ALTER TABLE `questions` DISABLE KEYS */;
INSERT INTO `questions` VALUES (4,'HTML stands for','Hyper Transfer Markup Language','Hyper Text Markup Language','High Text Markup Language','Hyper Tool Markup Language',2,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:53:24','html'),(5,'Which tag is used to create a paragraph?','<p>','<para>','<text>','<pg>',1,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:54:12','html'),(6,'Which tag creates a line break?','<break>','<lb>','<br>','<line>',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:54:43','html'),(7,'Which tag is used to insert an image','<image>','<img>','<src>','<pic>',2,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:55:14','html'),(8,'Which attribute provides a hyperlink address?','src','link','href','url',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:55:47','html'),(9,'CSS stands for','Color Style Sheet','Cascading Style Sheets','Creative Style System','Computer Style Sheets',2,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:56:20','css'),(10,'Which property changes text color?','font-color','text-color','color','background',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:56:56','css'),(11,'How do you select a class named box?','#box','.box','box','*box',2,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:57:32','css'),(12,'Which property controls background color?','bgcolor','color','background-color','background-image',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:58:06','css'),(13,'Which property controls text size?','font-style','text-size','font-size','size',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:58:39','css'),(14,'Python is a','Low-level language','Machine language','High-level language','Assembly language',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:59:17','python'),(15,'Which keyword defines a function?','fun','function','define','def',4,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 06:59:43','python'),(16,'Which symbol is used for comments?','//','#','/**/','<!-- --!>',2,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 07:00:24','python'),(17,'Which function prints output?','output()','echo()','print()','display()',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 07:00:56','python'),(18,'Which data type stores multiple values?','int','float','list','char',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 07:01:44','python'),(19,'SQL stands for','Structured Query Language','Simple Query Language','Sequential Query Language','Structured Question Language',1,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 07:02:34','sql'),(20,'Which command retrieves data?','GET','SELECT','FETCH','READ',2,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 07:03:06','sql'),(21,'Which command inserts data?','ADD','UPDATE','INSERT','CREATE',3,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 07:03:36','sql'),(22,'Which clause filters rows?','WHERE','GROUP BY','ORDER BY','HAVING',1,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 07:04:05','sql'),(23,'Which command creates a table?','MAKE','CREATE','BUILD','ADD',2,_binary '+\Ê/\×\î\ğµÂ´ŒÛª','2025-12-14 07:04:32','sql');
/*!40000 ALTER TABLE `questions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `quiz_results`
--

DROP TABLE IF EXISTS `quiz_results`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `quiz_results` (
  `result_id` int NOT NULL AUTO_INCREMENT,
  `user_id` binary(16) NOT NULL,
  `score` int NOT NULL,
  `total_question` int NOT NULL,
  `attempted_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `category` varchar(20) NOT NULL,
  PRIMARY KEY (`result_id`),
  KEY `fk_quiz_user` (`user_id`),
  CONSTRAINT `fk_quiz_user` FOREIGN KEY (`user_id`) REFERENCES `userdata` (`userid`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `quiz_results`
--

LOCK TABLES `quiz_results` WRITE;
/*!40000 ALTER TABLE `quiz_results` DISABLE KEYS */;
INSERT INTO `quiz_results` VALUES (1,_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª',2,2,'2025-12-13 18:10:56',''),(2,_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª',1,2,'2025-12-13 18:20:14',''),(3,_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª',4,5,'2025-12-14 07:22:30',''),(4,_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª',3,5,'2025-12-14 07:44:39','css'),(5,_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª',5,5,'2025-12-14 08:22:35','html'),(6,_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª',5,5,'2025-12-14 08:23:11','sql'),(7,_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª',5,5,'2025-12-14 08:23:31','python'),(8,_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª',0,5,'2025-12-14 09:13:26','html');
/*!40000 ALTER TABLE `quiz_results` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user_responses`
--

DROP TABLE IF EXISTS `user_responses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user_responses` (
  `response_id` int NOT NULL AUTO_INCREMENT,
  `result_id` int DEFAULT NULL,
  `question_id` int DEFAULT NULL,
  `selected_option` int DEFAULT NULL,
  PRIMARY KEY (`response_id`),
  KEY `result_id` (`result_id`),
  KEY `question_id` (`question_id`),
  CONSTRAINT `user_responses_ibfk_1` FOREIGN KEY (`result_id`) REFERENCES `quiz_results` (`result_id`),
  CONSTRAINT `user_responses_ibfk_2` FOREIGN KEY (`question_id`) REFERENCES `questions` (`question_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user_responses`
--

LOCK TABLES `user_responses` WRITE;
/*!40000 ALTER TABLE `user_responses` DISABLE KEYS */;
/*!40000 ALTER TABLE `user_responses` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `userdata`
--

DROP TABLE IF EXISTS `userdata`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `userdata` (
  `userid` binary(16) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `user_email` varchar(50) DEFAULT NULL,
  `user_password` varbinary(255) DEFAULT NULL,
  PRIMARY KEY (`userid`),
  UNIQUE KEY `user_email` (`user_email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `userdata`
--

LOCK TABLES `userdata` WRITE;
/*!40000 ALTER TABLE `userdata` DISABLE KEYS */;
INSERT INTO `userdata` VALUES (_binary 'C3\ï/\Ø<\ğµÂ´ŒÛª','Teju','uddantivaishnavi1004@gmail.com',_binary '$2b$12$sysSG/O3/0LUmY11uWbYMu62h9lhWzs2o5vYoEM9Ae/idJ6Z1FbNm');
/*!40000 ALTER TABLE `userdata` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-12-14 14:55:06
