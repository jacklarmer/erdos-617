"""Exact arithmetic for all sections of the candidate cutoff 10^9."""
from fractions import Fraction as Q


def early():
    checks = 0

    def check(label, condition):
        nonlocal checks
        if not condition:
            raise AssertionError(label)
        checks += 1

    r0 = 10**9
    rho, error, a = Q(1, r0), Q('.00113'), Q('.001')
    edge = Q('.000001001')
    cap = Q('.000080')
    check("Marking budget", 999+29 <= 1030 and 1030+30 <= 1060)
    check("Turan error", 1061**2 * rho < error)
    check("Two light cliques", a*a + rho <= edge)
    check("Two light supports", (1-a-Q('.84'))**2 > edge)

    def exclude(contact, limit):
        check("Forbidden subset " + str(limit),
              contact*limit > a + (limit+rho)*(limit+2*rho)/2)

    pmax = Q('.0012')
    exclude(Q('.84'), pmax)
    exclude(Q('.055'), Q('.024'))
    check("Primary fraction", Q('.84') - (pmax+rho)/2 >= Q('.839'))
    check("Total primary", 1/Q('.839') < Q('1.2'))
    check("Initial d", 1-1/Q('.839') > -Q('.20'))
    v = 1 - a - Q('.84')
    check("Raw list", v == Q('.159'))
    check("No fixed vertices", edge/2*(2/v)**2 < cap)
    check("Positive denominator", 60 > 4/v)

    def R(gamma):
        return ((gamma+30*a)**2 + error + cap)/(60-4/v)

    def B(gamma):
        return 4*R(gamma)/v + cap

    def G(gamma, s):
        return (B(gamma) + (gamma+s*a)**2 + error)/2

    check("d < .002", 4*a - (2*a)**2 - error > B(2*a+rho))
    check("Secondary count", 6*(Q('.055')-Q('.025')) >= Q('.16'))
    check("Secondaries", Q('.16')+Q('.025') == Q('.185'))
    u, w = Q('.627'), Q('.049')
    check("Two fixed points, exceptional lists", 1-a-2*Q('.185') > u)
    check("Two fixed points, other lists", 1-a-2*Q('.055')-Q('.84') >= w)
    gamma = Q('.20')
    cost = 2*G(gamma,14)/u + 4*R(gamma)/w + edge/2*(14/u+2/w)**2
    check("Fixed pair error", cost < Q('.27'))
    check("Fixed pair contradiction", (gamma+Q('.50')+Q('.08'))**2+error+Q('.27') < 1)
    check("Secondary credit", Q('.024')+rho < Q('.025'))
    check("Contact charge", Q('.09')-Q('.025') > Q('.72')*Q('.09'))
    check("Distribution of weights", pmax/Q('1.2') <= Q(1,30))
    check("Missing pairs", Q('1.2')*(pmax/2+rho) < Q('.00073'))
    check("Cost factor", Q('1.2')/Q('.08') == 15)
    steps = [('.610', '.125'), ('.310', '.063'), ('.145', '.031'), ('.070', '.016'), ('.037', '.009'), ('.022', '.006'), ('.016', '.0046'), ('.013', '.004')]
    for z0, new in steps:
        z, bound = Q(z0), Q(new)
        check("Subset fits at " + z0, z > gamma and z+gamma+rho < 1)
        check("Bound h below " + z0,
              2*(z-gamma)-(z-gamma)**2-error > B(gamma)+z+rho)
        check("Improve d to " + new,
              Q('.16')*z + Q('.00073') + 15*R(gamma) < bound and 2*a < bound)
        gamma = bound

    check("Contact mass", (2*a+gamma)/Q('.72') < Q('.009'))
    check("Weighted contact", R(gamma) < Q('.00007'))
    check("Contact in four rows", G(gamma,4) < Q('.0015'))
    check("Remainder deficit", Q('.28')-Q('.025') > Q('.91')*Q('.28') and (2*a+gamma)/(Q('.28')*Q('.91'))-2*a < Q('.025'))
    for j, eta in enumerate(('.001','.005','.018')):
        u = 1 - a - j*Q('.28')
        w = u - Q('.28')
        check(f"Positive list for {j}", w > 0)
        cost = 2*Q('.0015')*(j>0)/u + 4*Q('.00007')/w + edge/2*(j/u+2/w)**2
        check(f"Conditional estimate for {j}", cost < Q(eta))
    print(f"Sections 1 to 4 passed {checks} exact numerical checks.")


