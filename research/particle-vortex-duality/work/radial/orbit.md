# 保持一对球面点的三参数运动与全自旋系数

**条件定理，研究推导待复核。** 采用[磁双腿初级](harmonic.md#先按初级分开)的 M 及有限维径向能带。$1/2<\Delta<1$。这里不要求真实流或应力。对每个可见初级取实单位向量族 $O^{d,l}(n)$，$\langle O^{d,l}(n),O^{d,l}(m)\rangle=P_l(n\cdot m)$，$n,m$ 为单位向量。令
$$
       V_q(n)=(2q)^{2\Delta}[A(qn,-qn)],\qquad
         \langle O^{d,l}(n), V_q(n)\rangle=c_{d,l}(2q)^d .
$$
$0<q<1$，$P_l$ 是 Legendre 多项式。$A$ 为反对称异色双腿，$l$ 为奇数且 $d\ge l+1$。

## 结论

对 $D_0\ge2$，
$$
            \boxed{\qquad
         \sum_{d\le D_0,l}4^d c_{d,l}^2 d\sqrt{d-l}
                             \le C D_0^{4\Delta}.
                         \qquad}                                   \tag{1}
$$
和[自旋一后裔估计](descendant.md)不同，本页固定磁对方向，使用保持极限两端的三维运动。仅保留每个初级的一枚向量会失去 $d\sqrt{d-l}$。当 $l$ 接近 $d$ 时，下面的角多项式估计是保留这个幂的关键。

## 局部酉作用

固定 $n$，在 $n^\perp$ 取正交基 $e_1,e_2$。使用[径向共形生成元](../../../ising-to-o-n/work/xy-cft/stress/radial.md#截能生成元)
$$
      X=P_n-K_n,\qquad Y(u)=\mathrm i(P_u+K_u),\qquad u\in n^\perp,
                      \quad P_a=a_iP_i,\quad K_a=a_iK_i .
$$
它们为反对称生成元，$X$ 与全部 $Y$ 对易，$[Y(e_1),Y(e_2)]=4M_{12}$，$M_{12}$ 为切平面的转动。只取固定小邻域内的
$$
                  U(s,u)=e^{sX}e^{Y(u)}.
$$
以下只需这些局部群等式。为说明定义，在每个有界能带的向量上，任意 $m$ 次生成元乘积的范数可估为 $C^m\prod_{j=1}^m(D_*+j+1)$ 乘原向量范数，其中 $D_*$ 为起始能带上界。故有与 $D_*$ 无关的共同解析半径。对局部乘积使用绝对收敛 Taylor 级数，反对称性保持内积，负参数给逆，延拓到全空间即为酉。有限维 Lie 代数的局部乘法可由这些收敛的生成元交换式验证。具体用收敛的局部 Campbell–Hausdorff 级数，在每个有界能带上按 Taylor 系数比较。因为 $Y(e_1),Y(e_2),M_{12}$ 线性张成闭代数，逆函数定理在原点给局部分解
$$
               e^{-Y(u)}e^{Y(v)}=e^{Y(w)}e^{\theta M_{12}},
                        \qquad |w|\asymp|u-v|.
                                                               \tag{2}
$$
固定充分小的 $u$，由 $v$ 到 $w$ 的 Jacobian 及其逆一致有界，因原点导数为恒等阵。$O^{d,l}(n)$ 在上述实转动下不变。

取 $q=e^{-1/D_0}$。对 $d\le D_0$，在固定小盒 $|s|,|u|<c_*$ 上有
$$
     |\langle U(s,u) O^{d,l}(n),V_q(n)\rangle|
                               \ge \tfrac12 |c_{d,l}|(2q)^d .
                                                               \tag{3}
$$
事实上把酉移到双腿，按球内生成元的微分规则把两位置 $\pm qn$ 推到 $x_+,x_-$。对 $Y$ 需用局部复参数。归一化的两腿除去磁二点因子，故与初级的配对是
$$
         c_{d,l}|x_+-x_-|^d
                          P_l\left(n\cdot\frac{x_+-x_-}{|x_+-x_-|}\right),
$$
其中长度用复双线性平方和的近实正支。$X,Y$ 的位置向量场在 $\pm n$ 均为零，故 $x_\pm=\pm q n+O(c_*(1-q))$。对小参数的固定邻域，式子是合法的解析延拓。确实最初可在依赖 $q$ 的邻域逐阶使用推前，再用初级端的共同解析半径和右端显式表达式延拓。即使两点的复像不再适合作原球内向量，这一标量配对仍合法。长度的相对变化为 $O(c_*(1-q))$，角多项式的自变量为 $1+O(c_*^2(1-q)^2)$。由
$$
            P_l(z)=\frac1\pi\int_0^\pi
                        (z+\sqrt{z^2-1}\cos\alpha)^l\,d\alpha
$$
知角因子与一之差为 $O(c_*)$，因为 $l\le d\le D_0$。长度的 $d$ 次幂也只付同样的相对误差，得 (3)。

## 同一初级的运动重叠

简写 $O=O^{d,l}(n)$，令 $s\ge0,t=|u|\ge0$。则
$$
    |\langle O,U(s,u)O\rangle|
          = [\cosh(s+t)\cosh(s-t)]^{-d}
                         P_l(\cosh\chi),
           \qquad \chi=\log\frac{\cosh(s+t)}{\cosh(s-t)} .
                                                               \tag{4}
$$
负 $s$ 仍用其绝对值。先用 $K_aO=0$ 和一方向的交换关系，
$$
      e^{-sX}O=(\cosh s)^{-2d}e^{-\tanh(s) P_n} O,
         \qquad e^{Y(u)}O=(\cosh t)^{-2d}
                         e^{\mathrm i\tanh(t)P_{u/t}}O .
$$
可对两式直接求导，使用
$K_a e^{bP_a}O=e^{bP_a}(2bd+b^2P_a)O$ 于单位方向 $a$。令 $a=\tanh s,b=\tanh t$。两个平移向量的内积由[反演后的二点](descendant.md#计算范数)给出，长度因子为 $(1-a^2 b^2)^{-d}$。方向矩阵为沿 $n$ 的反射与沿 $n+\mathrm i a b\,u/t$ 的反射之积，或两者的逆序。$n$ 与其像的复双线性点积为 $(1+a^2 b^2)/(1-a^2 b^2)$。在自旋 $l$ 上对 $O(n)$ 取配对正是该点积的 $P_l$，由角核的多项式延拓即可。合并两份 $\cosh$ 因子即得 (4)。

对上述小邻域，$\chi\asymp st$，且
$$
      P_l(\cosh\chi)\le C e^{l\chi}(1+l\chi)^{-1/2}.
$$
这是上节的积分公式，括号除以 $e^\chi$ 后至多 $e^{-c\chi\alpha^2}$。由 (4) 得
$$
        |\langle O,U(s,u) O\rangle|
         \le C (1+l st)^{-1/2}
               e^{-c(d-l)(s+t)^2-c d(s-t)^2}.                      \tag{5}
$$

## 作用在三维参数盒上

任一固定 $(s,u)$，对 $|\langle U(s,u)O,U(s',u')O\rangle|$ 在小盒内积分。由 (2)，用 $|s'-s|, |w|$ 换作 (5) 的 $s,t$，体元至多 $C t\,ds\,dt$。积分至多
$$
                         C d^{-1}(d-l)^{-1/2}.                      \tag{6}
$$
当 $l\le d/2$，三维高斯积分至多 $C d^{-3/2}$。否则在 $|s-t|>t/2$ 时仍有同一高斯界，其余区域 $t/\sqrt{1+lst}\le C/\sqrt d$，再按 $s+t,s-t$ 各取一个高斯积分即得。

由 Schur 不等式，向量 $v$ 到小盒函数 $\langle U(s,u)O,v\rangle$ 的算子范数平方至多 (6)。取 $v$ 为 $V_q(n)$ 在此初级块的投影。全部 $U(s,u)O$ 在该块内，故 (3) 给
$$
       4^d c_{d,l}^2 d\sqrt{d-l}
                      \le C\|P_{d,l}V_q(n)\|^2
                                   \qquad(d\le D_0).
$$
其中 $q^{2d}\ge e^{-2}$。对各块相加，右侧至多 $C\|V_q(n)\|^2\le C D_0^{4\Delta}$，最后一步为逐色 Wick 的两条跨端腿。证得 (1)。
