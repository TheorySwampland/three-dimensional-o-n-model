# 用反正切差商控制两根磁窗之间的过渡矩阵

**研究推导，待复核。** 在[一根近高斯磁窗](../duplicate/compact.md)的有限铁磁球面图上，允许任意实背景场，留一根共同空轴。取该轴的两枚非负实磁窗 $Z,U$。只假定
$$
           \mathbb E Z^2+\mathbb E U^2\le C,\qquad
           -\operatorname{cum}_4 Z\le C\eta^4,\qquad 0<\eta<1/2 .
$$
沿用该文[行列式的三个块](../duplicate/compact.md#过渡矩阵)，直接对带场方差积分，给出过渡矩阵在小谱处的幂界。无须另一根窗趋于高斯。

## 有号实场

固定 $0<\epsilon\le1/3$，$|x|+|y|\le C\eta^{-4/3+\epsilon}$，则
$$
  \boxed{\quad \log\mathbb E e^{xZ+yU}
       \le \tfrac12\mathbb E(xZ+yU)^2+C' |xy|\,\eta^{\epsilon/2} .
            \quad}                                                  \tag{1}
$$
常数只需依赖 $C$。特别是在极点尺度 $O(\eta^{-1})$，与反号有关的误差系数为 $O(\eta^{1/6})$。下文还给出只在 $|xy|$ 项付费的双参数界。

在[实稳定双变量逼近](../largefield/gauss.md#两个正方向之间的矩阵)的行列式中，用 $D,E$ 表 $Z,U$ 的对角块，$J$ 为从 $Z$ 到 $U$ 的过渡块。两对角块实对称。先固定图和全部参数，下文矩阵不等式的上界按逼近取上极限。由原点导数及[带场实方差](../duplicate/compact.md#过渡矩阵)，
$$
 \begin{gathered}
   \|D\|_{\rm F}+\|E\|_{\rm F}+\|J\|_{\rm F}\lesssim1,\qquad
   \|D\|_{S_4}^4\lesssim \eta^4,\qquad \|J\|_{S_4}^4\lesssim\eta^2,\\
   M(t)=J(I+t^2D^2)^{-1}J^\top,\qquad
   N(t)=J\,tD(I+t^2D^2)^{-1}J^\top ,\\
  t^2(\|M(t)\|_{\rm F}^2-\|N(t)\|_{\rm F}^2)
     \le\|E\|_{\rm F}^2-2t\operatorname{tr}(E N(t))+o(1).
 \end{gathered}                                                     \tag{2}
$$
$S_4$ 是四阶 Schatten 范数。末式保留了 $\operatorname{Var}_{tZ}U\ge0$ 中的交叉项，误差在 $t$ 的固定紧区间一致趋零。事实上二元整函数的逼近在复紧集上一致，真实配分在所用实场线段上严格正，故对数导数也在该段一致收敛。

## 先积分未开根的差

对任意 $T\ge1/\eta$，
$$
      \int_0^T\big(\|M(t)\|_{\rm F}^2-\|N(t)\|_{\rm F}^2\big)dt
                              \lesssim\eta .                        \tag{3}
$$
从零到 $1/\eta$ 直接用 $\|M(t)\|_{\rm F}\le\|J\|_{S_4}^2$。余段将 (2) 除以 $t^2$ 再积分。第一项的积分是 $O(\eta)$。对第二项先算
$$
   \int_{1/\eta}^T N(t)\frac{dt}t
      =J\big(\arctan(TD)-\arctan(D/\eta)\big)J^\top .
$$
此矩阵的二范数也是 $O(\eta)$，由 Schatten Hölder 即得，无需付对数长度。

取 $D$ 的实特征基，记 $d_i$ 为特征值，$R=J^\top J$。在该基中 (3) 的左边等于
$$
     \sum_{i,j} R_{ij}^2
            \frac{\arctan(Td_i)-\arctan(Td_j)}{d_i-d_j}.
$$
同值时取导数。确实对 $T$ 求导，每项乘子恰为
$(1-T^2d_i d_j)/[(1+T^2d_i^2)(1+T^2d_j^2)]$。**积分以后每一项非负**，两个特征值都在 $[-1/T,1/T]$ 上时乘子差商至少为 $T/2$。令 $\Pi_l$ 表 $|D|\le l$ 的投影，得到
$$
  \boxed{\quad
      \|J\Pi_l\|_{S_4}^4\lesssim\eta l,\qquad
      \|J(I-\Pi_l)\|_{\rm F}^2
                         \lesssim\eta^{5/2}l^{-3/2}
                  \quad(0<l\le\eta).
       \quad}                                                       \tag{4}
$$
第一项取 $T=1/l$。第二项在 $a<|D|\le2a$ 上按秩开根乘对应四范数平方，每档至多为
$$
      C(\eta/a)^2\sqrt{\eta a}.
$$
这里 $2a>\eta$ 时直接用总四范数。自 $a=l$ 向上二进求和，只有固定图、固定 $\eta,l$ 下的有界多个档，因为 $\|D\|_{\rm op}\lesssim\eta$。

## 实场的行列式

写 $J_0=J\Pi_l$，$R_D=(I+\mathrm i xD)^{-1}$，$R_E=(I+\mathrm i yE)^{-1}$。置
$$
          F=R_D J^\top R_E J,\quad F_0=R_D J_0^\top R_E J_0.
$$
两预解式是收缩。由 (4) 有
$$
 \begin{aligned}
   &\|F_0\|_{\rm F}\lesssim\sqrt{\eta l},\qquad
        \|F-F_0\|_{S_1}
           +\|J^\top J-J_0^\top J_0\|_{S_1}\lesssim \eta^{5/4}l^{-3/4},\\
   &\left|\operatorname{tr}(F_0-J_0^\top J_0)\right|
                                \lesssim(|x|+|y|)\sqrt{\eta l}.
 \end{aligned}
$$
第一行用两枚四范数，或一枚 $J-J_0$ 与一枚 $J$ 或 $J_0$ 的二范数。第二行逐个撤去预解式，差的二范数至多为 $|x|\|D\|_{\rm F}$ 或 $|y|\|E\|_{\rm F}$，余下两枚用四范数。

应用[分出迹范数余项的行列式界](../duplicate/compact.md#有限秩只付一次)，用 $xy F_0$ 和 $xy(F-F_0)$ 作两个输入。极限中 $xy\operatorname{tr}(J^\top J)$ 正是 $xy\mathbb E ZU$，另两份单窗用自身方差的次高斯式，得到
$$
 \log\mathbb E e^{xZ+yU}-\tfrac12\mathbb E(xZ+yU)^2
 \ \lesssim\ |xy|\left[
       \eta^{5/4}l^{-3/4}+(|x|+|y|)\sqrt{\eta l}+|xy|\eta l\right] .   \tag{5}
$$
取 $l=\eta^{5/3-\epsilon}$，三项分别是 $O(\eta^{3\epsilon/4})$、$O(\eta^{\epsilon/2})$ 和 $O(\eta^\epsilon)$，即为 (1)。
