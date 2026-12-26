# 两端之间增强时的磁四点亏损

**有限图定理，研究推导待复核。** 取零场铁磁 XY，$z_i=e^{\mathrm i\theta_i}$，$X_i=\Re z_i$，$G_{ij}=E z_i\bar z_j$。对四枚可重合的标号令
$$
 \begin{aligned}
 W_{ab;cd}&=G_{ac}G_{bd}+G_{ad}G_{bc}-E z_a z_b\bar z_c\bar z_d ,\\
 D_{abcd}&=-\kappa(X_a,X_b,X_c,X_d)
          =\tfrac18(W_{ab;cd}+W_{ac;bd}+W_{ad;bc}).
 \end{aligned}
$$
由[双副本定向数 (3)](../../switch/identity.md#四个外腿)，各项皆非负。这里考虑 Ising [四阶亏损的单边响应](../../embedding/association/ursell-edge.md)的 XY 版本。四阶单调性足以把一列正磁窗的 $D=o(1)$ 传给删边后的同一批窗口，不必先比较任何零点。

取两张不交的任意有限图 $A,B$ 及其端点 $i\in A,\ j\in B$。中间网络 $C$ 只在 $i,j$ 与它们相接。四枚标号可任取自 $A\cup B$。给 $C$ 在 $i,j$ 间并联任意独立的无场铁磁网络，允许 $C$ 原来已有任意旁路。则
$$
       \boxed{\qquad \Delta W_{ab;cd}\ge0,\qquad
                       \Delta D_{abcd}\ge0. \qquad}                    \tag{1}
$$
这里 $\Delta$ 表示新值减旧值。还可先把中间网络分成若干串联段，在各段自己的两端分别施行上述增强。特别地，对任意森林上的任意四个位置及任意逐边削弱，$W,D$ 都不增。

## 两个精确门槛

在 $C$ 单独的自由态写 $g=E z_i\bar z_j,\ k=E z_i^2\bar z_j^2$。考虑任何使 $g$ 不减的中间网络替换。对任意外图和外标号有如下等价式，
$$
 \begin{aligned}
   \text{所有 } W \text{ 不减}
       &\quad\Longleftrightarrow\quad \Delta k\le 2\Delta(g^2),\\
   \text{所有 } D \text{ 不减}
       &\quad\Longleftrightarrow\quad \Delta k\le 4\Delta(g^2).
 \end{aligned}                                                        \tag{2}
$$
后一行的量词是逐四点的。正磁窗是其非负和。

事实上，给定 $i,j$ 的自旋，两侧各自转回以其端角为零的坐标以后，与中间网络及对侧独立。端角在两侧贡献的配分均为常数。同侧的中性词不变，跨侧二点为 $G^A_{ai}gG^B_{jb}$。若四个标号全在同侧，结论即得。三枚在 $A$ 而 $d\in B$ 时，每项 $W$ 都是把 $d$ 换成 $i$ 后的 $A$ 上相应量乘以 $gG^B_{jd}$，故不减。其余一三分布同理。

设 $a,b\in A$，$c,d\in B$，令
$$
  U=G^A_{ai}G^A_{bi}G^B_{cj}G^B_{dj},\qquad
  H=E_A[z_a z_b\bar z_i^2]\,E_B[z_c z_d\bar z_j^2] .
$$
由[避点矩阵 (2)](../../switch/background.md#同时对所有端点的矩阵不等式)的逐项比较，$0\le H\le U$。直接代入得
$$
 \begin{aligned}
    W_{ab;cd}&=2g^2U-kH,\qquad
    W_{ac;bd}=W_{ad;bc}=g^2U,\\
    8D_{abcd}&=4g^2U-kH .
 \end{aligned}                                                        \tag{3}
$$
取 $a=b=i,\ c=d=j$ 就有 $H=U=1$，故两个门槛也必要。

## 相对角的小方差

写 $c=\cos(\theta_i-\theta_j)$。因 $k=2E c^2-1$，(2) 第一行恰等价于 $\operatorname{Var} c$ 不增。$c$ 的分布对反正弦律的密度为正的非降函数 $F(c)$ 乘归一常数，见[相对转角的零点 (3)](../../lee/phase/angle.md#相对转角的零点)。网络里如有端点直边，其贡献是 $e^{Jc}$。

只用上述单调性就有
$$
                        E(c-g)^3\le0 .                                \tag{4}
$$
确实 $g\ge0$。写 $p$ 为对 Lebesgue 测度的密度，区间外补零。$0<t<1-g$ 时 $|g+t|\ge |g-t|$，所以 $p(g+t)-p(g-t)\ge0$，在 $1-g<t<1+g$ 时此差非正。于是
$$
 \int_0^{1+g} t[t^2-(1-g)^2]\,[p(g+t)-p(g-t)]\,dt\le0 .
$$
线性部分因中心化为零，余项即 (4)。

并联时乘入新网络的角权。先只乘一个 $1+r c$，$0\le r\le1$。均值增加 $r\operatorname{Var}(c)/(1+r g)$，且
$$
       \Delta\operatorname{Var} c
           =\frac{r}{1+r g} E(c-g)^3
                -\left(\frac{r\operatorname{Var} c}{1+r g}\right)^2
           \le0.                                                      \tag{5}
$$
新密度对反正弦律仍非降。由上述零点表示，独立角权除去正常数后是这类有限乘积在 $[-1,1]$ 上的一致极限，直边指数亦可这样逼近。有限次迭代再取极限就证得 (1) 的并联结论。由 (3) 此时还有 $8\Delta D_{abcd}\ge2 U\Delta(g^2)$，适用于二二分布。

## 串联

若中间网络分成若干串联段，则端角增量独立，$g=\prod g_l,\ k=\prod k_l$。各段 $0\le k_l\le g_l^2$ 仍由避点矩阵给出。逐段替换时，若改变第 $m$ 段，(2) 中常数 $C_0=2$ 或 $4$ 都可照用，
$$
       \Delta k=(\Delta k_m)\prod_{l\ne m}k_l
            \le C_0\Delta(g_m^2)\prod_{l\ne m}g_l^2
            = C_0\Delta(g^2).
$$
森林中把待改的单边当作中间网络，两端分别接任意树枝即可，不连通的其余分量可归入任一侧。

此论证允许中间网络任意复杂，但只处理指定的增强操作。若改动的是有旁路网络的一条任意内边，即使只看 $a=b=i,\ c=d=j$，也还需证明 (2) 的标量比较。一般图上的四点删边传递仍开。
