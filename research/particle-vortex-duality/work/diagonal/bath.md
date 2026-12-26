# 带小振幅余项的块条件比较

**研究推导，待复核。** 这里的用途是在固定有限层数时比较两份背景下的实际积分。两份背景在很远处可以完全不同，包括整数周期。证明不在两个背景之间作连续插值。

## 引理

三维格环面上的一部分站点有活动变量。各站的域为固定有限个闭圆盘或区间之积，直径至多 $P\ge1$，实维数有固定上界。可把任意一批站固定为允许的数值。记 $d$ 为最大范数距离，$\Delta_x$ 为只改一站时的差，$\operatorname{osc}_x$ 取这种差的绝对值上确界。实际作用 $V=V_0+R$ 满足
$$
 \begin{aligned}
    &D^2 V_0\ge m I,\qquad
       \|(D^2V_0)_{xy}\|\le C e^{-c d(x,y)}
                                            \quad(x\ne y),\\
    &\operatorname{osc}_x R\le\delta,\qquad
       |\Delta_x\Delta_y R|\le\delta e^{-c d(x,y)}
                                            \quad(x\ne y).
 \end{aligned}                                                       \tag{1}
$$
$m,c,C>0$ 固定。对充分小的 $c_*>0$，若
$$
               \delta\le c_*(1+\log(2+P))^{-100},
$$
则在所有充分大环面，对任意另一实作用 $V'$ 和同一乘积域上的两份归一 Gibbs 律 $Q,Q'$，有
$$
 \boxed{\quad
   |\mathbb E_Q F-\mathbb E_{Q'}F|
       \le C_1\max_x
                   e^{a d(x,o)}\operatorname{osc}_x F
              \sum_z e^{-a d(z,o)}\operatorname{osc}_z(V-V').
      \quad}                                                        \tag{2}
$$
$o$ 为任意给定中心。$C_1<\infty,\ a>0$ 可依赖 (1) 和 $P$，与体积、活动站点几何及额外钉住的站点无关。只取有界读数和有正有限积分的连续作用即够。对于 $\delta=0$，可让 $m,c,C$ 随一个预先固定的尺度改变。这里无需 $R$ 的导数界。

## 强凸条件律在远处的总变差

考虑任意子集 $Q_0$ 的条件积分，暂时只用 $V_0$。在其外仅改变 $x$，$x$ 为原活动坐标。若 $A\subset Q_0$ 距 $x$ 至少 $r$，则前后在 $A$ 上的边缘总变差至多
$$
                     C' P^2 e^{-c' r}.                              \tag{3}
$$
理由是在 $Q_0\setminus A$ 内积分，记固定 $A$ 后的负对数为 $W$。对 $y\in A$，
$$
        \partial_y\partial_x W
         =\mathbb E\,\partial_y\partial_x V_0
                   -\operatorname{Cov}(\partial_y V_0,\partial_x V_0).
$$
按[任意子域内的指数协方差界](kernel.md#统一凸性与局部协方差)，右侧至多 $C'e^{-c'd(x,y)}$。协方差中的梯度只对被积分坐标求导，故 (1) 的异站界已足够。该协方差证明在任意半径和中心的圆盘与区间直积相同，常数只用强凸性、异站尾和站点维数。于是对 $x$ 的改变，负对数差在 $A$ 上的振幅至多
$C'P^2\sum_{y\in A}e^{-c'd(x,y)}$，缩小速率得 (3)。这里用到势差振幅控制归一密度的总变差，振幅大时用一的平凡界。

## 一步更新

取
$$
   r=\lceil C_0(1+\log(2+P))\rceil,\qquad L=(r+1)^6,\qquad
   w_x=e^{-a d(x,o)} .
$$
$C_0$ 足够大，$a$ 再取充分小使 $a L\le1$ 且 $a<c'/4$。取环面边长大于 $10L$。在所有站点 $y$ 中均匀选一中心，将 $Q_y=B_L(y)$ 内所有未钉的活动坐标按真实条件律重抽。空更新允许。记转移算子为 $P_V$，总站数为 $V_{\rm lat}$，$J=(2L+1)^3$。

两初态只在未钉的站 $x$ 有差。$x\in Q_y$ 时可完全重合，按权 $w_x$ 计去掉这个差。否则原差保留，估计新增差的加权数目。

* 若 $L<d(x,y)\le L+r$，在 $Q_y\setminus B_r(x)$ 的联合边缘上用最大耦合。由 (3) 及去掉 $R$ 时至多 $J\delta$ 的块内振幅，失配概率至多 $C'(P^2 e^{-c'r}+J\delta)$。近处站点即使全失配也只有 $O(r^3)$ 个。各站权至多 $e^{a(2L+r)}w_x$。故这些中心的总期望新增代价至多
  $$
       C w_x L^2 r\left(r^3+J(P^2 e^{-c'r}+J\delta)\right).
  $$
* 若 $d(x,y)>L+r$，对整组 $Q_y$ 作最大耦合。$V_0$ 用 (3)，$R$ 直接用 $\Delta_x\Delta_z R$ 对 $z\in Q_y$ 求和。令 $k=d(x,y)-L$，失配概率至多 $C'(P^2+\delta)e^{-c'' k}$，可让 $a<c''/4$。这些中心总期望代价至多
  $$
       C w_x J(P^2+\delta)
                  \sum_{k>r}(L+k)^2 e^{a(2L+k)-c'' k}.
  $$

先选 $C_0$ 大，再选 $c_*$ 小，两项之和至多 $Jw_x/2$。第一项的近处比例是 $O(r^4/L)$，$\delta$ 所需的小量只含 $r$ 的固定幂。用
$\|F\|_w=\max_x(\operatorname{osc}_x F/w_x)$，
按给定两份结果不相同的坐标逐站估差，得到
$$
                     \|P_V F\|_w
                     \le(1-J/(2V_{\rm lat}))\|F\|_w.               \tag{4}
$$

## 不同作用

同一初态的两个块核因势差产生的总变差至多
$C\sum_{z\in Q_y}\operatorname{osc}_z(V-V')$。整个块读数的振幅至多 $\|F\|_w\sum_{x\in Q_y}w_x$。对中心求和后，
$$
      \|(P_V-P_{V'})F\|_\infty
         \le \frac{C J^2}{V_{\rm lat}}\|F\|_w
                     \sum_z w_z\operatorname{osc}_z(V-V').
$$
利用各自条件律更新的不变性，在
$\mathbb E_Q F-\mathbb E_{Q'}F$
中迭代 $P_V$，每一步在第二份期望中扣除 $P_{V'}$。由 (4)，余下振幅在固定体积趋零，几何和至多 $2V_{\rm lat}/J$。这就证明 (2)。若所有坐标都钉住，结论直接成立。
