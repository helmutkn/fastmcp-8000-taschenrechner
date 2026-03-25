#!/usr/bin/env python3
"""
FastMCP Taschenrechner Server
Ein Model Context Protocol Server basierend auf FastMCP, der als Taschenrechner fungiert.
Unterstützt sowohl StdIO als auch HTTP-Transport.
"""

import sys
import argparse
import math
import logging
from typing import Union, Dict, Any
from fastmcp import FastMCP

# Logging konfigurieren
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# FastMCP Server initialisieren
mcp = FastMCP("taschenrechner")

#========================================
# add
# Addiert zwei Zahlen
# a: Erste Zahl zum Addieren
# b: Zweite Zahl zum Addieren
#========================================
@mcp.tool()
def add(a: float, b: float) -> float:
    """
    Addiert zwei Zahlen.
    
    Args:
        a: Erste Zahl
        b: Zweite Zahl
    
    Returns:
        Die Summe von a und b
    
    Example:
        add(5, 3) -> 8
    """
    try:
        result = a + b
        logger.info(f"Addition: {a} + {b} = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Addition: {e}")
        raise ValueError(f"Fehler bei der Addition: {str(e)}")

#========================================
# subtract
# Subtrahiert zwei Zahlen
# a: Erste Zahl (Minuend)
# b: Zweite Zahl (Subtrahend)
#========================================
@mcp.tool()
def subtract(a: float, b: float) -> float:
    """
    Subtrahiert zwei Zahlen.
    
    Args:
        a: Minuend (Zahl, von der subtrahiert wird)
        b: Subtrahend (Zahl, die subtrahiert wird)
    
    Returns:
        Die Differenz von a und b
    
    Example:
        subtract(10, 3) -> 7
    """
    try:
        result = a - b
        logger.info(f"Subtraktion: {a} - {b} = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Subtraktion: {e}")
        raise ValueError(f"Fehler bei der Subtraktion: {str(e)}")

#========================================
# multiply
# Multipliziert zwei Zahlen
# a: Erste Zahl (Multiplikand)
# b: Zweite Zahl (Multiplikator)
#========================================
@mcp.tool()
def multiply(a: float, b: float) -> float:
    """
    Multipliziert zwei Zahlen.
    
    Args:
        a: Erste Zahl (Multiplikand)
        b: Zweite Zahl (Multiplikator)
    
    Returns:
        Das Produkt von a und b
    
    Example:
        multiply(5, 3) -> 15
    """
    try:
        result = a * b
        logger.info(f"Multiplikation: {a} * {b} = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Multiplikation: {e}")
        raise ValueError(f"Fehler bei der Multiplikation: {str(e)}")

#========================================
# divide
# Dividiert zwei Zahlen
# a: Dividend (Zahl, die geteilt wird)
# b: Divisor (Zahl, durch die geteilt wird)
#========================================
@mcp.tool()
def divide(a: float, b: float) -> float:
    """
    Dividiert zwei Zahlen.
    
    Args:
        a: Dividend (Zahl, die geteilt wird)
        b: Divisor (Zahl, durch die geteilt wird)
    
    Returns:
        Der Quotient von a und b
    
    Raises:
        ValueError: Wenn b gleich 0 ist (Division durch Null)
    
    Example:
        divide(10, 2) -> 5.0
    """
    try:
        if b == 0:
            error_msg = "Division durch Null ist nicht erlaubt"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = a / b
        logger.info(f"Division: {a} / {b} = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Division: {e}")
        raise ValueError(f"Fehler bei der Division: {str(e)}")

#========================================
# power
# Berechnet a hoch b
# a: Basis der Potenz
# b: Exponent der Potenz
#========================================
@mcp.tool()
def power(a: float, b: float) -> float:
    """
    Berechnet a hoch b (a^b).
    
    Args:
        a: Basis
        b: Exponent
    
    Returns:
        Das Ergebnis von a hoch b
    
    Example:
        power(2, 8) -> 256.0
    """
    try:
        result = a ** b
        logger.info(f"Potenzierung: {a} ^ {b} = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Potenzierung: {e}")
        raise ValueError(f"Fehler bei der Potenzierung: {str(e)}")

