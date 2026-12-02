import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

# ==============================================================================
# CONFIGURATION DE LA PAGE & THEME CLAIR ELEGANT
# ==============================================================================
st.set_page_config(
    page_title="Spe Maths 1ere (AEFE) - Atelier Visuel & DS",
    page_icon="📐",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    .stApp {
        background-color: #FBF9F5;
        color: #1B2432;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Fraunces', serif !important;
        color: #162238 !important;
    }

    .hero-banner {
        background: linear-gradient(135deg, #FFFFFF 0%, #F2EFE9 100%);
        border: 1px solid #E2DBD0;
        border-left: 5px solid #1E3A5F;
        border-radius: 14px;
        padding: 22px 26px;
        margin-bottom: 20px;
        box-shadow: 0 6px 20px rgba(22, 34, 56, 0.05);
    }

    .soft-card {
        background-color: #FFFFFF;
        border: 1px solid #E6E0D6;
        border-radius: 12px;
        padding: 18px 22px;
        margin-bottom: 14px;
        box-shadow: 0 3px 12px rgba(22, 34, 56, 0.04);
    }

    .tip-box {
        background-color: #EEF4FA;
        border-left: 4px solid #1E3A5F;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #162238;
    }

    .warn-box {
        background-color: #FDF3EE;
        border-left: 4px solid #C85A32;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #4A2213;
    }

    .redaction-box {
        background-color: #F4F8F5;
        border-left: 4px solid #2A6F54;
        border-radius: 0 10px 10px 0;
        padding: 14px 18px;
        margin: 10px 0;
        color: #153629;
    }

    .pill-tag {
        display: inline-block;
        background-color: #E8EEF5;
        color: #1E3A5F;
        font-weight: 600;
        font-size: 0.78rem;
        padding: 4px 10px;
        border-radius: 999px;
        margin-right: 6px;
        margin-bottom: 6px;
    }

    .stButton > button {
        background-color: #1E3A5F !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }

    .stButton > button:hover {
        background-color: #142842 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# CONFIGURATION DE LA PAGE & THÈME CLAIR ÉLÉGANT
# ==============================================================================
st.set_page_config(
    page_title="Spé Maths 1ère (AEFE) — Atelier Visuel & DS",
    page_icon="📐",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    .stApp {
        background-color: #FBF9F5;
        color: #1B2432;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Fraunces', serif !important;
        color: #162238 !important;
    }

    .hero-banner {
        background: linear-gradient(135deg, #FFFFFF 0%, #F2EFE9 100%);
        border: 1px solid #E2DBD0;
        border-left: 5px solid #1E3A5F;
        border-radius: 14px;
        padding: 22px 26px;
        margin-bottom: 20px;
        box-shadow: 0 6px 20px rgba(22, 34, 56, 0.05);
    }

    .soft-card {
        background-color: #FFFFFF;
        border: 1px solid #E6E0D6;
        border-radius: 12px;
        padding: 18px 22px;
        margin-bottom: 14px;
        box-shadow: 0 3px 12px rgba(22, 34, 56, 0.04);
    }

    .tip-box {
        background-color: #EEF4FA;
        border-left: 4px solid #1E3A5F;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #162238;
    }

    .warn-box {
        background-color: #FDF3EE;
        border-left: 4px solid #C85A32;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #4A2213;
    }

    .redaction-box {
        background-color: #F4F8F5;
        border-left: 4px solid #2A6F54;
        border-radius: 0 10px 10px 0;
        padding: 14px 18px;
        margin: 10px 0;
        color: #153629;
    }

    .pill-tag {
        display: inline-block;
        background-color: #E8EEF5;
        color: #1E3A5F;
        font-weight: 600;
        font-size: 0.78rem;
        padding: 4px 10px;
        border-radius: 999px;
        margin-right: 6px;
        margin-bottom: 6px;
    }

    .stButton > button {
        background-color: #1E3A5F !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }

    .stButton > button:hover {
        background-color: #142842 !important;
    }
    </style>
""",
    unsafe_allow_html=True,
)


# ==============================================================================
# DONNÉES COMPLÈTES DU PROGRAMME DE SPÉCIALITÉ MATHS — PREMIÈRE
# ==============================================================================
CHAPTERS = {
    "Second degré": {
        "resume": (
            "Maîtriser les formes développée, canonique et factorisée d'un trinôme "
            "$P(x) = ax^2 + bx + c$ ($a \\neq 0$), le discriminant $\\Delta$ et "
            "l'étude du signe pour les inéquations et paramètres."
        ),
        "notions": [
            (
                "Passer d'une forme d'écriture à une autre (développée ↔"
                " canonique ↔ factorisée)"
            ),
            (
                "Lire directement le sommet $S(\\alpha ; \\beta)$ et l'axe de"
                " symétrie sur la forme canonique"
            ),
            (
                "Calculer $\\Delta = b^2 - 4ac$ et interpréter le nombre de"
                " racines selon le signe de $\\Delta$"
            ),
            (
                "Dresser un tableau de signes d'un trinôme (règle du signe de"
                " $a$ à l'extérieur des racines)"
            ),
            (
                "Résoudre des problèmes avec paramètre $m$ ou intersections"
                " droite / parabole"
            ),
        ],
        "formulas": [
            (
                "Forme canonique & sommet",
                "$P(x) = a(x - \\alpha)^2 + \\beta$ avec $\\alpha ="
                " -\\frac{b}{2a}$ et $\\beta = P(\\alpha)$",
            ),
            (
                "Discriminant",
                "$\\Delta = b^2 - 4ac$",
            ),
            (
                "Racines si $\\Delta > 0$",
                "$x_1 = \\frac{-b - \\sqrt{\\Delta}}{2a}$ et $x_2 ="
                " \\frac{-b + \\sqrt{\\Delta}}{2a}$",
            ),
            (
                "Somme & produit des racines",
                "$x_1 + x_2 = -\\frac{b}{a}$ et $x_1 x_2 = \\frac{c}{a}$",
            ),
        ],
        "reflex": (
            "Visualise la parabole : si $a > 0$, elle est tournée vers le"
            " haut (forme de bol) ; si $a < 0$, elle est tournée vers le bas."
            " Le signe de $P(x)$ suit le signe de $a$ **à l'extérieur** des"
            " racines quand $\\Delta > 0$."
        ),
        "pitfall": (
            "Oublier de vérifier $a \\neq 0$ lorsqu'un paramètre $m$ multiplie"
            " $x^2$, ou confondre le signe de $\\Delta$ avec le signe de"
            " $P(x)$."
        ),
        "exercises": {
            "Facile": {
                "title": "Forme canonique et racines",
                "statement": (
                    "Soit $f$ définie sur $\\mathbb{R}$ par $f(x) = 2x^2 - 8x +"
                    " 6$. Déterminer la forme canonique de $f(x)$, les"
                    " coordonnées de son sommet, puis résoudre $f(x) = 0$."
                ),
                "guide": [
                    "Étape 1 : Factorise $2$ dans les deux premiers termes : $2(x^2 - 4x) + 6$.",
                    "Étape 2 : Reconnais le début de $(x - 2)^2 = x^2 - 4x + 4$, puis ajuste la constante.",
                    "Étape 3 : Utilise la forme factorisée ou $\\Delta$ pour trouver les racines.",
                ],
                "draft": (
                    "Pour tout réel $x$, $f(x) = 2(x^2 - 4x) + 6 = 2[(x - 2)^2 - 4]"
                    " + 6 = 2(x - 2)^2 - 2$.\n"
                    "La forme canonique est donc $f(x) = 2(x - 2)^2 - 2$, et le"
                    " sommet a pour coordonnées $S(2 ; -2)$.\n"
                    "En factorisant : $f(x) = 2[(x - 2)^2 - 1] = 2(x - 3)(x -"
                    " 1)$.\n"
                    "Ainsi, $f(x) = 0 \\iff x = 1$ ou $x = 3$."
                ),
            },
            "Moyen": {
                "title": "Position relative d'une droite et d'une parabole",
                "statement": (
                    "Soit $\\mathcal{P}$ la parabole d'équation $y = x^2 - 3x +"
                    " 5$ et $(d)$ la droite d'équation $y = 2x - 1$. Étudier"
                    " leur position relative."
                ),
                "guide": [
                    "Étape 1 : Étudier la position relative revient à étudier le signe de $d(x) = (x^2 - 3x + 5) - (2x - 1)$.",
                    "Étape 2 : Simplifie $d(x)$ sous forme de trinôme et calcule son discriminant $\\Delta$.",
                    "Étape 3 : Conclus selon le signe de $d(x)$ : $\\mathcal{P}$ au-dessus de $(d)$ si $d(x) > 0$.",
                ],
                "draft": (
                    "Pour tout réel $x$, posons $d(x) = (x^2 - 3x + 5) - (2x - 1)"
                    " = x^2 - 5x + 6$.\n"
                    "Le discriminant vaut $\\Delta = (-5)^2 - 4 \\times 1 \\times"
                    " 6 = 25 - 24 = 1 > 0$.\n"
                    "Les racines sont $x_1 = \\frac{5 - 1}{2} = 2$ et $x_2 ="
                    " \\frac{5 + 1}{2} = 3$.\n"
                    "Comme $a = 1 > 0$, $d(x) > 0$ sur $]-\\infty ; 2[ \\cup"
                    " ]3 ; +\\infty[$ ($\\mathcal{P}$ est au-dessus de $(d)$) et"
                    " $d(x) < 0$ sur $]2 ; 3[$ ($\\mathcal{P}$ est en dessous"
                    " de $(d)$), avec intersection aux abscisses $2$ et $3$."
                ),
            },
            "Difficile": {
                "title": "Paramètre réel et nombre de points d'intersection (DS AEFE)",
                "statement": (
                    "Soit $m \\in \\mathbb{R}$ et l'équation $(E_m) : (m - 1)x^2"
                    " - 2mx + m + 2 = 0$. Déterminer selon les valeurs de $m$ le"
                    " nombre de solutions réelles de $(E_m)$."
                ),
                "guide": [
                    "Étape 1 : Réflexe crucial — traite d'abord le cas particulier $m = 1$ où le terme en $x^2$ disparaît.",
                    "Étape 2 : Pour $m \\neq 1$, c'est une équation du second degré : calcule $\\Delta(m)$ et factorise ou étudie son signe.",
                    "Étape 3 : N'oublie pas de regrouper proprement les intervalles de $m$.",
                ],
                "draft": (
                    "• Si $m = 1$, l'équation devient $-2x + 3 = 0$, soit une"
                    " unique solution $x = \\frac{3}{2}$.\n"
                    "• Si $m \\neq 1$, $\\Delta = (-2m)^2 - 4(m - 1)(m + 2) ="
                    " 4m^2 - 4(m^2 + m - 2) = -4m + 8 = 4(2 - m)$.\n"
                    "  - Si $m < 2$ (avec $m \\neq 1$) : $\\Delta > 0$, donc"
                    " **2 solutions réelles distinctes**.\n"
                    "  - Si $m = 2$ : $\\Delta = 0$, donc **1 solution réelle"
                    " double**.\n"
                    "  - Si $m > 2$ : $\\Delta < 0$, donc **aucune solution"
                    " réelle**."
                ),
            },
        },
        "quiz": {
            "q": (
                "Quel est le signe de $P(x) = -2(x - 1)(x + 4)$ sur"
                " l'intervalle $]-4 ; 1[$ ?"
            ),
            "opts": [
                "Strictement positif",
                "Strictement négatif",
                "Nul sur tout l'intervalle",
            ],
            "ans": 0,
            "exp": (
                "Les racines sont $-4$ et $1$. Comme $a = -2 < 0$, $P(x)$ est"
                " négatif à l'extérieur des racines et **strictement positif**"
                " entre $-4$ et $1$."
            ),
        },
    },
    "Dérivation & Étude de fonctions": {
        "resume": (
            "Comprendre le nombre dérivé comme pente de la tangente, manipuler"
            " les formules de dérivation (produits, quotients, composées) et"
            " relier signe de $f'$ aux variations de $f$."
        ),
        "notions": [
            (
                "Interpréter graphiquement $f'(a)$ (coefficient directeur de la"
                " tangente au point d'abscisse $a$)"
            ),
            (
                "Écrire l'équation réduite de la tangente : $y = f'(a)(x - a) +"
                " f(a)$"
            ),
            (
                "Appliquer correctement $(uv)' = u'v + uv'$ et"
                " $\\left(\\frac{u}{v}\\right)' = \\frac{u'v - uv'}{v^2}$"
            ),
            (
                "Dériver une composée simple $x \\mapsto g(ax + b)$ : $(g(ax +"
                " b))' = a \\cdot g'(ax + b)$"
            ),
            (
                "Déduire le sens de variation de $f$ du signe de $f'(x)$ et"
                " repérer les extrema"
            ),
        ],
        "formulas": [
            (
                "Équation de la tangente",
                "$y = f'(a)(x - a) + f(a)$",
            ),
            (
                "Produit & quotient",
                "$(uv)' = u'v + uv'$  ;  $\\left(\\frac{u}{v}\\right)' ="
                " \\frac{u'v - uv'}{v^2}$ ($v \\neq 0$)",
            ),
            (
                "Puissances & racine",
                "$(x^n)' = nx^{n-1}$  ;  $(\\sqrt{u})' = \\frac{u'}{2\\sqrt{u}}$"
                " ($u > 0$)",
            ),
            (
                "Fonction composée affine",
                "$[g(ax + b)]' = a \\cdot g'(ax + b)$",
            ),
        ],
        "reflex": (
            "Toujours **factoriser** l'expression de $f'(x)$ avant d'étudier son"
            " signe : un produit ou un quotient se lit beaucoup plus facilement"
            " qu'une somme développée."
        ),
        "pitfall": (
            "Inverser l'ordre dans $\\left(\\frac{u}{v}\\right)'$ (c'est"
            " $u'v - uv'$ et non $uv' - u'v$) ou oublier le facteur $a$ dans"
            " $(g(ax + b))'$."
        ),
        "exercises": {
            "Facile": {
                "title": "Tangente à une courbe",
                "statement": (
                    "Soit $f(x) = x^3 - 2x + 1$ sur $\\mathbb{R}$. Déterminer"
                    " l'équation réduite de la tangente $T$ à $\\mathcal{C}_f$"
                    " au point d'abscisse $a = 1$."
                ),
                "guide": [
                    "Étape 1 : Calcule $f(1)$.",
                    "Étape 2 : Calcule $f'(x)$, puis $f'(1)$.",
                    "Étape 3 : Applique $y = f'(1)(x - 1) + f(1)$.",
                ],
                "draft": (
                    "$f(1) = 1^3 - 2(1) + 1 = 0$.\n"
                    "$f$ est dérivable sur $\\mathbb{R}$ et $f'(x) = 3x^2 - 2$,"
                    " d'où $f'(1) = 3(1)^2 - 2 = 1$.\n"
                    "Une équation de $T$ est $y = f'(1)(x - 1) + f(1) = 1(x -"
                    " 1) + 0$, soit **$y = x - 1$**."
                ),
            },
            "Moyen": {
                "title": "Dérivée d'un quotient et variations",
                "statement": (
                    "Soit $f(x) = \\frac{2x - 1}{x + 1}$ sur $]-1 ; +\\infty[$. "
                    "Calculer $f'(x)$ et en déduire le sens de variation de $f$."
                ),
                "guide": [
                    "Étape 1 : Pose $u(x) = 2x - 1$ et $v(x) = x + 1$, puis calcule $u'(x)$ et $v'(x)$.",
                    "Étape 2 : Calcule $u'(x)v(x) - u(x)v'(x)$ avec soin.",
                    "Étape 3 : Concluis sur le signe de $f'(x)$ sur $]-1 ; +\\infty[$.",
                ],
                "draft": (
                    "Sur $]-1 ; +\\infty[$, $u$ et $v$ sont dérivables avec"
                    " $v(x) \\neq 0$, $u'(x) = 2$ et $v'(x) = 1$.\n"
                    "$f'(x) = \\frac{2(x + 1) - (2x - 1)(1)}{(x + 1)^2} ="
                    " \\frac{2x + 2 - 2x + 1}{(x + 1)^2} = \\frac{3}{(x +"
                    " 1)^2}$.\n"
                    "Comme $(x + 1)^2 > 0$ sur $]-1 ; +\\infty[$, on a $f'(x) >"
                    " 0$ : **$f$ est strictement croissante** sur $]-1 ;"
                    " +\\infty[$."
                ),
            },
            "Difficile": {
                "title": "Fonction produit avec racine et étude de signe (DS AEFE)",
                "statement": (
                    "Soit $g(x) = (x - 2)\\sqrt{x}$ sur $]0 ; +\\infty[$. "
                    "Montrer que pour tout $x > 0$, $g'(x) = \\frac{3x -"
                    " 2}{2\\sqrt{x}}$, puis dresser le tableau de variations de"
                    " $g$."
                ),
                "guide": [
                    "Étape 1 : Utilise la règle du produit avec $u(x) = x - 2$ ($u'(x) = 1$) et $v(x) = \\sqrt{x}$ ($v'(x) = \\frac{1}{2\\sqrt{x}}$).",
                    "Étape 2 : Mets tout au dénominateur commun $2\\sqrt{x}$ en écrivant $1 = \\frac{2\\sqrt{x}}{2\\sqrt{x}}$.",
                    "Étape 3 : Étudie le signe de $3x - 2$ pour $x > 0$ (le dénominateur est strictement positif).",
                ],
                "draft": (
                    "Sur $]0 ; +\\infty[$, $g'(x) = 1 \\cdot \\sqrt{x} + (x -"
                    " 2) \\cdot \\frac{1}{2\\sqrt{x}} = \\frac{2x + x -"
                    " 2}{2\\sqrt{x}} = \\frac{3x - 2}{2\\sqrt{x}}$.\n"
                    "Pour $x > 0$, $2\\sqrt{x} > 0$, donc $g'(x)$ a le signe de"
                    " $3x - 2$.\n"
                    "$3x - 2 \\ge 0 \\iff x \\ge \\frac{2}{3}$.\n"
                    "Ainsi, $g$ est **décroissante** sur $\\left]0 ;"
                    " \\frac{2}{3}\\right]$ et **croissante** sur"
                    " $\\left[\\frac{2}{3} ; +\\infty\\right[$, avec un"
                    " minimum en $x = \\frac{2}{3}$."
                ),
            },
        },
        "quiz": {
            "q": "Si $f'(x) = 0$ en $x_0 = 3$, peut-on affirmer que $f$ admet un extremum local en $3$ ?",
            "opts": [
                "Oui, toujours",
                "Non, il faut que $f'(x)$ change de signe en $3$",
                "Seulement si $f(3) = 0$",
            ],
            "ans": 1,
            "exp": (
                "Annuler la dérivée ne suffit pas : $f'(x)$ doit **changer de"
                " signe** en passant par $3$ (par exemple $f(x) = (x - 3)^3$ a"
                " $f'(3) = 0$ sans extremum)."
            ),
        },
    },
    "Fonction exponentielle": {
        "resume": (
            "Maîtriser l'unique fonction dérivable sur $\\mathbb{R}$ égale à sa"
            " dérivée et vérifiant $\\exp(0) = 1$, ses propriétés algébriques"
            " et les études de fonctions associées."
        ),
        "notions": [
            (
                "Connaître la définition : $\\exp' = \\exp$ sur $\\mathbb{R}$ et"
                " $e^0 = 1$ ($e \\approx 2,718$)"
            ),
            (
                "Appliquer les relations algébriques : $e^{a+b} = e^a e^b$,"
                " $e^{-a} = \\frac{1}{e^a}$, $(e^a)^n = e^{na}$"
            ),
            (
                "Utiliser la stricte croissance de $\\exp$ : $e^A < e^B \\iff A"
                " < B$ et $e^A = e^B \\iff A = B$"
            ),
            (
                "Dériver $x \\mapsto e^{u(x)}$ : formule $[e^{u(x)}]' = u'(x)"
                " e^{u(x)}$"
            ),
        ],
        "formulas": [
            (
                "Produit, quotient & puissance",
                "$e^{a+b} = e^a e^b$  ;  $e^{a-b} = \\frac{e^a}{e^b}$  ; "
                " $(e^a)^n = e^{na}$",
            ),
            (
                "Signe & stricte monotonie",
                "Pour tout $x \\in \\mathbb{R}$, $e^x > 0$ ; $e^a = e^b"
                " \\iff a = b$ ; $e^a < e^b \\iff a < b$",
            ),
            (
                "Dérivée d'une composée",
                "$[e^{u(x)}]' = u'(x)e^{u(x)}$ (en particulier $[e^{kx}]' ="
                " ke^{kx}$)",
            ),
        ],
        "reflex": (
            "$e^X$ est **toujours strictement positif** : dans un produit"
            " $e^x \\cdot P(x)$, le signe dépend uniquement de $P(x)$."
        ),
        "pitfall": (
            "Écrire $e^{a+b} = e^a + e^b$ (faux !) ou oublier de multiplier"
            " par $u'(x)$ en dérivant $e^{u(x)}$."
        ),
        "exercises": {
            "Facile": {
                "title": "Simplification et équation exponentielle",
                "statement": (
                    "Simplifier $A = \\frac{e^{3x} \\cdot e^{-x}}{e^x}$, puis"
                    " résoudre dans $\\mathbb{R}$ l'équation $e^{2x - 1} = e^3$."
                ),
                "guide": [
                    "Étape 1 : Additionne les exposants au numérateur : $e^{3x - x} = e^{2x}$, puis soustrais $x$.",
                    "Étape 2 : Utilise l'injectivité / stricte croissance de l'exponentielle pour passer aux exposants.",
                ],
                "draft": (
                    "$A = e^{3x - x - x} = e^x$.\n"
                    "Pour tout $x \\in \\mathbb{R}$, $e^{2x - 1} = e^3 \\iff"
                    " 2x - 1 = 3 \\iff 2x = 4 \\iff x = 2$.\n"
                    "L'ensemble des solutions est $S = \\{2\\}$."
                ),
            },
            "Moyen": {
                "title": "Dérivée et variations d'un produit",
                "statement": (
                    "Soit $f(x) = (x - 1)e^{-x}$ sur $\\mathbb{R}$. Calculer"
                    " $f'(x)$ et étudier les variations de $f$."
                ),
                "guide": [
                    "Étape 1 : Pose $u(x) = x - 1$ ($u'(x) = 1$) et $v(x) = e^{-x}$ ($v'(x) = -e^{-x}$).",
                    "Étape 2 : Calcule $(uv)'$ et factorise par $e^{-x}$.",
                    "Étape 3 : Comme $e^{-x} > 0$, le signe de $f'(x)$ est celui du facteur restant.",
                ],
                "draft": (
                    "Sur $\\mathbb{R}$, $f'(x) = 1 \\cdot e^{-x} + (x - 1)(-e^{-x})"
                    " = (1 - x + 1)e^{-x} = (2 - x)e^{-x}$.\n"
                    "Comme $e^{-x} > 0$ sur $\\mathbb{R}$, $f'(x)$ a le signe de"
                    " $2 - x$.\n"
                    "$f$ est **croissante** sur $]-\\infty ; 2]$ et"
                    " **décroissante** sur $[2 ; +\\infty[$, avec un maximum"
                    " $f(2) = e^{-2}$."
                ),
            },
            "Difficile": {
                "title": "Inéquation avec exponentielle et factorisation (DS AEFE)",
                "statement": (
                    "Résoudre dans $\\mathbb{R}$ l'inéquation $e^{2x} - 3e^x +"
                    " 2 \\le 0$."
                ),
                "guide": [
                    "Étape 1 : Pose le changement de variable $X = e^x$ avec $X > 0$.",
                    "Étape 2 : Résous $X^2 - 3X + 2 \\le 0$ en factorisant le trinôme.",
                    "Étape 3 : Reviens à $x$ en utilisant $e^x > 0$ et la croissance de $\\ln$ / encadrement par $e^0$ et $e^{\\ln 2}$ (ou $e^a$).",
                ],
                "draft": (
                    "Posons $X = e^x > 0$. L'inéquation devient $X^2 - 3X + 2"
                    " \\le 0$, soit $(X - 1)(X - 2) \\le 0$.\n"
                    "Comme $X > 0$, ce produit est négatif ou nul pour $1 \\le"
                    " X \\le 2$, c'est-à-dire $1 \\le e^x \\le 2$.\n"
                    "Par stricte croissance de l'exponentielle (avec $e^0 = 1$ et"
                    " $e^{\\ln 2} = 2$), on obtient **$0 \\le x \\le \\ln 2$**,"
                    " soit $S = [0 ; \\ln 2]$."
                ),
            },
        },
        "quiz": {
            "q": "Quelle est la dérivée sur $\\mathbb{R}$ de $h(x) = e^{-3x}$ ?",
            "opts": ["$-3e^{-3x}$", "$e^{-3x}$", "$3e^{-3x}$"],
            "ans": 0,
            "exp": (
                "Avec $u(x) = -3x$, on a $u'(x) = -3$, donc $[e^{-3x}]' ="
                " -3e^{-3x}$."
            ),
        },
    },
    "Suites numériques": {
        "resume": (
            "Distinguer suites définies explicitement et par récurrence, étudier"
            " les variations, maîtriser suites arithmétiques et géométriques"
            " et leurs sommes."
        ),
        "notions": [
            (
                "Calculer les premiers termes d'une suite explicite ou"
                " récurrente ($u_{n+1} = f(u_n)$)"
            ),
            (
                "Étudier le sens de variation : signe de $u_{n+1} - u_n$ ou"
                " comparaison à $1$ si termes $> 0$"
            ),
            (
                "Reconnaître et utiliser suites arithmétiques ($u_{n+1} - u_n ="
                " r$) et géométriques ($u_{n+1} = q u_n$)"
            ),
            (
                "Calculer la somme des premiers termes d'une suite arithmétique"
                " ou géométrique"
            ),
            (
                "Introduire une suite auxiliaire $v_n$ pour étudier une suite"
                " arithmético-géométrique"
            ),
        ],
        "formulas": [
            (
                "Suite arithmétique",
                "$u_n = u_0 + nr$  ;  $S = \\text{nb de termes} \\times"
                " \\frac{\\text{premier} + \\text{dernier}}{2}$",
            ),
            (
                "Suite géométrique",
                "$u_n = u_0 \\cdot q^n$  ;  si $q \\neq 1$, $S ="
                " \\text{premier} \\times \\frac{1 - q^{\\text{nb de termes}}}{1"
                " - q}$",
            ),
            (
                "Sens de variation",
                "$u_{n+1} - u_n > 0 \\implies$ croissante ; si $u_n > 0$ et"
                " $\\frac{u_{n+1}}{u_n} > 1 \\implies$ croissante",
            ),
        ],
        "reflex": (
            "Dans une somme de termes consécutifs, compte toujours"
            " **le nombre de termes** : de $u_0$ à $u_n$, il y a $n + 1$"
            " termes !"
        ),
        "pitfall": (
            "Écrire $u_n = u_0 + nr$ alors que la suite démarre à $u_1$ (il"
            " faut alors $u_n = u_1 + (n - 1)r$), ou oublier de vérifier que"
            " $u_n > 0$ avant de faire un quotient."
        ),
        "exercises": {
            "Facile": {
                "title": "Sens de variation d'une suite explicite",
                "statement": (
                    "Soit $(u_n)_{n \\ge 0}$ la suite définie par $u_n = 3n -"
                    " n^2$. Étudier le sens de variation de $(u_n)$."
                ),
                "guide": [
                    "Étape 1 : Exprime $u_{n+1}$ en remplaçant $n$ par $(n + 1)$ entre parenthèses.",
                    "Étape 2 : Calcule $u_{n+1} - u_n$ et développe soigneusement.",
                    "Étape 3 : Détermine pour quels entiers $n \\ge 0$ cette différence est positive ou négative.",
                ],
                "draft": (
                    "Pour tout $n \\ge 0$, $u_{n+1} - u_n = [3(n + 1) - (n +"
                    " 1)^2] - (3n - n^2) = (3n + 3 - n^2 - 2n - 1) - 3n + n^2 ="
                    " 2 - 2n$.\n"
                    "On a $2 - 2n \\ge 0 \\iff n \\le 1$.\n"
                    "Ainsi, $u_0 < u_1 = u_2$, puis pour tout $n \\ge 2$, $u_{n+1}"
                    " - u_n < 0$ : la suite est **décroissante à partir du rang"
                    " $n = 1$** (stricte pour $n \\ge 1$)."
                ),
            },
            "Moyen": {
                "title": "Somme des termes d'une suite géométrique",
                "statement": (
                    "Soit $(v_n)$ géométrique de raison $q = 0,5$ et de premier"
                    " terme $v_0 = 16$. Calculer $S = v_0 + v_1 + \\dots + v_6$."
                ),
                "guide": [
                    "Étape 1 : Compte le nombre de termes de $v_0$ à $v_6$ (il y en a $7$).",
                    "Étape 2 : Applique la formule de la somme avec premier terme $16$ et raison $0,5$.",
                ],
                "draft": (
                    "De $v_0$ à $v_6$, il y a $6 - 0 + 1 = 7$ termes.\n"
                    "$S = v_0 \\times \\frac{1 - q^7}{1 - q} = 16 \\times"
                    " \\frac{1 - (0,5)^7}{1 - 0,5} = 32 \\times \\left(1 -"
                    " \\frac{1}{128}\\right) = 32 \\times \\frac{127}{128} ="
                    " \\frac{127}{4} = 31,75$."
                ),
            },
            "Difficile": {
                "title": "Suite auxiliaire géométrique (classique DS AEFE)",
                "statement": (
                    "Soit $(u_n)$ définie par $u_0 = 1$ et, pour tout $n \\ge"
                    " 0$, $u_{n+1} = \\frac{1}{3}u_n + 2$. On pose $v_n = u_n -"
                    " 3$. Montrer que $(v_n)$ est géométrique et exprimer $u_n$"
                    " en fonction de $n$."
                ),
                "guide": [
                    "Étape 1 : Calcule $v_{n+1} = u_{n+1} - 3$ en remplaçant $u_{n+1}$.",
                    "Étape 2 : Factorise par $\\frac{1}{3}$ pour faire apparaître $v_n$.",
                    "Étape 3 : Déduis $v_n$, puis $u_n = v_n + 3$.",
                ],
                "draft": (
                    "Pour tout $n \\ge 0$, $v_{n+1} = u_{n+1} - 3 ="
                    " \\frac{1}{3}u_n + 2 - 3 = \\frac{1}{3}u_n - 1 ="
                    " \\frac{1}{3}(u_n - 3) = \\frac{1}{3}v_n$.\n"
                    "Donc $(v_n)$ est **géométrique** de raison $q = \\frac{1}{3}$"
                    " et de premier terme $v_0 = u_0 - 3 = -2$.\n"
                    "Ainsi, $v_n = -2 \\left(\\frac{1}{3}\\right)^n$, d'où"
                    " **$u_n = 3 - 2 \\left(\\frac{1}{3}\\right)^n$**."
                ),
            },
        },
        "quiz": {
            "q": "Combien y a-t-il de termes dans la somme $u_2 + u_3 + \\dots + u_{10}$ ?",
            "opts": ["8 termes", "9 termes", "10 termes"],
            "ans": 1,
            "exp": (
                "Le nombre de termes est $\\text{indice final} -"
                " \\text{indice initial} + 1 = 10 - 2 + 1 = 9$."
            ),
        },
    },
    "Trigonométrie & Produit scalaire": {
        "resume": (
            "Relier radians et degrés sur le cercle trigonométrique, résoudre"
            " des équations simples de type $\\cos x = \\cos a$, et maîtriser"
            " toutes les expressions du produit scalaire."
        ),
        "notions": [
            (
                "Convertir radians ↔ degrés et repérer les angles usuels"
                " ($0, \\frac{\\pi}{6}, \\frac{\\pi}{4}, \\frac{\\pi}{3},"
                " \\frac{\\pi}{2}, \\pi$)"
            ),
            (
                "Utiliser $\\cos^2 x + \\sin^2 x = 1$ et les angles associés"
                " ($-x, \\pi - x, \\pi + x, \\frac{\\pi}{2} - x$)"
            ),
            (
                "Calculer $\\vec{u} \\cdot \\vec{v}$ par projection orthogonale,"
                " norme/cosinus, coordonnées ou identités remarquables"
            ),
            (
                "Appliquer le théorème d'Al-Kashi et le théorème de la médiane"
            ),
        ],
        "formulas": [
            (
                "Produit scalaire & norme",
                "$\\vec{u} \\cdot \\vec{v} = \\|\\vec{u}\\| \\|\\vec{v}\\|"
                " \\cos(\\vec{u}, \\vec{v}) = xx' + yy'$  ;  $\\|\\vec{u}\\|^2"
                " = \\vec{u} \\cdot \\vec{u}$",
            ),
            (
                "Polarisation",
                "$\\vec{u} \\cdot \\vec{v} = \\frac{1}{2}\\left(\\|\\vec{u}"
                " + \\vec{v}\\|^2 - \\|\\vec{u}\\|^2 - \\|\\vec{v}\\|^2\\right)$",
            ),
            (
                "Théorème d'Al-Kashi",
                "$a^2 = b^2 + c^2 - 2bc\\cos\\widehat{A}$",
            ),
            (
                "Équations trigonométriques",
                "$\\cos x = \\cos a \\iff x = a + 2k\\pi$ ou $x = -a + 2k\\pi$"
                " ($k \\in \\mathbb{Z}$)",
            ),
        ],
        "reflex": (
            "Pour $\\sin x = \\sin a$, les solutions sont $x = a + 2k\\pi$ ou"
            " $x = \\pi - a + 2k\\pi$ (penser à la symétrie par rapport à l'axe"
            " des sinus)."
        ),
        "pitfall": (
            "Oublier le $+ 2k\\pi$ ($k \\in \\mathbb{Z}$) dans les équations"
            " trigonométriques ou confondre $\\cos(\\pi - x) = -\\cos x$ avec"
            " $\\cos x$."
        ),
        "exercises": {
            "Facile": {
                "title": "Produit scalaire avec coordonnées",
                "statement": (
                    "Dans un repère orthonormé, on donne $\\vec{u}(3 ; -2)$ et"
                    " $\\vec{v}(4 ; 6)$. Calculer $\\vec{u} \\cdot \\vec{v}$ et"
                    " en déduire si les vecteurs sont orthogonaux."
                ),
                "guide": [
                    "Étape 1 : Applique $xx' + yy'$.",
                    "Étape 2 : Deux vecteurs non nuls sont orthogonaux si et seulement si leur produit scalaire vaut $0$.",
                ],
                "draft": (
                    "$\\vec{u} \\cdot \\vec{v} = 3 \\times 4 + (-2) \\times 6 ="
                    " 12 - 12 = 0$.\n"
                    "Le produit scalaire est nul, donc $\\vec{u}$ et $\\vec{v}$"
                    " **sont orthogonaux**."
                ),
            },
            "Moyen": {
                "title": "Théorème d'Al-Kashi dans un triangle",
                "statement": (
                    "Dans un triangle $ABC$, on a $AB = 5$, $AC = 7$ et"
                    " $\\widehat{BAC} = \\frac{\\pi}{3}$. Calculer la longueur"
                    " $BC$."
                ),
                "guide": [
                    "Étape 1 : Écris $BC^2 = AB^2 + AC^2 - 2 \\cdot AB \\cdot AC \\cos\\left(\\frac{\\pi}{3}\\right)$.",
                    "Étape 2 : Rappel : $\\cos\\left(\\frac{\\pi}{3}\\right) = \\frac{1}{2}$.",
                ],
                "draft": (
                    "D'après le théorème d'Al-Kashi :\n"
                    "$BC^2 = AB^2 + AC^2 - 2 \\cdot AB \\cdot AC"
                    " \\cos\\left(\\frac{\\pi}{3}\\right) = 25 + 49 - 2"
                    " \\times 5 \\times 7 \\times \\frac{1}{2} = 74 - 35 = 39$.\n"
                    "Comme $BC > 0$, on a **$BC = \\sqrt{39}$**."
                ),
            },
            "Difficile": {
                "title": "Ensemble de points avec produit scalaire (DS AEFE)",
                "statement": (
                    "Soient $A$ et $B$ deux points distincts du plan. Déterminer"
                    " l'ensemble des points $M$ tels que"
                    " $\\overrightarrow{MA} \\cdot \\overrightarrow{MB} = 0$."
                ),
                "guide": [
                    "Étape 1 : Traduis géométriquement l'orthogonalité de $\\overrightarrow{MA}$ et $\\overrightarrow{MB}$.",
                    "Étape 2 : Pense aux cas particuliers où $M = A$ ou $M = B$.",
                ],
                "draft": (
                    "Si $M = A$ ou $M = B$, le produit scalaire vaut $0$.\n"
                    "Pour $M \\notin \\{A, B\\}$, $\\overrightarrow{MA} \\cdot"
                    " \\overrightarrow{MB} = 0$ équivaut à ce que les droites"
                    " $(MA)$ et $(MB)$ soient perpendiculaires, donc que le"
                    " triangle $AMB$ soit rectangle en $M$.\n"
                    "L'ensemble cherché est **le cercle de diamètre $[AB]$**."
                ),
            },
        },
        "quiz": {
            "q": "Quelle est la valeur exacte de $\\cos\\left(\\frac{5\\pi}{6}\\right)$ ?",
            "opts": ["$-\\frac{\\sqrt{3}}{2}$", "$\\frac{\\sqrt{3}}{2}$", "$-\\frac{1}{2}$"],
            "ans": 0,
            "exp": (
                "$\\frac{5\\pi}{6} = \\pi - \\frac{\\pi}{6}$, or"
                " $\\cos(\\pi - x) = -\\cos x$, donc"
                " $\\cos\\left(\\frac{5\\pi}{6}\\right) = -\\frac{\\sqrt{3}}{2}$."
            ),
        },
    },
    "Probabilités conditionnelles & Variables aléatoires": {
        "resume": (
            "Lire et construire un arbre pondéré, appliquer la formule des"
            " probabilités conditionnelles et des probabilités totales, et"
            " calculer espérance, variance et écart-type."
        ),
        "notions": [
            (
                "Construire un arbre pondéré : la somme des probabilités des"
                " branches issues d'un même nœud vaut $1$"
            ),
            (
                "Calculer une probabilité d'intersection : $P(A \\cap B) ="
                " P(A) \\times P_A(B)$"
            ),
            (
                "Appliquer la formule des probabilités totales sur une"
                " partition de l'univers"
            ),
            (
                "Déterminer la loi d'une variable aléatoire $X$, son"
                " espérance $E(X)$, sa variance $V(X)$ et son écart-type"
                " $\\sigma(X)$"
            ),
        ],
        "formulas": [
            (
                "Probabilité conditionnelle",
                "$P_A(B) = \\frac{P(A \\cap B)}{P(A)}$ (avec $P(A) > 0$)  ;"
                "  $P(A \\cap B) = P(A)P_A(B)$",
            ),
            (
                "Probabilités totales",
                "Si $(A_i)$ partitionne l'univers : $P(B) = \\sum P(A_i \\cap"
                " B)$",
            ),
            (
                "Espérance & variance",
                "$E(X) = \\sum x_i p_i$  ;  $V(X) = E(X^2) - [E(X)]^2$  ; "
                " $\\sigma(X) = \\sqrt{V(X)}$",
            ),
        ],
        "reflex": (
            "Dans un arbre pondéré, le produit le long d'une branche donne"
            " **l'intersection** ($\\cap$), et la somme de plusieurs branches"
            " disjointes donne **l'union / probabilité totale**."
        ),
        "pitfall": (
            "Confondre $P_A(B)$ et $P_B(A)$ : « la probabilité de $B$ sachant"
            " $A$ » n'est pas « la probabilité de $A$ sachant $B$ »."
        ),
        "exercises": {
            "Facile": {
                "title": "Lecture d'arbre pondéré",
                "statement": (
                    "Dans un sac, $40\\%$ des jetons sont rouges ($R$), les"
                    " autres bleus ($B$). Parmi les jetons rouges, $25\\%$ sont"
                    " gagnants ($G$). Calculer $P(R \\cap G)$."
                ),
                "guide": [
                    "Étape 1 : Identifie $P(R) = 0,4$ et $P_R(G) = 0,25$.",
                    "Étape 2 : Multiplie les deux probabilités.",
                ],
                "draft": (
                    "On a $P(R) = 0,4$ et $P_R(G) = 0,25$.\n"
                    "$P(R \\cap G) = P(R) \\times P_R(G) = 0,4 \\times 0,25 ="
                    " \\mathbf{0,1}$."
                ),
            },
            "Moyen": {
                "title": "Espérance d'une variable aléatoire",
                "statement": (
                    "Une variable aléatoire $X$ prend les valeurs $-2$, $1$ et"
                    " $5$ avec les probabilités respectives $0,2$, $0,5$ et"
                    " $0,3$. Calculer $E(X)$."
                ),
                "guide": [
                    "Étape 1 : Vérifie que $0,2 + 0,5 + 0,3 = 1$.",
                    "Étape 2 : Calcule $\\sum x_i p_i$.",
                ],
                "draft": (
                    "$E(X) = (-2) \\times 0,2 + 1 \\times 0,5 + 5 \\times 0,3 ="
                    " -0,4 + 0,5 + 1,5 = \\mathbf{1,6}$."
                ),
            },
            "Difficile": {
                "title": "Probabilité conditionnelle inversée (DS AEFE)",
                "statement": (
                    "Deux urnes $U_1$ et $U_2$ sont équiprobables au choix."
                    " $U_1$ contient $3$ boules rouges et $1$ noire ; $U_2$"
                    " contient $1$ boule rouge et $3$ noires. On tire une boule"
                    " rouge : quelle est la probabilité qu'elle provienne de"
                    " $U_1$ ?"
                ),
                "guide": [
                    "Étape 1 : Calcule d'abord $P(R) = P(U_1 \\cap R) + P(U_2 \\cap R)$.",
                    "Étape 2 : Calcule ensuite $P_R(U_1) = \\frac{P(U_1 \\cap R)}{P(R)}$.",
                ],
                "draft": (
                    "$P(U_1) = P(U_2) = 0,5$, $P_{U_1}(R) = \\frac{3}{4}$ et"
                    " $P_{U_2}(R) = \\frac{1}{4}$.\n"
                    "Par probabilités totales : $P(R) = 0,5 \\times"
                    " \\frac{3}{4} + 0,5 \\times \\frac{1}{4} = 0,375 + 0,125"
                    " = 0,5$.\n"
                    "Ainsi, $P_R(U_1) = \\frac{P(U_1 \\cap R)}{P(R)} ="
                    " \\frac{0,375}{0,5} = \\mathbf{0,75}$."
                ),
            },
        },
        "quiz": {
            "q": "Si $P(A) = 0,5$, $P(B) = 0,4$ et $A$ et $B$ sont incompatibles ($A \\cap B = \\emptyset$), que vaut $P(A \\cup B)$ ?",
            "opts": ["$0,9$", "$0,2$", "$0,1$"],
            "ans": 0,
            "exp": (
                "Comme $A$ et $B$ sont incompatibles, $P(A \\cup B) = P(A) +"
                " P(B) - P(A \\cap B) = 0,5 + 0,4 - 0 = 0,9$."
            ),
        },
    },
}


# ==============================================================================
# GRAPHIQUES VISUELS PAR CHAPITRE
# ==============================================================================
def render_chapter_visual(chapter_name: str):
    fig, ax = plt.subplots(figsize=(6.4, 3.3), dpi=120)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FCFBF9")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#9AA5B4")
    ax.spines["bottom"].set_color("#9AA5B4")
    ax.tick_params(colors="#334155", labelsize=9)

    if chapter_name == "Second degré":
        x = np.linspace(-2, 5, 300)
        y = (x - 1) * (x - 3)
        ax.plot(x, y, color="#1E3A5F", linewidth=2.4, label="P(x) = (x - 1)(x - 3)")
        ax.axhline(0, color="#64748B", linewidth=1)
        ax.scatter(
            [1, 3, 2], [0, 0, -1], color=["#C85A32", "#C85A32", "#2A6F54"], zorder=5
        )
        ax.annotate("Sommet (2 ; -1)", xy=(2, -1), xytext=(2.4, -1.6), fontsize=8.5, color="#2A6F54")
        ax.set_title("Parabole (a > 0) & racines", fontsize=10.5, color="#162238", pad=10)
        ax.legend(frameon=False, fontsize=8.5)

    elif chapter_name == "Dérivation & Étude de fonctions":
        x = np.linspace(-1, 3.5, 300)
        y = 0.4 * (x - 1) ** 3 - 1.5 * (x - 1) + 1
        tang = -1.5 * (x - 1) + 1
        ax.plot(x, y, color="#1E3A5F", linewidth=2.3, label="Courbe C_f")
        ax.plot(x, tang, "--", color="#C85A32", linewidth=1.8, label="Tangente en x = 1")
        ax.scatter([1], [1], color="#C85A32", zorder=5)
        ax.set_ylim(-2.5, 4.2)
        ax.set_title("Tangente : pente f '(a)", fontsize=10.5, color="#162238", pad=10)
        ax.legend(frameon=False, fontsize=8.5)

    elif chapter_name == "Fonction exponentielle":
        x = np.linspace(-2.5, 2.2, 300)
        ax.plot(x, np.exp(x), color="#1E3A5F", linewidth=2.4, label="y = exp(x)")
        ax.plot(x, np.exp(-x), "--", color="#2A6F54", linewidth=2.0, label="y = exp(-x)")
        ax.axhline(0, color="#64748B", linewidth=0.9)
        ax.scatter([0], [1], color="#C85A32", zorder=5)
        ax.set_ylim(-0.5, 7.5)
        ax.set_title("Croissance / décroissance exponentielle", fontsize=10.5, color="#162238", pad=10)
        ax.legend(frameon=False, fontsize=8.5)

    elif chapter_name == "Suites numériques":
        n = np.arange(0, 9)
        u_n = 3 - 2 * (0.5**n)
        ax.plot(n, u_n, "o-", color="#1E3A5F", linewidth=2.2, markersize=6, label="u_n = 3 - 2(0,5)^n")
        ax.axhline(3, linestyle=":", color="#C85A32", linewidth=1.5, label="Palier limite = 3")
        ax.set_ylim(0, 3.7)
        ax.set_xlabel("Rang n", fontsize=9, color="#334155")
        ax.set_title("Visualisation terme à terme d'une suite", fontsize=10.5, color="#162238", pad=10)
        ax.legend(frameon=False, fontsize=8.5)

    else:
        labels = ["P(A ∩ B)", "P(A ∩ B̄)", "P(Ā ∩ B)", "P(Ā ∩ B̄)"]
        vals = [0.24, 0.36, 0.16, 0.24]
        colors = ["#1E3A5F", "#4A77A8", "#2A6F54", "#94A3B8"]
        ax.bar(labels, vals, color=colors, width=0.52)
        ax.set_ylim(0, 0.48)
        ax.set_title("Répartition des probabilités (somme = 1)", fontsize=10.5, color="#162238", pad=10)

    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# ==============================================================================
# BARRE LATÉRALE : SÉLECTION DU CHAPITRE & PROGRESSION
# ==============================================================================
with st.sidebar:
    st.markdown("### 📚 Chapitres — Spé 1ère")
    selected_chapter = st.radio(
        "Choisis un chapitre :",
        list(CHAPTERS.keys()),
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown("### ✅ Validation des notions")
    chapter_info = CHAPTERS[selected_chapter]
    checked_count = 0
    for idx, notion in enumerate(chapter_info["notions"]):
        key = f"chk_{selected_chapter}_{idx}"
        if st.checkbox(notion, key=key):
            checked_count += 1

    total_notions = len(chapter_info["notions"])
    st.progress(checked_count / total_notions)
    st.caption(f"{checked_count} / {total_notions} notions validées sur ce chapitre.")


# ==============================================================================
# CORPS PRINCIPAL
# ==============================================================================
st.markdown(
    f"""
    <div class="hero-banner">
        <span class="pill-tag">Première Générale • Spécialité Mathématiques</span>
        <span class="pill-tag">Objectif DS AEFE & Bac</span>
        <h1 style="margin: 8px 0 6px 0; font-size: 2.05rem;">{selected_chapter}</h1>
        <p style="margin: 0; color: #334155; font-size: 1rem;">{chapter_info["resume"]}</p>
    </div>
""",
    unsafe_allow_html=True,
)

tab1, tab2, tab3 = st.tabs([
    "1. Notions & Fiche Visuelle",
    "2. Exercices Guidés & Rédaction Type",
    "3. Mini-Quiz Express",
])

# ------------------------------------------------------------------------------
# ONGLET 1 : NOTIONS, FORMULES & VISUEL
# ------------------------------------------------------------------------------
with tab1:
    col_left, col_right = st.columns([1.25, 1])

    with col_left:
        st.markdown('<div class="soft-card">', unsafe_allow_html=True)
        st.markdown("### 📐 Fiche de formules essentielles")
        for label, formula in chapter_info["formulas"]:
            st.markdown(f"**{label}**")
            st.latex(formula.replace("$", ""))
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown(
            f'<div class="tip-box"><strong>💡 Réflexe visuel :</strong>'
            f' {chapter_info["reflex"]}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="warn-box"><strong>⚠️ Piège classique en DS :</strong>'
            f' {chapter_info["pitfall"]}</div>',
            unsafe_allow_html=True,
        )

    with col_right:
        st.markdown('<div class="soft-card">', unsafe_allow_html=True)
        st.markdown("### 👀 Repère visuel")
        render_chapter_visual(selected_chapter)
        st.markdown("</div>", unsafe_allow_html=True)

        if checked_count < total_notions:
            st.info(
                "Astuce : coche les notions dans la barre latérale au fur et à"
                " mesure que tu les maîtrises avant de te lancer dans les"
                " exercices difficiles."
            )
        else:
            st.success(
                "Toutes les notions de ce chapitre sont cochées : tu peux"
                " attaquer sereinement l'onglet Exercices !"
            )

# ------------------------------------------------------------------------------
# ONGLET 2 : EXERCICES GUIDÉS PAS-À-PAS & RÉDACTION TYPE
# ------------------------------------------------------------------------------
with tab2:
    st.markdown("### 🎯 Générateur d'exercices progressifs")
    difficulty = st.segmented_control(
        "Niveau de difficulté :",
        options=["Facile", "Moyen", "Difficile"],
        default="Moyen",
        key=f"diff_{selected_chapter}",
    )

    ex = chapter_info["exercises"][difficulty]
    step_key = f"step_{selected_chapter}_{difficulty}"
    draft_key = f"draft_{selected_chapter}_{difficulty}"

    if step_key not in st.session_state:
        st.session_state[step_key] = 0
    if draft_key not in st.session_state:
        st.session_state[draft_key] = False

    st.markdown('<div class="soft-card">', unsafe_allow_html=True)
    st.markdown(f"**{ex['title']}** *(Niveau : {difficulty})*")
    st.markdown(ex["statement"])
    st.markdown("</div>", unsafe_allow_html=True)

    b1, b2, b3 = st.columns(3)
    with b1:
        if st.button("🧭 Indice / Étape suivante", key=f"btn_step_{selected_chapter}_{difficulty}", use_container_width=True):
            if st.session_state[step_key] < len(ex["guide"]):
                st.session_state[step_key] += 1
    with b2:
        if st.button("✍️ Voir la rédaction type", key=f"btn_draft_{selected_chapter}_{difficulty}", use_container_width=True):
            st.session_state[draft_key] = not st.session_state[draft_key]
    with b3:
        if st.button("🔄 Réinitialiser l'aide", key=f"btn_reset_{selected_chapter}_{difficulty}", use_container_width=True):
            st.session_state[step_key] = 0
            st.session_state[draft_key] = False

    for i in range(st.session_state[step_key]):
        st.markdown(
            f'<div class="tip-box">{ex["guide"][i]}</div>',
            unsafe_allow_html=True,
        )

    if st.session_state[draft_key]:
        st.markdown('<div class="redaction-box">', unsafe_allow_html=True)
        st.markdown("**📝 Idée de rédaction propre :**")
        for line in ex["draft"].split("\n"):
            st.markdown(line)
        st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# ONGLET 3 : MINI-QUIZ EXPRESS
# ------------------------------------------------------------------------------
with tab3:
    st.markdown("### ⚡ Mini-Quiz de vérification")
    quiz_data = chapter_info["quiz"]

    st.markdown('<div class="soft-card">', unsafe_allow_html=True)
    st.markdown(f"**Question :** {quiz_data['q']}")
    choice = st.radio(
        "Choisis une réponse :",
        quiz_data["opts"],
        index=None,
        key=f"quiz_choice_{selected_chapter}",
    )

    if st.button("Vérifier ma réponse", key=f"quiz_btn_{selected_chapter}"):
        if choice is None:
            st.warning("Sélectionne d'abord une proposition.")
        else:
            chosen_idx = quiz_data["opts"].index(choice)
            if chosen_idx == quiz_data["ans"]:
                st.success(f"Bien joué ! {quiz_data['exp']}")
            else:
                st.error(f"Pas tout à fait. {quiz_data['exp']}")
    st.markdown("</div>", unsafe_allow_html=True)
