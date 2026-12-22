# 非零余核时可与末图磁场分开的读数

**研究推导，待复核。** 沿用[追加普通桥](carry.md)的 W、可积纪录和 $N\ge3$，**不要求 $K_0=0$**。仍把[实际删圈过程](process.md)运行到 $a>0$，被删圈独立均匀染色，得向量测度 $Z$。记 $Y$ 为在最终半径上重取的实际磁场，$D'$ 为这份自旋的格点无迹张量读数的极限，$E'=D'-Q(Y)$。以下只读同一特征基中的全部对角无迹方向。张量和磁场先取共同聚点，$Y$ 边缘已为 $\mathcal G_{av}$。$Q$ 是[实际过程](process.md#一个参考计算)所用的 Wick 平方。

## 带末图余项的分解

取 $E_0$ 有[原始二荷余项](../../frequency/residual.md#等式)的零场律，取 $Z_*$ 为参考 Poisson 删圈在 $(0,a]$ 上的独立均匀染色和。则有
$$
 \boxed{\quad
         (Y,\ E'+Z)\ \overset{\rm law}{=}\quad
           (Y_*,\ E_0+Z_*),\qquad Y_*\sim\mathcal G_{av},
   \quad}                                                            \tag{1}
$$
右端的 $Y_*,E_0,Z_*$ 三者相互独立。没有断言左边的 $E'$ 与 $Z$ 独立。特别是给定真实末图的全部磁场，有
$$
 \begin{aligned}
      \mathbb E[E'_T\mid Y]&=0,\\
      \mathbb E\!\left[(E'_T)^2+
               \frac1N\sum_i\sum_{j=1}^N\tau_i(t_j)^2\,\biggm|Y\right]
        &=\mathbb E(E_0)_T^2+
                 \frac12\int(1-e^{-a\tau(v)})\sum_{j=1}^N\tau(t_j)^2
                                                 \mathcal L_*(d\tau).
 \end{aligned}                                                       \tag{2}
$$
$T=\operatorname{diag}(t_1,\ldots,t_N)$ 是对角无迹光滑紧支窗。左边和按相应格点量的联合极限理解。

证明 (1)。用[实际过程 (8)](process.md#一段增量的带色读数)，取 $s=0,d=a$。右边各磁配对 $\Lambda$ 的末图张量系数乘每条路各自的占用与衰减，直接由[追加公式 (1)](carry.md#结论)算出。具体地，取任一固定阶，桥上出现
$e^{-a\ell_\gamma(v)}\ell_\gamma(t_j)^l$
时，也可用追加公式。因为该读数在局部总占用截断内可用非负紧支窗衰减的线性组合逼近，截尾由磁桥高矩和[系数二阶界](carry.md#先在一根磁轴上分离)控制；也可用有限差分加下一阶占用上界。多个对角窗用同一实特征基极化。于是
$$
  \mathbb E[e^{Z(T)+D'_T}J(Y)]
       =M_0(T)\,\mathbb E e^{(E_0)_T}\,
                                \mathcal G_{av-T}(J).
$$
此处 $M_0(T)=\mathcal G_0(e^{Q_T})$，张量指数先只按固定阶。将 $J$ 乘以 $e^{-Q_T(Y)}$ 的有限窗逼近，逐阶用高斯平方收敛和高矩上界传回，就得到 (1) 的所有矩。右端有近零指数矩，决定联合律。独立均匀颜色给出
$\mathbb E[Z(T)\mid\text{删圈表},Y,D']=0$
和平方的对应公式，有限图先按颜色平均再用删量高矩取限，遂得 (2)。

## 对应的耗减量

对非负光滑 $h$ 取 $T=\operatorname{diag}(h,-h,0,\ldots)$，记
$$
  C_R(t;h)=\int e^{-t\tau(v)}\tau(h)^2
                   \frac{B(\mathbf1-T^\gamma)}{B(\mathbf1)}
                                               \,\mathcal L(dT^\gamma),
  \qquad C_*(t;h)=\operatorname{tr}[(\alpha G_{tv} h)^2].
$$
$T^\gamma$ 是一枚圈的未定标格点扣量。在 $t=a$ 取任意共同聚点，
$$
         \boxed{\quad
             \lim_R C_R(a;h)-C_*(a;h)
                          =\mathbb E(E'_T)^2\ \ge0 .
                    \quad}                                           \tag{3}
$$
事实上当前图上 $\langle (D'_T)^2\rangle$ 的格点平均即为 $C_R(a;h)$。将指定的二访圈移到删除以前，按[配分消去](process.md#有普通桥时末图的平方仍可用磁场逼近)只多一份衰减。$Q_T(Y)$ 的方差为 $C_*(a;h)$，而 (2) 第一行给出正交性。由极化，差核在任意紧支有号窗上也为半正定。因而以 $v$ 作非负时间测试，实际总删量的极限一次均值至少为参考值，直接对 (3) 用[删除速率 (7)](process.md#无色总量的一次均值)的第一行积分即可。这个余量同时出现在有色读数和无色总量两处。

若 $K_0=0$，则 $E_0=0$，并且由[分轴换轴](../../scalar/orbit.md#换轴) $E'=0$。此时 (1) 的 $Z$ 与参考完全相同，(3) 取等，这两处正好足够由变差恢复无色占用。一般时仅凭 (2) 不能将给定 $Y$ 的第二项单独换成常数。