#========================================
# sqrt
# Berechnet die Quadratwurzel
# x: Zahl für Quadratwurzel
#========================================
@mcp.tool()
def sqrt(x: float) -> float:
    """
    Berechnet die Quadratwurzel einer Zahl.
    
    Args:
        x: Zahl für Quadratwurzel (muss >= 0 sein)
    
    Returns:
        Die Quadratwurzel von x
    
    Raises:
        ValueError: Wenn x negativ ist
    
    Example:
        sqrt(16) -> 4.0
    """
    try:
        if x < 0:
            error_msg = "Quadratwurzel aus negativer Zahl ist nicht erlaubt"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = math.sqrt(x)
        logger.info(f"Quadratwurzel: sqrt({x}) = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Quadratwurzel: {e}")
        raise ValueError(f"Fehler bei der Quadratwurzel: {str(e)}")

#========================================
# sin
# Berechnet den Sinus
# x: Winkel in Radiant
#========================================
@mcp.tool()
def sin(x: float) -> float:
    """
    Berechnet den Sinus einer Zahl (in Radiant).
    
    Args:
        x: Winkel in Radiant
    
    Returns:
        Der Sinus von x
    
    Example:
        sin(1.5708) -> ~1.0 (sin(π/2))
    """
    try:
        result = math.sin(x)
        logger.info(f"Sinus: sin({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Sinus: {e}")
        raise ValueError(f"Fehler bei der Sinus-Berechnung: {str(e)}")

#========================================
# cos
# Berechnet den Kosinus
# x: Winkel in Radiant
#========================================
@mcp.tool()
def cos(x: float) -> float:
    """
    Berechnet den Kosinus einer Zahl (in Radiant).
    
    Args:
        x: Winkel in Radiant
    
    Returns:
        Der Kosinus von x
    
    Example:
        cos(0) -> 1.0
    """
    try:
        result = math.cos(x)
        logger.info(f"Kosinus: cos({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Kosinus: {e}")
        raise ValueError(f"Fehler bei der Kosinus-Berechnung: {str(e)}")

#========================================
# tan
# Berechnet den Tangens
# x: Winkel in Radiant
#========================================
@mcp.tool()
def tan(x: float) -> float:
    """
    Berechnet den Tangens einer Zahl (in Radiant).
    
    Args:
        x: Winkel in Radiant
    
    Returns:
        Der Tangens von x
    
    Example:
        tan(0.7854) -> ~1.0 (tan(π/4))
    """
    try:
        result = math.tan(x)
        logger.info(f"Tangens: tan({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Tangens: {e}")
        raise ValueError(f"Fehler bei der Tangens-Berechnung: {str(e)}")

#========================================
# evaluate
# Wertet mathematischen Ausdruck aus
# expression: Mathematischer Ausdruck als String
#========================================
@mcp.tool()
def evaluate(expression: str) -> float:
    """
    Wertet einen mathematischen Ausdruck aus (z.B. '2+3*4').
    
    Args:
        expression: Mathematischer Ausdruck als String (nur Zahlen und Grundoperationen)
    
    Returns:
        Das Ergebnis der Auswertung
    
    Raises:
        ValueError: Wenn der Ausdruck ungültig ist oder unsichere Zeichen enthält
    
    Example:
        evaluate("2+3*4") -> 14.0
    """
    try:
        # Sicherheitsprüfung: Nur erlaubte Zeichen
        allowed_chars = set("0123456789+-*/.() ")
        if not all(c in allowed_chars for c in expression):
            error_msg = "Ungültiger Ausdruck - nur Zahlen und Grundoperationen erlaubt"
            logger.error(error_msg)
            raise ValueError(error_msg)
        
        result = eval(expression)
        logger.info(f"Ausdruck evaluiert: {expression} = {result}")
        return float(result)
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler beim Auswerten: {e}")
        raise ValueError(f"Fehler beim Auswerten des Ausdrucks: {str(e)}")

