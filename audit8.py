"""Exact arithmetic checks for the candidate cutoff r >= 10^8.

Run with Python 3. Each decimal is interpreted as an exact rational.
The largest applicable rho bounds adverse rounding and error terms.
The combinatorial and probabilistic arguments are in the proof.
"""
from fractions import Fraction as Q


def main():
    count = 0

    def check(label, claim):
        nonlocal count
        if not claim:
            raise ArithmeticError(label)
        count += 1

    rho = Q(1, 10**8)
    a = Q(".0021")
    eps = Q(".0037")
    edge = Q(".00000442")
    check("Initial marking", 477*a > 1)
    check("Heavy rows", 476+64 <= 542 and 542+65 <= 607)
    check("(3) Turan error", 608**2*rho < eps)
    check("(2) Cross edges", a*a+rho <= edge)
    check("Double with two light supports", (1-a-Q(".84"))**2 > edge)

    def subset_test(label, threshold, size, deficit):
        # threshold*p <= (1-rho-p)*deficit + p*(p+rho)/2
        t, b = Q(threshold), Q(size)
        check(label, t*b > (1-b)*deficit + (b+rho)*(b+2*rho)/2)

    p_max = Q(".00251")
    check("Primary bound", Q(".84")*p_max > a+(p_max+rho)*(p_max+2*rho)/2)
    check("Primary sum", Q(".84")-(p_max+rho)/2 > Q(".838") > 1/Q("1.2"))
    subset_test("Outside contacts", ".066", ".04999", a)
    check("Secondary deduction", Q(".04999")+rho < Q(".050"))
    check("Secondary terms", 10*(Q(".066")-Q(".050")) >= Q(".16"))
    check("Secondary row count", 2*9+4 <= 24)
    check("Primary square term", Q("1.2")*(p_max/2+rho) < Q(".00151"))

    v0 = Q(".1579")
    err0 = Q(".000355")
    check("Witness list", v0 <= 1-a-Q(".84"))
    check("(5) Initial error", 2*edge/v0**2 < err0)
    check("(6) Admissible order", Q(".20")+65*a < 1)

    def bounds(gamma, n):
        R = ((gamma+a*n)**2+eps+err0)/(2*n-4/v0)
        B = 4*R/v0+err0
        def G(s):
            return (B+(gamma+a*s)**2+eps)/2
        return R, B, G

    d_plus = Q(".005")
    check("Upper bound on d", 2*d_plus-d_plus**2-eps > bounds(d_plus+rho,48)[1])
    check("Averaging weights", p_max/Q("1.2") <= Q(1,65))
    cases = {
        1: (Q(".20"),65,Q(".50"),Q(".08")),
        2: (Q(".032"),48,Q(".62"),Q(".23")),
    }
    u,v = Q(".577"),Q(".0259")
    check("Secondary lists", u <= 1-a-2*Q(".21") and v <= v0-2*Q(".066"))
    for case,(gamma,n,lam,nu) in cases.items():
        R,B,G = bounds(gamma,n)
        err = 2*G(24)/u + 4*R/v + edge/2*(24/u+2/v)**2
        check(f"Missing pair order {case}", gamma+lam+nu < 1)
        check(f"Missing pair bound {case}", err < 1-(gamma+lam+nu)**2-eps)
    steps = [
        (1,".580",".115"),
        (1,".290",".058"),
        (1,".150",".032"),
        (2,".065",".015"),
        (2,".035",".009"),
        (2,".023",".0068"),
        (2,".019",".006"),
    ]
    gamma = Q(".20")
    for case,z0,new in steps:
        limit,n,lam,nu = cases[case]
        z0,new = Q(z0),Q(new)
        R,B,G = bounds(gamma,n)
        check(f"Step {gamma} applicability", gamma <= limit and d_plus < new)
        check(f"Step {gamma} subset order", z0 > gamma and z0+gamma+rho < 1)
        check(f"Step {gamma} contradiction",
              2*(z0-gamma)-(z0-gamma)**2-eps > B+2*(1-lam)*(z0+rho))
        check(f"Step {gamma} next bound", Q(".16")*z0+Q(".00151")+Q("1.2")*R/nu < new)
        gamma = new

    R,B,G = bounds(gamma,48)
    M,small = Q(".00022"),Q(".005")
    check("(8) Contact bounds", R < M and G(5) < small)
    contact,short = Q(".31"),Q(".038")
    check("Shortfall in Z", (d_plus+gamma)/(contact-Q(".050"))-d_plus < short)
    eta = [Q(".0014"),Q(".0175"),Q(".043")]
    for j in (0,1,2):
        u = 1-a-contact*j
        v = u-contact
        err = 2*small*(j>0)/u+4*M/v+edge/2*(j/u+2/v)**2
        check(f"(9) at {j}", v>0 and err < eta[j])

    loss,low,high,z = Q(".0052"),Q(".95"),Q("1.10"),Q(".043")
    check("(10) Loss", short**2+eps < loss)
    for j,cut,target in [(1,low,Q(".011")),(2,Q("1.93"),Q(".030"))]:
        check(f"(11) Subset order {j}", j-cut-short > target+rho)
        check(f"(11) Contradiction {j}", 2*target-(target+rho)**2-eps > eta[j])

    overlap=Q(".27")
    check("Excluded degree bound", 2*(high-1)*(z-rho)-z*z > loss+eta[0])
    check("Removing all excluded points", z < 2*(high-1))
    check("Nonadjacent pair overlap", 2*high-Q("1.93") <= overlap)
    q0,b0,inside = Q(".76"),Q(".033"),Q(".69")
    check("Uncovered vertex inequality", q0-overlap >= Q(".49") > high-low)
    check("(12) Boundary", (loss+eta[1])/(1-(high-low)/(q0-overlap)) < b0)
    check("Clique and merge", 2*inside-high > overlap and 2*q0-high > overlap)
    check("Initial clique size", low-z-b0/(low-inside) > q0)
    check("Total order of V", short+z <= Q(".081") < 1)

    room=Q(".68")
    check("Recovering a transversal", 1-a-contact > room)
    extra = M/(q0*q0*room)+edge/(2*q0*q0*room**2)
    check("Excess cliques", (1+loss)/(2*q0**2)+extra < 1)
    C1,new = Q(".0026"),Q(".92")
    check("(13) New rows", loss/2 <= C1 and loss < (1-new)**2)

    light,large,strong = Q(".31"),Q(".40"),Q(".78")
    u,v,choices=Q(".217"),Q(".067"),Q(".12")
    check("New lists", choices <= new-max(strong,2*large))
    check("Light lists", u < 1-a-max(strong,2*light))
    check("Witness lists", v < 1-a-2*light-contact)
    total=C1/choices**2+small/(choices*u)+M/(choices**2*v)
    total+=edge/2*(5/u+1/(choices*v))**2
    check("Final extension", total < 1)
    subset_test("Light capacity",".31",".008",a)
    subset_test("New capacity",".40",".22",1-new)
    denom,sole=Q(".2899"),Q(".779")
    check("New denominator", large-(Q(".22")+rho)/2 > denom)
    check("Sole labels", strong-rho > sole > Q(".5"))
    check("Sole-label cost", (1-new)/sole < Q(".103"))
    vmax=1-new
    check("Increasing new cost", denom/(denom+vmax)**2 + 1/sole > 2)
    check("New cost", (vmax/(denom+vmax)+vmax/sole-2*vmax)/2 < Q(".080"))
    check("Large label cost", 1-strong+Q(".080") <= Q(".300"))
    check("Other label cost", max(1-light+Q(".004"),1-large+Q(".080")) <= Q(".694"))
    check("Two labels", Q(".300")+Q(".694") < 1-rho)
    check("Many labels", 4*Q(".694") < 3*(1-rho))
    print(f"All {count} exact numerical checks passed for r >= 10^8.")


if __name__ == "__main__":
    main()
