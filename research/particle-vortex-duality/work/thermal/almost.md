# 正质量的近 Lipschitz 模与质量幂的全段估计

**条件定理，研究推导待复核。** 在[全段温度与相关长度比较](length.md)的假设下，仍只需临界柱曲率有界及上指数小于二的热单位。记
$$
                  m_R(t)=R m_{\rm ax}(\beta_\chi-t/T_R) .
$$
在实温度紧区间 $J$ 有一致正界 $0<a\le m_R\le A$ 时，
$$
   \boxed{\quad
       0\le m_R(t+u)-m_R(t)\le C_J u\log^2(e/u)
                           \quad(0<u\le1,\ t,t+u\in J).
         \quad}                                                     \tag{1}
$$
全段 $0\le t\le t+u\le L$，选 $1<\alpha\le2\gamma<2$，$\gamma>1/2$ 为小接线幂，令 $y=3-\alpha$。对 $0<u\le1$ 有
$$
   \boxed{\begin{aligned}
      0\le m_R(t+u)^r-m_R(t)^r
                &\le C_{L,r}\,u^{r/y}                    &&(0<r<y),\\
      0\le m_R(t+u)^y-m_R(t)^y
                &\le C_L\,u\log^2(e/u) .
   \end{aligned}}                                                    \tag{2}
$$
两式均传至[同列真实质量函数](rate.md#同一升温列的真实质量)。$r=1$ 给全段 $1/y>1/2$ 的一致 Hölder 界。没有断言 $\mathfrak m(t)$ 必离开零，也没有得到 Lipschitz 常数。

## 一阶和二阶差分

取横向边长 $nR$ 的周期柱，$n$ 取大二幂。由[一荷变分及真空有隙](bend.md#只需真空有隙)，只要 $0<h\le c_J/n$，$a_n=R E_{\rm per}(nR)$ 有
$$
                    a_n(t+h)+a_n(t-h)-2a_n(t)\le C n^2 h^2 .
$$
在略大的温段操作，仍有正隙。将温度三处分别用[接线片的谱端比较 (1)](extreme.md)换回 $m_R$，得
$$
    m_R(t+h)+m_R(t-h)-2m_R(t)
                 \le C_J\left[n^2h^2+(\log n/n)^2\right].
$$
选 $n\asymp \sqrt{\log(e/h)/h}$，充分小的 $h$ 符合限制，右侧为 $C_J h\log(e/h)$。令 $D(s,h)=m_R(s)-m_R(s-h)$。与[向左倍增](bend.md#向左倍增)同样迭代
$$
                  D(s,h)\le D(s,2h)/2+C_J h\log(e/h).
$$
直到 $2^k h$ 达到固定小尺度，总计 $O(\log(e/h))$ 项，每项至多 $C_J h\log(e/h)$。加余项的 $O(h)$ 即得 (1)。

## 质量趋零

设 $M=m_R(t+u)>0$。在这一温度以[实际相关长度](length.md#在一枚真实相关长度处留出均匀温带)为单位，令 $S=\max(R,\lceil R/M\rceil)$。当温热表取 $p'_s=p_R(R/s)^\alpha$ 于 $s\ge R$，故 $S/R\asymp_L M^{-1}$，新温差大小为 $u(S/R)^y$。存在 $c_L>0$，使 $0<u\le c_L M^y$ 时这两温度均在新单位的统一正隙内段，$m_R(t)\asymp_L M$。取 $c_L$ 充分小，在 (1) 换基温即得
$$
      0\le M^r-m_R(t)^r
          \le C_{L,r} M^r \,\frac{u}{M^y}
                       \log^2\!\left(\frac{e M^y}{u}\right).
$$
对 $0<r<y$，$x^{1-r/y}\log^2(e/x)$ 在 $0<x\le c_L$ 有界。对 $r=y$ 用 $M$ 的上界。若 $u>c_L M^y$，直接估计 $M^r$ 即可。这给 (2)。
