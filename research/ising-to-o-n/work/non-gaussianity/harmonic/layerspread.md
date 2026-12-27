# 双臂小集矩可以保留接近磁盒和的幂

**研究推导，待复核。** 沿用[横场局部矩](fieldclock.md#全部实参数共用的高矩界)的三分量或四分量假设，包括 W、$3/2<\rho<2$ 的宽二荷纪录、严格向外幂以及有效图 $q$。包括 $t=0$。各测度未归一。$\ell(E)=|E|/s^3$，$A_E$ 始终是无场直连桥的一次积分。只需加强同号树上与标记有关的自由平均数。

## 任意集合与任意层

固定
$$
                 0<\xi<\frac{3-\rho}{3},\qquad
                 0<\nu<\tfrac12.
$$
对 $E\subset D$ 及宽 $\sigma s$ 的第一坐标层 $J$，若 $E\subset J$，记
$$
             \Delta(E)=\min\{\ell(E)^\xi,(\sigma+s^{-1})^\nu\} .
$$
无层限制时第二项略去。对充分大奇数 $k$，
$$
 \boxed{\qquad
       \int L_E^k\,d\mu_t+\int H_E^k\,d\Pi_t
                     \lesssim_{k,\xi,\nu}
                  \Delta(E)^k(M+A_E) .\qquad}                      \tag{1}
$$
$M$ 为无场真实双臂质量，$H_E=L_E^1+L_E^2$。两臂可以再分别限制。对任意固定 $p\ge1$ 可取 $k>p$，两个推论是
$$
 \begin{aligned}
    \int H_E^p\,d\Pi_t
         &\lesssim M^{1-p/k}(M+A_E)^{p/k}\Delta(E)^p ,\\
    \int L_E^p\,d\mu_t
         &\lesssim A_E^{(k-p)/(k-1)}
                     (M+A_E)^{(p-1)/(k-1)}\Delta(E)^{k(p-1)/(k-1)} .
 \end{aligned}                                                       \tag{2}
$$
在 (1)–(2) 中可在已知 $q$、两端与实场后再选集合，不能再依赖本次抽出的两条路径。

确实在[分散部分 (5)](companions.md#两根共同交换及分格)中，$r=s/d$。所有实际标记限制在 $E$ 内，按[只给局部付费](fieldclock.md#全部实参数共用的高矩界)用 $Z_E\lesssim M+A_E$。至多四处固定的同号真点之外，首表至多 $k$ 条真点边，故[自由根数 (2)](graft.md#同号根与层折扣)至少
$$
                          k-4-\lceil k/2\rceil.
$$
因而该层全部格胞的分散项合计至多
$$
   C_{k,J_0}\, r^{39-k(3-\rho)}(M+A_E)
     \min(1,r^3\ell(E),r(\sigma+s^{-1}))^{k-4-\lceil k/2\rceil}.
$$
其中 $J_0$ 是分格公比，在 $k$ 以后确定。横场版先按角表降至无场，用的仍是这个分散项。取 $k$ 大到上述指数至少是 $k\max(\xi,\nu)$，且
$k(3-\rho-\max(3\xi,\nu))>43$，则此项至多 $C_{k,J_0} r^{-4}(M+A_E)\Delta(E)^k$。非分散部分选 $J_0$ 大到传至该档只需多付 $C r$。底档用 $s^3 b_s\gtrsim s^{3-\rho}$，累计至多
$C_{k,J_0} s^{1-(k-1)(3-\rho)}(M+A_E)$，空集外有 $\Delta(E)\gtrsim s^{-\max(3\xi,\nu)}$。合并得 (1)。由实场的零次、一次费用插值得 (2)。

## 任意一根弱腿的两种密度

取 $V_q(U,F)=1$，第二根腿取 $P=F$。定义
$$
          h_i=\frac{V_q(U,i)}{\sqrt{g_s}},\qquad
             \beta_i=\frac{\langle z_U z_F\bar z_i^2\rangle_q}{b_s}.
$$
对任意集合有
$$
       \int_E(h_i+\beta_i)d\ell(i)\lesssim\Delta(E),\qquad
                \|h\|_{L^p(d\ell)}+\|\beta\|_{L^p(d\ell)}
                                  \lesssim_p 1\quad(1\le p<3/\rho).
                                                                    \tag{3}
$$
这是[小集比较](../frame/adjacent.md#结论)中指数的一个明确版本。$M\lesssim A_D\lesssim1$ 由[直连定价](companions.md#单位及结论)和[弱端时间矩](../frame/stay.md#结论)。故直接以无场 (1) 对 $\mu^q_{U,F}$ 用 Hölder 即得 $\int_E\beta_i\,d\ell\lesssim\Delta(E)$。又逐点 $h_i\lesssim\beta_i$，由所引小集比较第二行。取超水平集，先取 $\xi$ 充分接近 $(3-\rho)/3$ 再积分尾部，得到 (3) 的范数界。任意 $0\le f\le C F$ 的一访密度同样有此上界。

以 $\omega_{ij}=s^{-1}(1+|i-j|_\infty)$，对 $0\le a<3-\rho$ 还得到
$$
      \sup_i\int_{\omega_{ij}\le u}
                    \omega_{ij}^{-a}(h_j+\beta_j)\,d\ell(j)
                            \lesssim_\xi u^{3\xi-a},
            \qquad 0<u\le1,\quad a<3\xi.
$$
确实每座半径 $r$ 的格胞体积分数至多 $C r^3$，沿二进壳求和即可。特别 $a=1$ 可用。对有总质量的 $\Pi_t$ 测度也可用固定阶 Minkowski 在 (2) 首式逐壳求和；若 $A_D\lesssim M$，则两臂时间的同一势在 $\Pi_t/M$ 下有任意固定阶矩，并有上式的同一小半径幂。