def main():
    checks = 0

    def less(label, left, right):
        nonlocal checks
        if not left < right:
            raise AssertionError(f"{label} failed: {left} >= {right}")
        checks += 1

    def equal(label, left, right):
        nonlocal checks
        if left != right:
            raise AssertionError(f"{label} failed: {left} != {right}")
        checks += 1

    # Section 5. Inputs from the reduction and the conditional bound.
    rho, k_max = Q(1, 10**9), 1030
    error, loss = Q(".00113"), Q(".025")
    eta = (Q(".001"), Q(".005"), Q(".018"))
    light_deficit, contact = Q(".001"), Q(".28")
    light_min = 1 - light_deficit
    mixed = Q(".00007")  # upper bound on sum_i m_i g_i
    less("(3) Turan error", (k_max + 1) ** 2 * rho, error)
    phi_loss = Q(".00176")
    less("(10) Loss in Phi(Z)", loss**2 + error, phi_loss)

    # In (11), a nonadjacent pair forces k >= 2 via (9) on the empty
    # set. The gain 2d-d^2 is increasing up to each rounded subset size.
    low, high, union = Q(".966"), Q("1.07"), Q("1.95")
    less("A pair is impossible when k=1", eta[2], 1)
    for j, bound, size in ((1, low, Q(".004")), (2, union, Q(".018"))):
        less(f"(11) Subset fits for j={j}", size + rho, j - bound - loss)
        less(f"(11) Increasing gain for j={j}", size + rho, 1)
        less(f"(11) Contradiction for j={j}", eta[j], 2 * size - size**2 - error)

    z, slope = Q(".027"), 2 * (high - 1)
    equal("Gain coefficient on high-degree sets", slope, Q(".14"))
    less("Removing floor(.027r) vertices", eta[0] + phi_loss,
         slope * (z - rho) - z**2)
    overlap = 2 * high - union
    equal("Common-neighbor bound for nonedges", overlap, Q(".19"))
    boundary_error = (eta[1] + phi_loss) / 2
    equal("(12) Boundary error", boundary_error, Q(".00338"))

    # The derivative of the lower bound for |K_x|/r is largest at a=low.
    threshold, initial = Q(".64"), Q(".68")
    crossing = low - threshold
    equal("Crossing degree from excluded vertices", crossing, Q(".326"))
    less("Two members of K_x are adjacent", overlap, 2 * threshold - high)
    less("Decreasing bound on K_x", 1 - low / crossing, 0)
    boundary = high * (high - low) + 2 * boundary_error
    less("Size of K_x", initial, high - z - boundary / crossing)
    less("Intersecting cliques merge", overlap, 2 * initial - high)

    # The bound on a-q is z + (z*(high-low)+boundary_error)/(q-shift).
    # It decreases once the denominator is positive.
    shift = overlap + high - low
    equal("Shift in the denominator", shift, Q(".294"))
    less("Positive denominator", shift, initial)
    less("Decreasing bound on a-q", 0, z * (high - low) + boundary_error)
    gap, new = Q(".044"), Q(".92")
    less("Maximal clique gap", ((initial - overlap) * z + boundary_error)
         / (initial - shift), gap)
    less("Maximal clique size", new, low - gap)
    equal("Total shortfall in L", loss + z, Q(".052"))
    less("At least k cliques", loss + z, 1)
    less("Incident edge bound decreases", high, 2 * new)
    less("Transversal through k+1 cliques", new * (high - new), new**2 / 4)

    # For the light rows the sum of normalized deficits is at most 1.
    # Each of the k+1 choices activates at most two rows.
    available = Q(".07")
    active = 2 * (k_max + 1)
    less("Transversal through active light rows",
         light_deficit + active * rho, available**2 / 4)
    trigger = light_min - available - contact
    equal("Contact needed beyond an activating vertex", trigger, Q(".649"))
    less("Expected active blocked rows", 4 * mixed / (new**2 * trigger), 1)

    # For 0 <= u <= z, the correction u*(slope-u) is nonnegative.
    less("(13) Sign of the correction", z, slope)
    new_edges, new_min = phi_loss / 2, Q(".958")
    equal("(13) Edges between new rows", new_edges, Q(".00088"))
    less("(13) New row size", phi_loss, (1 - new_min) ** 2)

    # Section 6 uses relaxed versions of both estimates in (13).
    edge_cap, row_min = Q(".00112"), Q(".952")
    less("Relaxed edge cap", new_edges, edge_cap)
    less("Relaxed row size", row_min, min(new_min, light_min))
    label, strong = Q(".385"), Q(".78")
    choices, available = Q(".17"), Q(".067")
    less("Excluded by two prescribed vertices", 2 * label, strong)
    less("New choices after exclusions", choices, row_min - strong)
    active = 2 * k_max + 4
    less("Light lists after exclusions",
         light_deficit + active * rho, available**2 / 4)
    needed, small = Q(".15"), Q(".09")
    less("Contact needed to block", needed, light_min - strong - available)
    equal("Additional contact for a small witness", needed - small, Q(".06"))

    # The first mass bound applies to any four light indices. The second
    # is the total contact L_.09. The final term uses sum_i m_i g_i.
    four, mass = Q(".0015"), Q(".009")
    conflicts = edge_cap / choices**2
    prescribed = four / (choices * needed)
    large = mass / (choices * small)
    other = mixed / (choices**2 * (needed - small))
    less("Expected conflicts and blocked rows",
         conflicts + prescribed + large + other, Q(".74"))

    # For the ceiling in the b_i test, minimize the left side at p=.16
    # and maximize the right side at p=.16+rho.
    deficit, outside = 1 - row_min, Q(".16")
    equal("Maximum row deficit", deficit, Q(".048"))
    less("Each row member has its own label", label, row_min)
    capacity = deficit + (outside + rho) * (outside + 2 * rho) / 2
    less("Bound on b_i", capacity, label * outside)
    equal("Missing fraction for a sole outside label", 1 - strong, Q(".22"))
    less("Positive denominator for s_i", 0, strong - rho)
    less("Bound on s_i / v_i when v_i > 0", (1 - rho) / (strong - rho), 2)
    # s_i <= 2 v_i implies B_i-v_i <= (b_i-rho)/2.
    bonus = outside / 2
    equal("Bound on B_i-v_i", bonus, Q(".080"))
    own = 2 * deficit
    equal("Cost of a label within the row", own, Q(".096"))
    first = max(own, 1 - strong + bonus)
    extra = max(own, 1 - label + bonus)
    equal("Cost of a strong label", first, Q(".300"))
    equal("Cost of any additional label", extra, Q(".695"))
    less("Cost of two labels", first + extra, 1 - rho)
    less("Cost of each further label", extra, 1 - rho)

    print(f"Sections 5 to 6 passed {checks} exact numerical checks.")


if __name__ == "__main__":
    early()
    main()
