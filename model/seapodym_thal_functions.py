"""Process functions of SEAPODYM-THAL that are not part of SeapoPym.

The SEAPODYM-THAL blueprint (`blueprint/seapodym_thal.yaml`) multiplies the net primary production by a
temperature factor before it is injected into the age-0 cohort:

    production[age 0] = E · exp(γE · (Tn − Tn_ref)) · NPP

Importing this module registers the two functions below in the global SeapoPym registry, so that the
blueprint can resolve them: import it before `seapopym.compiler.compile_model`.

These functions are copied without change of behaviour from `model/common/functions.py` of the project
repository (Mercator Ocean International), which also holds functions of variants not retained in D3.3.
"""

from __future__ import annotations

import jax.numpy as jnp

from seapopym.blueprint import functional


@functional(
    name="efft:temperature_factor",
    units={"temp": "degC", "gamma": "1/delta_degC", "t_ref": "degC", "return": "dimensionless"},
)
def temperature_factor(temp: jnp.ndarray, gamma: float, t_ref: float) -> jnp.ndarray:
    """Multiplicative factor of the transfer efficiency, exp(γE · (Tn − Tn_ref)).

    Same form as the mortality of SEAPODYM-LMTL (`lmtl:mortality`): the temperature is the Gillooly-normalised
    temperature, floored at t_ref, seen by each functional group (day/night weighted mean of its layers). With
    γE = 0 the factor is 1 and the standard model is recovered. At equilibrium, biomass scales as
    E · exp(γE · Tn) · NPP / (λ0 · exp(γλ · Tn)): if mortality were free, only γE − γλ would be constrained by
    biomass observations, which is why λ0 and γλ are fixed from the literature.

    Args:
        temp: Normalised temperature seen by the group [degC].
        gamma: Thermal sensitivity of the efficiency γE [1/degC].
        t_ref: Normalised reference temperature [degC].

    Returns:
        Dimensionless factor, equal to 1 at t_ref.
    """
    return jnp.exp(gamma * (temp - t_ref))


@functional(
    name="foodlim:limited_npp",
    units={"npp": "g/m^2/s", "f_food": "dimensionless", "return": "g/m^2/s"},
)
def limited_npp(npp: jnp.ndarray, f_food: jnp.ndarray) -> jnp.ndarray:
    """Net primary production multiplied by a dimensionless factor (here the temperature factor).

    Args:
        npp: Net primary production [g/m^2/s].
        f_food: Dimensionless factor.

    Returns:
        Modulated primary production [g/m^2/s], then injected by `lmtl:npp_injection`.
    """
    return npp * f_food
