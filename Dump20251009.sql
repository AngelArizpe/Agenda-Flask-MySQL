-- MySQL dump 10.13  Distrib 8.0.22, for Win64 (x86_64)
--
-- Host: localhost    Database: agenda_telefonica
-- ------------------------------------------------------
-- Server version	8.0.22

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `contactos`
--

DROP TABLE IF EXISTS `contactos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `contactos` (
  `id_contacto` int NOT NULL AUTO_INCREMENT,
  `id_usuario` int NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `telefono` varchar(20) NOT NULL,
  `correo` varchar(150) DEFAULT NULL,
  `direccion` varchar(255) DEFAULT NULL,
  `fecha_creacion` datetime DEFAULT CURRENT_TIMESTAMP,
  `favorito` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`id_contacto`),
  KEY `id_usuario` (`id_usuario`),
  CONSTRAINT `contactos_ibfk_1` FOREIGN KEY (`id_usuario`) REFERENCES `usuarios` (`id_usuario`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `contactos`
--

LOCK TABLES `contactos` WRITE;
/*!40000 ALTER TABLE `contactos` DISABLE KEYS */;
INSERT INTO `contactos` VALUES (1,1,'Gokú','648101111','','','2025-10-07 03:52:29',NULL),(2,1,'El de los lonches','6142473517','elnoviodelrose17@gmail.com','Calle sufragio efectivo no reelección #14','2025-10-07 03:54:08',NULL),(3,1,'La roca','6142583265','ayervine@gmail.com','Calle WWE #328','2025-10-07 04:01:40',NULL),(4,1,'Carnal pulpo','6147895201','prometiquenolloraria@gmail.com','Calle océano pacífico #127','2025-10-07 04:02:44',NULL),(5,2,'Billy','6481263030','billymandy@gmail.com','','2025-10-07 04:03:52',NULL),(6,2,'Mandy','6145874123','','','2025-10-07 04:04:13',NULL),(7,2,'Irving','6145302694','elpoderdelamor@gmail.com','Calle la misma que Billy #30','2025-10-07 04:04:59',NULL),(8,2,'El papá de Billy','6481142056','','','2025-10-07 04:05:22',NULL),(9,2,'La mamá de Billy','6145201212','','','2025-10-07 04:05:59',NULL),(10,2,'El primo de Billy','6481032654','','','2025-10-07 04:06:13',NULL),(11,2,'El gato de Billy','6391225487','','','2025-10-07 04:06:33',NULL),(12,2,'Drácula','6143004596','','','2025-10-07 04:06:51',NULL),(13,2,'El general Ernesto','6143285614','','','2025-10-07 04:07:30',NULL),(14,2,'Director Buena Vibra','6142316593','','','2025-10-07 04:08:10',NULL),(15,2,'La señora Claus','648413927','','','2025-10-07 04:08:41',NULL),(16,2,'El club serpiente secreta','6481332903','','','2025-10-07 04:09:02',NULL),(17,2,'El ejército','6482395860','','','2025-10-07 04:09:30',NULL),(18,2,'La tropa scout #701','6147015320','','','2025-10-07 04:09:55',NULL),(19,2,'Sandwich de pavo con ensalada','6481062432','','','2025-10-07 04:10:23',NULL),(20,1,'El cachetes','6393221790','','','2025-10-08 01:05:20',NULL),(21,3,'El Bar sinson','6142014532','','','2025-10-08 19:22:41',NULL),(22,1,'Vegetta777','6483201732','','','2025-10-08 19:28:21',NULL),(23,1,'El triple C','6142848312','','','2025-10-08 19:30:42',NULL);
/*!40000 ALTER TABLE `contactos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `usuarios`
--

DROP TABLE IF EXISTS `usuarios`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `usuarios` (
  `id_usuario` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) NOT NULL,
  `correo` varchar(150) NOT NULL,
  `contrasena_hash` varchar(255) NOT NULL,
  `fecha_creacion` datetime DEFAULT CURRENT_TIMESTAMP,
  `activo` tinyint(1) DEFAULT '1',
  PRIMARY KEY (`id_usuario`),
  UNIQUE KEY `correo` (`correo`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `usuarios`
--

LOCK TABLES `usuarios` WRITE;
/*!40000 ALTER TABLE `usuarios` DISABLE KEYS */;
INSERT INTO `usuarios` VALUES (1,'Timmy','timmyelpro@gmail.com','scrypt:32768:8:1$L0orR90mQQLk2g9u$5ab7a9244523e669898b35fc15459be471f84ab3b4130bcb1b2c472c4f874984ad2ffbffa68a967e9b927743d29c64a254634b33f5e05a7cad2119c9e230aff5','2025-10-05 07:01:45',1),(2,'Irak','elarremomos@gmail.com','scrypt:32768:8:1$GkI2GTKCMM3fOWTd$8af47debdb7424bb9cc7279da63ac0113ca2824a220481671ccdeb907867e5f61f82cde00c526f24f905cce4325e61cec60a71d6b6e2ddabb38892f583cdeb2d','2025-10-05 18:46:42',1),(3,'Milaneso','milanesoeslomaximo@gmail.com','scrypt:32768:8:1$2ikwFLIhcQcU8K0Y$77d733affee21bafa3e1771a07b220cf527e091883200f7d6fff10b2e8b3f027bfe7cc818fa35ed104484b8754ace83a08fec77b43a1b1072b5595a956048101','2025-10-05 21:03:23',1);
/*!40000 ALTER TABLE `usuarios` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-09 10:36:26
