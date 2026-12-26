# 用一只空盒的条件亲和度检验补盘

**条件推导，待复核。** 采用[缺盘真面](puncture.md)的前提。以下检验只改动一对互为镜像的普通立方盒，不用任一未识别插入作测试。它是否成立仍待证明。

固定 $h>0$，全格自由律为 $p$，真整面为 $\Pi$，以第三坐标为时间。令 $F$ 为以 $(0,0,[hn])$ 为心、半径 $rn$ 的格盒的穿界边，$0<r<h/16$，$F'$ 为它关于 $\Pi$ 的镜像。令 $p_+$ 为删去 $F$ 后的自由律，$q$ 为删去 $F\cup F'$ 后的自由律。用归一删边因子 $b_F$ 记
$$
     W=E_p[b_F\mid\Pi],\qquad
          C_F=E_p[b_F b_{F'}]=E_p W^2,\qquad
          dp_+^\Pi=Wdp^\Pi,\qquad
          dq^\Pi=C_F^{-1}W^2dp^\Pi .                                \tag{1}
$$
这是整层 Markov 性和反射给出的等式。$1\le C_F\le C$，常数可对所给范围的 $r$ 一致。

取面内固定中心 $z$，以 $D$ 表漏掉半径 $\rho n$ 圆盘的平面，$U=\Pi\setminus D$，$0<\rho\le1$。给定 $D$，记
$$
         k(D)=\int\sqrt{dp(U\mid D)\,dq(U\mid D)},\qquad
           L_{r,\rho}=E_q[1-k(D)^2] .
$$
$\rho$ 下标中省略 $z$ 和 $n$。有
$$
   C_F L_{r,\rho} =
         E_p\left(W-E_p[W\mid D]\right)^2
     =C_F-\int \left(\frac{dp_+^D}{dp^D}\right)^2 dp^D .             \tag{2}
$$
事实上 $k(D)=E_p[W\mid D]/\sqrt{E_p[W^2\mid D]}$，各有限格距的分母正。

## 一项足够的条件

设 $A_n$ 是[磁不可见](../stress/tower.md#总通量与磁场不可见部分)的点插入，置于 $F$ 的盒心。令 $m_s(A_n)$ 仍表以该点为心的自由盒预测。假设 $s=\lfloor rn/8\rfloor$ 所用的 $m_s$ 上极限为 $M_r<\infty$。对每个固定的 $\rho>0$，均有
$$
 \boxed{\qquad
    \limsup_n\|E_p[A_n\mid\Pi]\|_2^2
          \le C M_r^2\limsup_n L_{r,\rho}. \qquad}                   \tag{3}
$$
常数与 $r,\rho$ 无关。因此，只须有一组固定 $h,r,z$ 满足
$$
      \boxed{\qquad
         \lim_{\rho\downarrow0}\limsup_n L_{r,\rho}=0 .\qquad}        \tag{4}
$$
则所有有限次数的磁不可见插入都为零。例如可用于去掉[应力慢变问题的全部不可见余项](primary.md)。这里 $r$ 可预先固定，不随 $\rho$ 缩小。实际上检验中的 $D$ 也可以改为一只半径 $Rn$ 的面圆盘，随后送 $R\to\infty$，即漏读整个远处。

证明 (3)。令 $P_s$ 为 $A_n$ 在自身 $s$ 壳上的全格预测，$a=E_p[A_n\mid\Pi]$，$b=E_p[|P_s|\mid\Pi]$。由[两切比较 (3)](puncture.md#对条件均值取平方)，
$$
                  |a|\le b\le C m_s(A_n) W .
$$
小格取整可在 $s$ 的选择上作有界调整，保持 $F$ 的半径不动。确实 (1) 的 $C_F$ 有共同上界，$\|a\|_2$ 正是反射范数。$M_r$ 可按本文的 $r$ 取值，因为足够小半径的预测界能传至所有较大固定半径。由[真空预测消失](../stress/vacuum.md)有 $E_p b\to0$，且按[缺盘比较](puncture.md)的同一证明，$\|E_p[b\mid D]\|_2\to0$，这里先以任一更小的 $s'=\lfloor r'n\rfloor<s$ 代替 $s$，使该处估计所需的镜像双孔可移入小盘。由塔式，$b\le E_p[|P_{s'}|\mid\Pi]$。只在这一消失步骤用 $s'$，前述针对 $W$ 的常数不变。于是
$$
 \begin{aligned}
     \|b\|_2^2
         &\le C m_s(A_n) E_p[b W]\\
         &\le C m_s(A_n)
            \left(\|E_p[b\mid D]\|_2\sqrt{C_F}
                            +\|b\|_2\sqrt{C_F L_{r,\rho}}\right).
 \end{aligned}
$$
送 $n$ 得 (3)。这里先把 $A_n$ 在小壳上取绝对预测，再使用非负式，因此只须估计普通删边产生的 $W$，无须另估有号局部读数在缺盘后的协方差。

## 固定孔的另一个检验

对固定 $h,r$ 也可直接要求
$$
       \lim_{K\to\infty}\limsup_n E_q\mathbf 1_{\{W>K\}}=0 .         \tag{5}
$$
按 (1)，这恰是 $W^2$ 在 $p$ 下的一致可积性，等价于 $q^\Pi$ 对 $p^\Pi$ 的一致绝对连续。于是由 $b\le C m_s W$、$E_p b\to0$ 得 $\|a\|_2\to0$，无需 (4)。

对任意一只固定物理大小的盘 $D$，要求 (5) 还等价于只对 $U=\Pi\setminus D$ 的条件密度要求
$$
        \lim_{K\to\infty}\limsup_n
        q\left\{\frac{dq(U\mid D)}{dp(U\mid D)}>K\right\}=0 .          \tag{6}
$$
事实上乘上 $R_D=dq^D/dp^D$ 就是完整密度。(5) 蕴含 (6)，因为 $q(R_D<\epsilon)\le\epsilon$。反过来，按[小盘外的双孔比较](puncture.md#小盘外的反射双孔比较)，对紧支面盘 $D$ 有 $q^D$ 相对 $p^D$ 一致绝对连续。此处可将双孔一起在切向移到离 $D$ 足够远的地方，故不须预定 $r$ 的额外小量条件。于是 $R_D$ 在 $q$ 下紧，代回即得 (5)。漏读一只盘时，若漏盘半径大到允许双孔都移到盘内并有[内洞比较](../stress/outside.md)的隔离倍数，同样等价。
