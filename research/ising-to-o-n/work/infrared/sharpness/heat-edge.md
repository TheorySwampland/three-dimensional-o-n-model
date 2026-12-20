# 三分量非均匀单环的真键与有符号四阶矩阵

取 $S^2$ 上零场单位自旋，有限单环，边强任意非负。固定环上一条真键 $pq$，记 $C_{ij}=\sigma_i\cdot\sigma_j$，$G_{ij}=\mathbb E C_{ij}$。对任意实列 $w$ 有
$$
       \boxed{\quad
          \operatorname{Cov}\big(C_{pq},|S_w|^2\big)
                       \le\frac23 G_{pw}G_{qw},
         \qquad S_w=\sum_i w_i\sigma_i .
        \quad}                                                       \tag{1}
$$
特别地，由[二阶主子式](../../dimer-hit/direct.md#结论)，对环上任意另一对点 $i,j$，
$$
   \frac{(\sqrt{G_{ip}G_{jq}}-\sqrt{G_{iq}G_{jp}})^2}{3}
       \le\operatorname{Cov}(C_{pq},C_{ij})\le
   \frac{(\sqrt{G_{ip}G_{jq}}+\sqrt{G_{iq}G_{jp}})^2}{3}.
$$
以下只用单环。测量点对 $pq$ 必须是环上的一个边位置。证明没有把两条弧都含内点的虚键视为真键。

## 方差与一个标量条件

采用[热核插入](heat-seam.md)的记号。先假设各边强度严格正，$J$ 表示 $pq$ 这条边的全部强度，删去它后为固定路径。钉住 $p$，令 $m$ 为纵向均值，$g=m_q$，
$$
 K=G-mm^\mathsf T,\quad A=-K',\quad
 H=m',\quad T_i=\mathbb E Y_q Y_i,\quad
 R=2(T-H),\quad D=J(g-J T_q),
$$
$Y$ 为任一横向，撇号对 $J$ 求导。由[单环热核导数 (8)](discrete-loop.md#一条矩阵值谱的行和)以及[热缝式 (2)–(5)](heat-seam.md)，
$$
 \begin{aligned}
    &A\succeq0,\qquad
       A'+(2/J+2g)A\succeq2HH^\mathsf T+4TT^\mathsf T,\\
    &D'\ge0,\qquad
      \big[w^\mathsf T(R+\tfrac J3(R'-2Ae_q))\big]^2
                                     \le 2D'\,w^\mathsf T A w .
 \end{aligned}                                                       \tag{2}
$$
使用后一式时只在路径的 $p$ 端加一条辅助边，仍然是给单环用热缝式。

先假设下列标量条件，它将在后面证明：
$$
           4+\frac{Jg'}g>\sqrt{\frac{12D'}g}+4J\sqrt{\frac{g'}3}.
                                                                         \tag{3}
$$
由[单场 Schur 比较](variance-turn.md#只用一个场增量)，(1) 只需
$$
                     w^\mathsf T A w\ge (w^\mathsf T R)^2/(6g).
                                                                         \tag{4}
$$
固定 $w$，置 $a=w^\mathsf T A w,\ r=w^\mathsf T R$。若 $a$ 恒零，则由第一行知 $w^\mathsf T H=w^\mathsf T T=0$，故 $r=0$。否则 $a$ 在 $J>0$ 处严格正。确实它乘以正的积分因子 $J^2 Z(J)^2$ 后不减，若在正点取零则在小区间上恒零，与实解析性矛盾。由 $e_q^\mathsf T A e_q=2gg'$，
$$
 \begin{aligned}
      a'&\ge -(2/J+2g)a+r^2/3,\\
      |r+(J/3)r'|&\le\sqrt{2D'a}+\tfrac{2J}3\sqrt{2gg'a}.
 \end{aligned}                                                       \tag{5}
$$
第一式用 $2h^2+4t^2\ge4(t-h)^2/3$。

路径连通给 $g(0)>0$，且 $D'(0)=g(0)$。当 $J\downarrow0$，若 $r$ 不恒零，设它的起始阶数为 $k\ge0$，则
$|r+(J/3)r'|/|r|\to1+k/3$。所以 (5) 给出
$$
                \limsup_{J\downarrow0}\frac{r^2}{6 g a}
                            \le\frac1{3(1+k/3)^2}<1 .
$$
若 $r^2/(6ga)$ 首次达到一，则此处对数导数非负。但 (5) 给出
$$
 \begin{aligned}
 J\left(2\frac{r'}r-\frac{g'}g-\frac{a'}a\right)
     &\le -4-\frac{J g'}g+
                     \sqrt{\frac{12D'}g}+4J\sqrt{\frac{g'}3}<0 .
 \end{aligned}
$$
这里正是 $r^2=6ga$ 使 $a'$ 下界中不带 $1/J$ 的两项相消。证明了 (4)，也就得到 (1)。任意边权取零可用正边权逼近。

## 单点矩

为证 (3)，令 $X=C_{pq}$，$s^2=g'=\operatorname{Var}X$。此时 $X$ 的密度在 $[-1,1]$ 上正比于 $e^{JX}k(X)$，$k$ 是删边后的路径角核。由[两端核的对数凹性](../../longitudinal-zero/terminal.md)，$k$ 不减且对数凹。故 $g\ge\coth J-1/J$。再有 $g''\le0$。事实上写归一化密度为 $f$，在区间外置零。差 $f(g+t)-f(g-t)$ 在 $0<t<1-g$ 非负，之后非正。其乘 $t$ 后积分为零，故乘 $t^3$ 后积分非正，这就是三阶中心矩的符号。

取唯一的 $b>0$ 满足 $g=\coth b-1/b$，则 $b\ge J$。由[同均值的指数倾斜比较](../../dimer-hit/cubic/angle.md#球谐估计)，
$$
              s^2\le s_b^2=\frac1{b^2}-\frac1{\sinh^2 b}
                         \le \frac{1-g^2}3 .
$$
末步用单点模型纵向方差至多横向方差，即 $s_b^2\le g/b$，并代入 $1-g^2=s_b^2+2g/b$。前一不等式只需
$b\sinh b\cosh b+b^2\ge2\sinh^2 b$，移项并按 $b$ 展开，四次及以下为零，其余系数非负。

记
$$
           x=Js,\quad u=s/g,\quad C=(1-g^2-2s^2)/(gs).
$$
于是 $0<x<1,\ C\ge u$。由 $T_q=(1-g^2-g')/2$ 和 $g''\le0$，
$$
      D'/g=1+x^2-Cx+J^2 g''/(2g)\le1+x^2-Cx .                       \tag{6}
$$
若 $C\ge2$，右边至多 $(1-x)^2$，立即有 (3)。否则 $u<2$，函数
$$
              1+x^2-Cx-(4+xu-4x/\sqrt3)^2/12
$$
在 $[0,1]$ 凸，且在零处严格负。故只须验证
$$
                   C+(1.69+u)^2/12>2 ,                              \tag{7}
$$
因为 $4-4/\sqrt3>1.69$，且待平方的量严格正。

## 标量余量

在固定 $g$ 时，把 $s$ 增大到 $s_b$。此时 $u$ 增大，
$C=(1-g^2)/(g^2 u)-2u$ 递减，且始终 $u\le C<2$。故 (7) 左端递减，只须在 $s=s_b$ 证明。置
$$
          v=b s_b=\sqrt{1-b^2/\sinh^2 b},\qquad
          u=\frac v{b\coth b-1},\qquad C=2/v-u .
$$
当 $b\le7/4$，由 $\sinh(7/4)<14/5$ 及 $v$ 递增，$v<25/32$。又 $u\le1/v\le C<2$。函数 $-u+(1.69+u)^2/12$ 在 $[0,2]$ 递减，于是 (7) 左端至少
$$
                 1/v+(1.69+1/v)^2/12>2 .
$$
当 $b\ge4$，$u\le1/3$，故该左端至少 $2-1/3+(1.69+1/3)^2/12>2$。

对中间区间取 $y=4b^2e^{-2b}$，它在该区间递减。因 $v^2\le1-y$，
$$
    24(1/v-1)\ge12 y+9y^2,\qquad u\le (1-y/2)/(b-1).
$$
(7) 只需 $12y+9y^2+(1.69+u)^2-12u>0$。以下在九十个长度为 $1/40$ 的区间分别用右端点估计 $y$ 的下界，再用此界及左端点估计 $u$ 的上界。指数级数从第 33 项起以首项的两倍作上界，因为自变量至多八。所用 $u$ 上界仍在 $[0,2]$，可代入这个关于 $u$ 递减的表达式。下面是 Python 标准库的有理数计算，也核对第一个区间所用的双曲正弦上界。

```python
from fractions import Fraction as F
def upperexp(x):
    y = z = F(1)
    for k in range(1,33):
        y = y*x/k
        z += y
    return z + 2*y*x/33

assert upperexp(F(7,4)) - 1/upperexp(F(7,4)) < F(28,5)
for i in range(70,160):
    b = F(i+1,40)
    y = 4*b*b/upperexp(2*b)
    u = (1-y/2)/(F(i,40)-1)
    assert 0 < u < 2
    assert 12*y+9*y*y+(F(169,100)+u)**2-12*u > F(3,50)
```

至此 (3) 成立。这个证明中，标量步骤用到了三分量时的均匀单点投影先验，首次穿越步骤也用到了 $d=2$ 的系数。任意有限强度的更高分量版本尚未由此证明。
