-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 06-08-2025 a las 03:54:27
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `nequi`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `bolsillo`
--

CREATE TABLE `bolsillo` (
  `id` int(11) NOT NULL,
  `nombre` varchar(50) NOT NULL,
  `saldo` int(11) NOT NULL,
  `usuario_FK` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `bolsillo`
--

INSERT INTO `bolsillo` (`id`, `nombre`, `saldo`, `usuario_FK`) VALUES
(1, 'Bolsillo 1', 500000, 1),
(2, 'Bolsillo 2', 200000, 2),
(3, 'Bolsillo 1', 0, 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `transaccion`
--

CREATE TABLE `transaccion` (
  `id` int(11) NOT NULL,
  `monto` int(11) NOT NULL,
  `tipo` varchar(30) NOT NULL,
  `fecha` datetime NOT NULL,
  `bolsillo_fk` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuario`
--

CREATE TABLE `usuario` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `apellido` varchar(100) NOT NULL,
  `numtelefono` varchar(20) NOT NULL,
  `correo` varchar(100) NOT NULL,
  `password` varchar(4) NOT NULL,
  `estado` tinyint(4) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuario`
--

INSERT INTO `usuario` (`id`, `nombre`, `apellido`, `numtelefono`, `correo`, `password`, `estado`) VALUES
(1, 'Jennifer Andrea', 'Fajardo Bolívar', '3117512878', 'jfajardomd@gmail.com', '7418', 0),
(2, 'David Santiago', 'Vesga Fajardo', '3054388099', '', '9876', 1),
(3, 'Tatiana', 'Cabrera', '3144606918', 'tcabrera@gmail.com', '1234', 1);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `bolsillo`
--
ALTER TABLE `bolsillo`
  ADD PRIMARY KEY (`id`),
  ADD KEY `usuario_bolsillo` (`usuario_FK`);

--
-- Indices de la tabla `transaccion`
--
ALTER TABLE `transaccion`
  ADD KEY `bolsillo_transaccion` (`bolsillo_fk`);

--
-- Indices de la tabla `usuario`
--
ALTER TABLE `usuario`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `bolsillo`
--
ALTER TABLE `bolsillo`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `usuario`
--
ALTER TABLE `usuario`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `bolsillo`
--
ALTER TABLE `bolsillo`
  ADD CONSTRAINT `usuario_bolsillo` FOREIGN KEY (`usuario_FK`) REFERENCES `usuario` (`id`);

--
-- Filtros para la tabla `transaccion`
--
ALTER TABLE `transaccion`
  ADD CONSTRAINT `bolsillo_transaccion` FOREIGN KEY (`bolsillo_fk`) REFERENCES `bolsillo` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