#========================================
# log
# Berechnet natürlichen Logarithmus
# x: Zahl für Logarithmus
#========================================
@mcp.tool()
def log(x: float) -> float:
    """
    Berechnet den natürlichen Logarithmus (ln) einer Zahl.
    
    Args:
        x: Zahl für Logarithmus (muss > 0 sein)
    
    Returns:
        Der natürliche Logarithmus von x
    
    Raises:
        ValueError: Wenn x <= 0 ist
    
    Example:
        log(2.718) -> ~1.0 (ln(e))
    """
    try:
        if x <= 0:
            error_msg = "Logarithmus ist nur für positive Zahlen definiert"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = math.log(x)
        logger.info(f"Natürlicher Logarithmus: ln({x}) = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Logarithmus: {e}")
        raise ValueError(f"Fehler bei der Logarithmus-Berechnung: {str(e)}")

#========================================
# log10
# Berechnet Logarithmus zur Basis 10
# x: Zahl für Logarithmus
#========================================
@mcp.tool()
def log10(x: float) -> float:
    """
    Berechnet den Logarithmus zur Basis 10 einer Zahl.
    
    Args:
        x: Zahl für Logarithmus (muss > 0 sein)
    
    Returns:
        Der Logarithmus zur Basis 10 von x
    
    Raises:
        ValueError: Wenn x <= 0 ist
    
    Example:
        log10(100) -> 2.0
    """
    try:
        if x <= 0:
            error_msg = "Logarithmus ist nur für positive Zahlen definiert"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = math.log10(x)
        logger.info(f"Logarithmus Basis 10: log10({x}) = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Logarithmus Basis 10: {e}")
        raise ValueError(f"Fehler bei der Logarithmus-Berechnung: {str(e)}")

#========================================
# log2
# Berechnet Logarithmus zur Basis 2
# x: Zahl für Logarithmus
#========================================
@mcp.tool()
def log2(x: float) -> float:
    """
    Berechnet den Logarithmus zur Basis 2 einer Zahl.
    
    Args:
        x: Zahl für Logarithmus (muss > 0 sein)
    
    Returns:
        Der Logarithmus zur Basis 2 von x
    
    Raises:
        ValueError: Wenn x <= 0 ist
    
    Example:
        log2(8) -> 3.0
    """
    try:
        if x <= 0:
            error_msg = "Logarithmus ist nur für positive Zahlen definiert"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = math.log2(x)
        logger.info(f"Logarithmus Basis 2: log2({x}) = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Logarithmus Basis 2: {e}")
        raise ValueError(f"Fehler bei der Logarithmus-Berechnung: {str(e)}")

#========================================
# exp
# Berechnet e hoch x
# x: Exponent für Exponentialfunktion
#========================================
@mcp.tool()
def exp(x: float) -> float:
    """
    Berechnet e hoch x (Exponentialfunktion).
    
    Args:
        x: Exponent
    
    Returns:
        Das Ergebnis von e hoch x
    
    Example:
        exp(1) -> ~2.718 (e)
    """
    try:
        result = math.exp(x)
        logger.info(f"Exponentialfunktion: exp({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Exponentialfunktion: {e}")
        raise ValueError(f"Fehler bei der Exponentialfunktion: {str(e)}")

#========================================
# asin
# Berechnet den Arkussinus
# x: Wert zwischen -1 und 1
#========================================
@mcp.tool()
def asin(x: float) -> float:
    """
    Berechnet den Arkussinus (in Radiant).
    
    Args:
        x: Wert zwischen -1 und 1
    
    Returns:
        Der Arkussinus von x in Radiant
    
    Raises:
        ValueError: Wenn x außerhalb des Bereichs [-1, 1] liegt
    
    Example:
        asin(0.5) -> ~0.5236 (π/6)
    """
    try:
        if x < -1 or x > 1:
            error_msg = "Arkussinus ist nur für Werte zwischen -1 und 1 definiert"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = math.asin(x)
        logger.info(f"Arkussinus: asin({x}) = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Arkussinus: {e}")
        raise ValueError(f"Fehler bei der Arkussinus-Berechnung: {str(e)}")

