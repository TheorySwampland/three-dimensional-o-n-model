# 二次谐波沿树形拼接的四点符号

设整数 $N\ge2$，$k=\lfloor N/2\rfloor$。在单位球面 $S^{N-1}$ 上取
$$
 Z(s)=c\sum_{\ell=1}^k(s^{2\ell-1}+\mathrm i s^{2\ell})^2,
                      \qquad \int |Z|^2=1,
$$
其中 $c$ 为正常数。考虑有限零场铁磁球面图。记 $Z_a=Z(s_a)$，$G_{ab}=\langle Z_a\bar Z_b\rangle$。

假定四个指定点 $a,b,c,d$ 在一张树上，每条树边允许替换成任意两端铁磁图，不同替换图只共用原有公共端点。四个指定点仍在原树顶点上。则对任意实数 $p,q$，
$$
     \boxed{\qquad
       \langle Z_a Z_c (p\bar Z_b+q\bar Z_d)^2\rangle
         \le 2(pG_{ab}+qG_{ad})(pG_{cb}+qG_{cd}).
        \qquad}                                                      \tag{1}
$$
各读数均实，由所有偶数坐标共同反号即知。可有点重合。此处只验[一般图四点判据](quadrupole.md)中的一种分离情形。

## 单点分解

记 $H_2,H_4$ 为 $|Z|^2$ 的二、四次球谐投影，$C_j=\|H_j\|_2^2$，则
$$
     |Z|^2=1+H_2+H_4,\qquad
     \mu=\int |Z|^4=1+C_2+C_4 .
$$
有
$$
             C_4\le\frac{N-2}{N+6},\qquad C_2\le2-\mu.              \tag{2}
$$
确实偶数 $N$ 时，由各平面独立旋转及各平面对换的不变性，二次投影只能来自总长度平方，故 $C_2=0$。由[单点球面律](quadrupole.md#二次多项式的选择)得 $\mu=2(N+2)/(N+6)$。

奇数 $N$ 时，用 $B=\sum_{i=1}^{2k}(s^i)^2$，同一对称性给 $H_2$ 为 $B-\mathbb E B$ 的倍数。由 $B\sim{\rm Beta}(k,1/2)$，
$$
 \begin{aligned}
   &\mu=\frac{2(N+3)N(N+2)}{(N-1)(N+4)(N+6)},\\
   &C_2=\frac{(\mathbb E[B|Z|^2]-\mathbb E B)^2}{\operatorname{Var} B}
       =\frac{8(N+2)}{(N-1)(N+4)^2},\\
   &C_4=\frac{N-2}{N+6}
                  -\frac{16(N+2)}{(N-1)(N+4)^2(N+6)} .
 \end{aligned}
$$
第二式用了 $\mathbb E[B|Z|^2]=(N+3)/(N+4)$。代入已给出 (2)，后一不等式只须用 $C_2\le4/(N+6)$，由 $N\ge3$ 成立。另有 $Z^2$ 本身为纯四次球谐，因为写成各复坐标的全纯齐次式。

## 两端传递

任意两端图对应归一化条件核，记二次、四次球谐的本征值为 $\tau,\nu$。有
$0\le\tau\le1,\ 0\le\nu\le\tau^2$，由[球谐次序](../longitudinal-zero/terminal.md#任意两端图的角核与球谐次序)即知。下文所需的比较为
$$
          |\tau^2-C_2\tau-C_4\nu|\le(2-\mu)\tau .                    \tag{3}
$$
下界直接由 $\nu\le\tau^2$ 及 (2) 给出。上界等价于 $C_4(\tau-\nu)\le\tau(1-\tau)$，所以 $\tau\le1-C_4$ 时已成立。

在其余范围，记两端自旋内积为 $x$，$P_2=(Nx^2-1)/(N-1)$。四次带状球谐为
$$
 \begin{aligned}
    P_4&=\frac{(N+2)(N+4)x^4-6(N+2)x^2+3}{(N-1)(N+1)}\\
       &=P_2^2-\frac4N P_2(1-P_2)
                   -\frac{2(N+4)}{N^2(N+1)}(1-P_2)^2 .
 \end{aligned}
$$
这是 $P_2$ 的凸二次式。由 Jensen，
$$
 C_4(\tau-\nu)
 \le C_4\left(1+\frac4N+
           \frac{2(N+4)}{N^2(N+1)}\frac{1-\tau}{\tau}\right)\tau(1-\tau).
$$
这里 $(1-\tau)/\tau\le C_4/(1-C_4)\le (N-2)/8$。括号不大于 $1+5/N$，与 (2) 合用即得 (3)。

## 四端分离

删掉与四个点无关的枝条，穿过度二点时合并相邻的两端图。于是只剩一条中段及左右各两条端支，允许任一段长度为零，此时它的两种本征值都是一。四条端支接 $a,b,c,d$，本征值分别写为 $\tau_u,\nu_u$，中段用 $\tau,\nu$。给定两个分叉点的自旋，四端条件独立。沿第 $u$ 条端支，$Z_u$ 的条件均值是分叉点相应值的 $\tau_u$ 倍，$Z_u^2$ 是相应平方的 $\nu_u$ 倍。

写 $D_{rs}=G_{ar}G_{cs}+G_{as}G_{cr}-\langle Z_aZ_c\bar Z_r\bar Z_s\rangle$，$r,s\in\{b,d\}$。只需检验 $D\succeq0$。

* 若分支为 $ab|cd$，则
  $$
   \begin{aligned}
     D_{bb}&=\tau_a\tau_c\tau(2\tau_b^2-\mu\nu_b),\\
     D_{dd}&=\tau_a\tau_c\tau(2\tau_d^2-\mu\nu_d),\\
     D_{bd}&=\tau_a\tau_b\tau_c\tau_d(\tau^2-C_2\tau-C_4\nu).
   \end{aligned}
  $$
  确实，非对角的四点项在中段两头分别留下 $|Z|^2$，相乘期望为 $1+C_2\tau+C_4\nu$。两个对角项的四点部分各只需中段传二次谐波。用 $\nu_u\le\tau_u^2$ 及 (3) 得半正定。分支为 $ad|bc$ 时交换 $b,d$ 即可。
* 若分支为 $ac|bd$，中段传递 $Z^2$。此时
  $$
     D_{bb}=\tau_a\tau_c(2\tau^2\tau_b^2-\mu\nu\nu_b),\qquad
     D_{bd}=\tau_a\tau_b\tau_c\tau_d(2\tau^2-\mu\nu),
  $$
  $D_{dd}$ 交换 $b,d$。因 $2\tau^2-\mu\nu\ge0$ 且 $\nu_u\le\tau_u^2$，仍得半正定。

这证明 (1)。这里四点形状上的分离是实质假设，尚未处理任意循环连接的四个端口。
