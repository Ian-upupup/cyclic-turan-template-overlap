"""All-m combinatorial certificate and independent literal verification, no packages."""
import all_m_certificate, independent_generators, independent_literal, full_tuple_check
def main():
    for v in (0,1):all_m_certificate.cert(v)
    for v in (0,1):independent_generators.run(v)
    for m in (1,2,3):independent_literal.checks(m)
    full_tuple_check.main()
    print('PASS both all-m inequalities; independent finite certificates and complete small census')
if __name__=='__main__':main()