#========================================
# acos
# Berechnet den Arkuskosinus
# x: Wert zwischen -1 und 1
#========================================
@mcp.tool()
def acos(x: float) -> float:
    """
    Berechnet den Arkuskosinus (in Radiant).
    
    Args:
        x: Wert zwischen -1 und 1
    
    Returns:
        Der Arkuskosinus von x in Radiant
    
    Raises:
        ValueError: Wenn x außerhalb des Bereichs [-1, 1] liegt
    
    Example:
        acos(0) -> ~1.5708 (π/2)
    """
    try:
        if x < -1 or x > 1:
            error_msg = "Arkuskosinus ist nur für Werte zwischen -1 und 1 definiert"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = math.acos(x)
        logger.info(f"Arkuskosinus: acos({x}) = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Arkuskosinus: {e}")
        raise ValueError(f"Fehler bei der Arkuskosinus-Berechnung: {str(e)}")

#========================================
# atan
# Berechnet den Arkustangens
# x: Wert für Arkustangens
#========================================
@mcp.tool()
def atan(x: float) -> float:
    """
    Berechnet den Arkustangens (in Radiant).
    
    Args:
        x: Wert
    
    Returns:
        Der Arkustangens von x in Radiant
    
    Example:
        atan(1) -> ~0.7854 (π/4)
    """
    try:
        result = math.atan(x)
        logger.info(f"Arkustangens: atan({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Arkustangens: {e}")
        raise ValueError(f"Fehler bei der Arkustangens-Berechnung: {str(e)}")

#========================================
# atan2
# Berechnet Arkustangens von y/x
# y: Y-Koordinate
# x: X-Koordinate
#========================================
@mcp.tool()
def atan2(y: float, x: float) -> float:
    """
    Berechnet den Arkustangens von y/x (in Radiant).
    
    Args:
        y: Y-Koordinate
        x: X-Koordinate
    
    Returns:
        Der Arkustangens von y/x in Radiant
    
    Example:
        atan2(1, 1) -> ~0.7854 (π/4)
    """
    try:
        result = math.atan2(y, x)
        logger.info(f"Arkustangens 2: atan2({y}, {x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Arkustangens 2: {e}")
        raise ValueError(f"Fehler bei der Arkustangens-Berechnung: {str(e)}")

#========================================
# sinh
# Berechnet Sinus hyperbolicus
# x: Wert für hyperbolischen Sinus
#========================================
@mcp.tool()
def sinh(x: float) -> float:
    """
    Berechnet den Sinus hyperbolicus.
    
    Args:
        x: Wert
    
    Returns:
        Der Sinus hyperbolicus von x
    
    Example:
        sinh(0) -> 0.0
    """
    try:
        result = math.sinh(x)
        logger.info(f"Sinus hyperbolicus: sinh({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Sinus hyperbolicus: {e}")
        raise ValueError(f"Fehler bei der Sinus-hyperbolicus-Berechnung: {str(e)}")

#========================================
# cosh
# Berechnet Kosinus hyperbolicus
# x: Wert für hyperbolischen Kosinus
#========================================
@mcp.tool()
def cosh(x: float) -> float:
    """
    Berechnet den Kosinus hyperbolicus.
    
    Args:
        x: Wert
    
    Returns:
        Der Kosinus hyperbolicus von x
    
    Example:
        cosh(0) -> 1.0
    """
    try:
        result = math.cosh(x)
        logger.info(f"Kosinus hyperbolicus: cosh({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Kosinus hyperbolicus: {e}")
        raise ValueError(f"Fehler bei der Kosinus-hyperbolicus-Berechnung: {str(e)}")

