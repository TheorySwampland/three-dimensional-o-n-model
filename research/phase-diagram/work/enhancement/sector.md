# 圆周内再作一次正矩转负矩

研究推导，待复核。任意有限图上取圆周单位角，$c_i=|\cos\theta_i|$，$b_i=c_i^2$，$\sigma_i=\operatorname{sgn}(\cos\theta_i)$。允许非负有界的边、场和有界度，
$$
    \sum_{ij}(J_{ij}\cos\theta_i\cos\theta_j+
                         K_{ij}\sin\theta_i\sin\theta_j)
      +\sum_i((v_i+v)b_i+h_i\cos\theta_i).
$$
$h_i\ge0$，各 $v_i,v$ 在固定有界区间。以 $\nu_v$ 记 $b$ 的律。给定 $b$ 后，另按有界的非负键和场 $J'_{ij} c_i c_j,h_i' c_i$ 抽符号，读 $g(b)=c_x\langle\sigma_x\rangle'$ 或 $c_x c_y\langle\sigma_x\sigma_y\rangle'$，要求开方盒上非零。

## 结论

对 $v_0<v_2$ 有统一 $c>0$，当 $0<d\le c(v_2-v_0)$ 时
$$
             \boxed{\quad
                  \nu_{v_2}(g^{-d})\,\nu_{v_0}(g^d)\le1 .
                        \quad}                                      \tag{1}
$$
这里允许 $J,K$ 没有正下界。与[平面正负矩](negative.md)不同，不必另降第二轴的键。

给定 $b$ 后，两轴符号配分皆对数超模，第二轴用逐点反向变量 $1-b_i$。因此 $\nu_v$ 满足格条件，各点的条件律与 $\operatorname{Beta}(1/2,1/2)$ 一致可比。将图的场接至额外符号点就可以统一按零场的符号矩讨论。对 $g$ 的两条[单点估计 (2)](negative.md#对数的坐标代价)均成立。事实上用[冻结符号的单点凹性与倍数 (1)、(4)](../dilation/star.md#下降的强度)，有 $0\le b_i\partial_i g\le g$，且 $\partial_i g$ 关于 $b_i$ 的最大值至多为最小值的常数倍。场点的总度可以无界，该估计只在普通点改变星边。对两块对数配分之和 $A$，给定其它坐标，也有
$$
   0\le\partial_i\partial_j A(r,w)
               \le C\partial_i\partial_j A(t,w)
                         \quad(i\ne j,\ 0<r,t<1).
$$
对每块用同一估计中的混合导数，再将第二块同时反向。两块的混合项均非负。单点权无混合项。

现在对 $L=\log g,\ F=\operatorname{sgn}(z)g^z$ 复用[低端的幂测试](negative.md#低端的幂测试)。说明全部变化。令 $0<|z|\le z_0\le1/4$。$r=b_i\le1/4$ 时对数阈值核为 $O(\sqrt r(1+|\log r|))$。若 $g(1/3)$ 与 $g(1/2)$ 相对差有固定下界，小端的 $\partial_r F$ 现用 $C r^{-5/4}[F(1/2)-F(1/3)]$，由 $0\le r\partial_r\log g\le1$ 即得。与阈值核的乘积仍对 $dr$ 可积。相对差小时的不带负幂界不变。又由上面的混合导数式，在 $r<1/4$ 时令 $D=dP_{1/2}/dP_r$ 为其余表的两个条件密度比，则
$$
     D\ge c,\qquad
        \partial_j\log D\ge c\partial_j\partial_i A(r,w).
$$
故对配分导数的**全部**条件协方差都能以 $C[f(1/2)-f(r)]$ 控制，其中 $f(r)=P_r F$，不再留下第二块的协方差。这里 $k(r)dr$ 在低端受边缘密度的常数倍支配。高端 $r\ge1/4$ 的阈值核比较不变。遂有
$$
   \operatorname{Cov}_{\nu_v}(F,L)
                     \le C\sum_i\operatorname{Cov}_{\nu_v}(F,b_i).
$$
令 $v$ 代替 $q$，用[穿过零阶矩](negative.md#穿过零阶矩)的两段积分得到 (1)。如 $g$ 带常数倍，该倍数在 (1) 中相消。
