/*
 Navicat Premium Dump SQL

 Source Server         : Local
 Source Server Type    : MySQL
 Source Server Version : 80030 (8.0.30)
 Source Host           : localhost:3306
 Source Schema         : kidney-kkn

 Target Server Type    : MySQL
 Target Server Version : 80030 (8.0.30)
 File Encoding         : 65001

 Date: 17/11/2025 21:15:57
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for dataset
-- ----------------------------
DROP TABLE IF EXISTS `dataset`;
CREATE TABLE `dataset`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `age` float NULL DEFAULT NULL,
  `bp` float NULL DEFAULT NULL,
  `sg` float NULL DEFAULT NULL,
  `al` float NULL DEFAULT NULL,
  `su` float NULL DEFAULT NULL,
  `rbc` float NULL DEFAULT NULL,
  `pc` float NULL DEFAULT NULL,
  `pcc` float NULL DEFAULT NULL,
  `ba` float NULL DEFAULT NULL,
  `bgr` float NULL DEFAULT NULL,
  `bu` float NULL DEFAULT NULL,
  `sc` float NULL DEFAULT NULL,
  `sod` float NULL DEFAULT NULL,
  `pot` float NULL DEFAULT NULL,
  `hemo` float NULL DEFAULT NULL,
  `pvc` float NULL DEFAULT NULL,
  `wbcc` float NULL DEFAULT NULL,
  `rbcc` float NULL DEFAULT NULL,
  `htn` float NULL DEFAULT NULL,
  `dm` float NULL DEFAULT NULL,
  `cad` float NULL DEFAULT NULL,
  `appet` float NULL DEFAULT NULL,
  `pe` float NULL DEFAULT NULL,
  `ane` float NULL DEFAULT NULL,
  `class` float NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of dataset
-- ----------------------------
INSERT INTO `dataset` VALUES (1, 48, 80, 1.02, 1, 0, NULL, 0, 0, 0, 121, 36, 1.2, NULL, NULL, 15.4, 44, 7800, 5.2, 1, 1, 0, 1, 0, 0, 1);
INSERT INTO `dataset` VALUES (2, 22, 23, 23, 23, 23, 1, 1, 1, 1, 23, 23, 23, 23, 23, 23, 23, 34, 45, 1, 1, 1, 1, 1, 1, 1);
INSERT INTO `dataset` VALUES (3, 45, 88, 45, 43, 45, 1, 1, 0, 0, 23, 33, 32, 32, 23, 23, 23, 23, 43, 0, 0, 0, 1, 0, 0, 1);

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `email` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password` varchar(225) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (2, 'admin@gmail.com', 'pbkdf2:sha256:600000$MLz6HgXR5q4bNO6q$bae97159b7beaa4b489a3db8ffda9638a0d4f255a54ca8cc2ea8daa4200d3fe5');

SET FOREIGN_KEY_CHECKS = 1;