#========================================
# tanh
# Berechnet Tangens hyperbolicus
# x: Wert für hyperbolischen Tangens
#========================================
@mcp.tool()
def tanh(x: float) -> float:
    """
    Berechnet den Tangens hyperbolicus.
    
    Args:
        x: Wert
    
    Returns:
        Der Tangens hyperbolicus von x
    
    Example:
        tanh(0) -> 0.0
    """
    try:
        result = math.tanh(x)
        logger.info(f"Tangens hyperbolicus: tanh({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Tangens hyperbolicus: {e}")
        raise ValueError(f"Fehler bei der Tangens-hyperbolicus-Berechnung: {str(e)}")

#========================================
# ceil
# Rundet Zahl auf
# x: Zahl zum Aufrunden
#========================================
@mcp.tool()
def ceil(x: float) -> int:
    """
    Rundet eine Zahl auf (nächste ganze Zahl nach oben).
    
    Args:
        x: Zahl zum Aufrunden
    
    Returns:
        Die aufgerundete ganze Zahl
    
    Example:
        ceil(3.2) -> 4
    """
    try:
        result = math.ceil(x)
        logger.info(f"Aufrunden: ceil({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler beim Aufrunden: {e}")
        raise ValueError(f"Fehler beim Aufrunden: {str(e)}")

#========================================
# floor
# Rundet Zahl ab
# x: Zahl zum Abrunden
#========================================
@mcp.tool()
def floor(x: float) -> int:
    """
    Rundet eine Zahl ab (nächste ganze Zahl nach unten).
    
    Args:
        x: Zahl zum Abrunden
    
    Returns:
        Die abgerundete ganze Zahl
    
    Example:
        floor(3.8) -> 3
    """
    try:
        result = math.floor(x)
        logger.info(f"Abrunden: floor({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler beim Abrunden: {e}")
        raise ValueError(f"Fehler beim Abrunden: {str(e)}")

#========================================
# abs
# Berechnet Absolutwert
# x: Zahl für Absolutwert
#========================================
@mcp.tool()
def abs(x: float) -> float:
    """
    Berechnet den Absolutwert einer Zahl.
    
    Args:
        x: Zahl
    
    Returns:
        Der Absolutwert von x
    
    Example:
        abs(-5) -> 5.0
    """
    try:
        result = x if x >= 0 else -x
        logger.info(f"Absolutwert: abs({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Absolutwert: {e}")
        raise ValueError(f"Fehler bei der Absolutwert-Berechnung: {str(e)}")

#========================================
# max
# Findet Maximum von zwei Zahlen
# a: Erste Zahl zum Vergleichen
# b: Zweite Zahl zum Vergleichen
#========================================
@mcp.tool()
def max(a: float, b: float) -> float:
    """
    Findet das Maximum von zwei Zahlen.
    
    Args:
        a: Erste Zahl
        b: Zweite Zahl
    
    Returns:
        Die größere der beiden Zahlen
    
    Example:
        max(5, 3) -> 5.0
    """
    try:
        result = a if a > b else b
        logger.info(f"Maximum: max({a}, {b}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Maximum: {e}")
        raise ValueError(f"Fehler bei der Maximum-Berechnung: {str(e)}")

#========================================
# min
# Findet Minimum von zwei Zahlen
# a: Erste Zahl zum Vergleichen
# b: Zweite Zahl zum Vergleichen
#========================================
@mcp.tool()
def min(a: float, b: float) -> float:
    """
    Findet das Minimum von zwei Zahlen.
    
    Args:
        a: Erste Zahl
        b: Zweite Zahl
    
    Returns:
        Die kleinere der beiden Zahlen
    
    Example:
        min(5, 3) -> 3.0
    """
    try:
        result = a if a < b else b
        logger.info(f"Minimum: min({a}, {b}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Minimum: {e}")
        raise ValueError(f"Fehler bei der Minimum-Berechnung: {str(e)}")

