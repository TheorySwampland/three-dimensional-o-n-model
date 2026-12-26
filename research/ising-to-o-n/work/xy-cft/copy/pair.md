# 把一份楔态沿光向移远

**研究推导，待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的[非零全格距磁极限 W](../normalization.md)。用[外楔交的光面测度](../action/moment.md)，取 $W_0=\{u>0,v<0\}$，$\mathcal M=M(W_0)$，$p=P_v,\ H=P_u$。在这一步，只需要楔代数有循环分离向量 $\Omega$，
$$
       e^{-idp}\mathcal M e^{idp}\subset\mathcal M\qquad(d\ge0),
       \qquad
       e^{idp}\longrightarrow |\Omega\rangle\langle\Omega|
                         \quad\text{弱收敛}\quad(d\to+\infty).
$$
这里 $p\Omega=0$。在磁场上这由[真空唯一性及光向平移的谱坐标](../modular/fiber.md#结论)得到，真空外为 $dp/p$ 的直积分。

## 算子词的复制

称保真空、与 $p$ 强交换且 $U\mathcal M U^*\subset\mathcal M$ 的酉为本页的内移。对任一有限个因子，所有内移及其逆都可以同时作
$$
                     U\ \longmapsto\ U^{\otimes n}.
$$
具体地，任一有限算子词的线性组合在此替换下，算子范数不会增大。对由内移的一参数半群及其逆组成的酉群 $e^{itL}$，还可在词中任意使用生成元的有界连续函数，替换为
$$
  \boxed{\qquad
       f(L)\ \longmapsto\ f(L^{(1)}+\cdots+L^{(n)}).
       \qquad}                                                        \tag{1}
$$
允许任意多个群，它们不必交换。对两两强交换的一组生成元可用联合有界连续函数。不同生成元的上标始终指它们分别在哪一份上作用。这里的范数比较还在有限阶矩阵放大后成立。

应用时有如下生成元。

* $p,H$ 和横向平移的生成元。一份沿 $v$ 取负平移，一份沿 $u$ 取正平移，横向平移两向都可。
* 非负连续且增长至多二次的 $f$ 给出的 $P_f=\int f\,d\mu$。这里 $\mu$ 是光面测度，特别有总量 $p$、二次矩 $Q=P_{y^2}$。取群差也给实的 $f$。按[任意连续剖面](../action/moment.md#趋于抛物线的凸函数)它们的群与 $p$ 交换。
* $G_t=e^{itD}$ 为 $(u,v,y)\mapsto(e^{2t}u,v,e^t y)$ 的物理酉。$G_t$ 保持 $W_0$ 且与 $p$ 交换。这里 $D$ 是这一个群的生成元。在[算子核心条件](../modulus/sum.md#附加的算子条件)下，还可用[极限楔自同构](../modulus/criterion.md#同一个楔自同构群)的生成元。前面各项并不需要这个条件。

## 为什么选正光向

取两份。以 $d$ 为趋于正无穷的整数。写 $Y_d=e^{idp}Ye^{-idp}$，对 $X,Y,X_1,Y_1\in\mathcal M$ 有
$$
   \lim_{d\to\infty}\langle XY_d\Omega,X_1(Y_1)_d\Omega\rangle
      =\langle X\Omega,X_1\Omega\rangle
                          \langle Y\Omega,Y_1\Omega\rangle .           \tag{2}
$$
事实上可把 $Y\Omega,Y_1\Omega$ 任意逼近为 $A\Omega,A_1\Omega$，$A,A_1\in\mathcal M'$，误差在两份乘积向量上分别只多 $\|X\|,\|X_1\|$。因 $d\ge0$，$A_d,(A_1)_d$ 仍在 $\mathcal M'$。于是近似后的左侧是
$$
                    \langle \Omega,X^* X_1 e^{idp} A^* A_1\Omega\rangle .
$$
固定这两枚近似后使用弱收敛，再去掉近似，得 (2)。这里没有要求 $Y_d$ 属于原楔。若向另一方向移动，同一份对易代数近似便失去上述性质。

以 $\mathcal E$ 表有界向量列模掉范数趋零列所得的 Banach 空间，范数取上极限。由 (2) 有等距
$$
    J:\mathcal H\otimes\mathcal H\longrightarrow\mathcal E,\qquad
    J(X\Omega\otimes Y\Omega)=[(XY_d\Omega)_d] .
$$
它的像中任一向量的代表列都有范数极限，因该性质在 $\mathcal E$ 中闭。两个像向量的代表列的内积也有极限，等于原张量积内积。对任一内移 $U$，直接有
$$
                     UJ=J(U\otimes U),
$$
因为右侧两枚楔算子可以取 $UXU^*,UYU^*$，而 $U$ 与移远用的群对易。两边的酉都是满的，因此对 $U^*$ 也有相同交织。所有词可以按任意次序组合。

## 有界连续函数

令 $(\xi_d)$ 代表 $J\xi$。对每个实 $t$，$\langle\xi_d,e^{itL}\xi_d\rangle$ 的极限为 $\xi$ 在两份生成元之和上的特征函数。由概率测度的连续性定理，谱律弱收敛。零向量情形直接成立，非零时先除各自的范数平方。同理有联合版本。由极化，对 $f(L)$ 的矩阵元只要两端都是像向量的代表列就有相应极限。把一端取为 $J f(L^{(1)}+L^{(2)})\xi$ 的代表列，另对 $|f|^2$ 使用谱律收敛，便证明
$$
              f(L)J=J f(L^{(1)}+L^{(2)}).
$$
这一论证避开了在列空间中对可能不强连续的酉群作积分。

多份情形逐次把已有等距施在一份上，或在 $\mathcal H\otimes\mathcal H$ 中复用 (2)，其代数为 $\mathcal M\ \overline\otimes\ \mathcal M$，光向动量相加。要取得任意份数，可对已复制的 $n$ 份只拆其中一份，在 $J$ 之外保留其余张量因子。对简单张量有限和有同样的范数极限，延至完备空间，再用前段证明有界连续函数的交织。这只取有限次依次极限。若只需 $2^j$ 份，可以每次将整套翻倍。

与[沿横向远置](../modulus/spectator.md#横向分离的两个楔算子)相比，(1) 在同一横坐标中保留了整份 $P_f$，用到的所有酉却须与 $p$ 交换。特别不能把另一根物理推进直接按 (1) 复制。