#========================================
# mod
# Berechnet Rest der Division
# a: Dividend (Zahl, die geteilt wird)
# b: Divisor (Zahl, durch die geteilt wird)
#========================================
@mcp.tool()
def mod(a: float, b: float) -> float:
    """
    Berechnet den Rest der Division (Modulo).
    
    Args:
        a: Dividend (Zahl, die geteilt wird)
        b: Divisor (Zahl, durch die geteilt wird)
    
    Returns:
        Der Rest der Division a % b
    
    Raises:
        ValueError: Wenn b gleich 0 ist (Modulo durch Null)
    
    Example:
        mod(10, 3) -> 1.0
    """
    try:
        if b == 0:
            error_msg = "Modulo durch Null ist nicht erlaubt"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = a % b
        logger.info(f"Modulo: {a} % {b} = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Modulo: {e}")
        raise ValueError(f"Fehler bei der Modulo-Berechnung: {str(e)}")

#========================================
# factorial
# Berechnet Fakultät einer Zahl
# n: Ganze Zahl >= 0
#========================================
@mcp.tool()
def factorial(n: float) -> int:
    """
    Berechnet die Fakultät einer Zahl (n!).
    
    Args:
        n: Ganze Zahl >= 0
    
    Returns:
        Die Fakultät von n
    
    Raises:
        ValueError: Wenn n negativ ist oder keine ganze Zahl
    
    Example:
        factorial(5) -> 120
    """
    try:
        if n < 0 or n != int(n):
            error_msg = "Fakultät ist nur für nicht-negative ganze Zahlen definiert"
            logger.error(error_msg)
            raise ValueError(error_msg)
        result = math.factorial(int(n))
        logger.info(f"Fakultät: {int(n)}! = {result}")
        return result
    except ValueError:
        raise
    except Exception as e:
        logger.error(f"Fehler bei Fakultät: {e}")
        raise ValueError(f"Fehler bei der Fakultät-Berechnung: {str(e)}")

#========================================
# degrees
# Konvertiert Radiant zu Grad
# x: Winkel in Radiant
#========================================
@mcp.tool()
def degrees(x: float) -> float:
    """
    Konvertiert Radiant zu Grad.
    
    Args:
        x: Winkel in Radiant
    
    Returns:
        Der Winkel in Grad
    
    Example:
        degrees(3.14159) -> ~180.0
    """
    try:
        result = math.degrees(x)
        logger.info(f"Radiant zu Grad: degrees({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Grad-Konvertierung: {e}")
        raise ValueError(f"Fehler bei der Grad-Konvertierung: {str(e)}")

#========================================
# radians
# Konvertiert Grad zu Radiant
# x: Winkel in Grad
#========================================
@mcp.tool()
def radians(x: float) -> float:
    """
    Konvertiert Grad zu Radiant.
    
    Args:
        x: Winkel in Grad
    
    Returns:
        Der Winkel in Radiant
    
    Example:
        radians(180) -> ~3.14159
    """
    try:
        result = math.radians(x)
        logger.info(f"Grad zu Radiant: radians({x}) = {result}")
        return result
    except Exception as e:
        logger.error(f"Fehler bei Radiant-Konvertierung: {e}")
        raise ValueError(f"Fehler bei der Radiant-Konvertierung: {str(e)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="FastMCP Taschenrechner Server - Unterstützt StdIO und HTTP-Transport",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Beispiele:
  python server.py                    # StdIO-Modus (Standard)
  python server.py --http             # HTTP-Modus auf Port 8000
  python server.py --http --port 8010 # HTTP-Modus auf Port 8010
        """
    )
    parser.add_argument(
        "--http",
        action="store_true",
        help="Starte Server im HTTP-Modus (SSE) auf Standard-Port 8000"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port für HTTP-Modus (Standard: 8000)"
    )

    args = parser.parse_args()

    if args.http:
        port = args.port
        logger.info(f"Starte FastMCP Taschenrechner Server im HTTP-Modus (SSE) auf Port {port}...")
        print(f"Starte FastMCP Taschenrechner Server im HTTP-Modus (SSE) auf Port {port}...")
        print(f"Server erreichbar unter: http://localhost:{port}")
        mcp.run(transport="sse", port=port)
    else:
        logger.info("Starte FastMCP Taschenrechner Server im StdIO-Modus...")
        print("Starte FastMCP Taschenrechner Server im StdIO-Modus...")
        mcp.run(transport="stdio")
