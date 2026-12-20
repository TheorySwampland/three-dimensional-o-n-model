# 任意分量数的双向压强和实背景微分界

取[平面外降维](localization.md#球面图的应用)的有限球面图，$N\ge3$，平面作用为 $J_{ij}(X_i X_j+Y_iY_j)$，其余坐标允许该文 (3) 的各向异性边、实场和单点凹二次权。平面内的背景场为任意实数 $h_i X_i$。包括通常的各向同性铁磁和任意实同轴场。记 $X_b=\sum b_i X_i$ 等，$v\ge0$，$|b_i|\le v_i$。写 $K=\langle Y_v^2\rangle$，$H=\operatorname{Var}(X_b)$。则对任意实数 $s,t$，$r=\sqrt{s^2+t^2}$ 有
$$
 \boxed{\quad
   \langle e^{sX_b+tY_v}\rangle\langle e^{-sX_b+tY_v}\rangle
                        \ \le\ \langle e^{rY_v}\rangle^2 .
 \quad}                                                               \tag{1}
$$
特别两份独立副本的差有
$$
              \langle e^{s(X_b-X_b')}\rangle
                    \le \langle e^{s(Y_v-Y_v')}\rangle .
$$
(1) 不要求 $h$ 的符号，保留右端的实际横向配分。在圆周和三分量时见[稳定铅笔 (8)](../walsh/finite/pencil.md#双向压强与逐阶矩)及[三分量荷变量](../continuity/heisenberg.md)。这里不声称全体 $N$ 的复配分有同样的行列式表示。

还有
$$
 \boxed{\qquad
 |\operatorname{Cov}(Y_v^2,X_b)|^2
           \le (K-H)\left(K^2-\langle Y_v^4\rangle/3\right).
 \qquad}                                                              \tag{2}
$$
左侧就是 $K$ 对轴场沿 $b$ 的导数平方。由[实半圆插值](../ising-ii/semicircle.md)，通常同轴场模型也可直接推出 (2)。事实上在该文 (1) 中把纵向参数取为 $u t^2$，横向参数取为 $t$，比较四阶系数并优化 $u$ 即可。下文给出可与 (1) 共用的证明。

## 降维后的行列式

若已是[稳定逼近适用的三分量图](localization.md#稳定性适用范围)，令 $p,q$ 为 $X+\mathrm iY$ 和 $X-\mathrm iY$ 的场系数的两倍。按[实背景上的稳定铅笔](../walsh/finite/pencil.md#荷变量与二元实稳定性)，取 $v^\pm=(v\pm b)/2$，作代入
$$
        p=h+a v^++c v^-,\qquad q=h-c v^+-a v^- .
$$
在原有限图的稳定逼近中，所有单项式两类荷的总次数相同，逐一将 $p$ 乘 $-\mathrm i$、$q$ 乘 $\mathrm i$ 后不改变数值。当 $a,c$ 同在开上半平面且各 $v_i>0$ 时，旋转后的两组变量实部均为正，故二元多项式实稳定。零权由极限处理。在 $(a,c)=(0,0)$ 的值非零后归一化。

用[二元实稳定行列式定理及收缩 (4)](../walsh/finite/pencil.md#对称行列式与收缩)，沿 $a=z+u,c=z-u$ 的归一化多项式可写为
$$
                 \det(I+D(zI+uQ)),
$$
其中 $D$ 实对称，$Q$ 实对称且 $\|Q\|\le1$。其极限为 $\langle e^{u X_b+\mathrm i zY_v}\rangle$。令 $u=s,z=-\mathrm i t$，矩阵 $B=D(sQ-\mathrm i t I)$ 满足 $BB^*\preceq r^2 D^2$。故
$$
 |\det(I+B)\det(I-B)|\le\det(I+BB^*)\le\det(I+r^2D^2).
$$
第一步是矩阵 $B$ 的特征值 $\zeta_l$ 满足 $\prod_l|1-\zeta_l^2|\le\prod_l(1+|\zeta_l|^2)\le\det(I+BB^*)$，后一步可对酉三角化后的全部主子式模方用 Cauchy–Binet。送稳定逼近到极限，右侧是两份 $\langle e^{rY_v}\rangle$ 的乘积，左侧用 $Y$ 反号即得 (1)。同理[实稳定微分界 (11)](../walsh/finite/pencil.md#一个带方向的-ward-型微分界)给 (2)，且 $K-H\ge0$、$K^2-\langle Y_v^4\rangle/3\ge0$。

## 两条线性不等式

若原图 (1) 严格反向，三个指数的期望均严格正，故存在 $d>0$ 使
$$
  \left\langle e^{sX_b+tY_v}-d e^{rY_v}\right\rangle>0,\qquad
  \left\langle d e^{-sX_b+tY_v}-e^{rY_v}\right\rangle>0.
$$
将前一读数的期望固定，后一读数用[高斯观测降维 (1)](localization.md#一个球体)逐点增加或保持。最后的平面坐标缩放使 $v_i,b_i,h_i$ 一同乘以 $r_i\ge0$，故 $|b_i|\le v_i$ 不变。第三轴的新实场和负平方权恰在上述稳定证明的范围内，得到矛盾。

对 (2)，任意实 $u,w$ 下考察
$$
 \begin{aligned}
 &u^2(K-H)-2uw\operatorname{Cov}(Y_v^2,X_b)
                   +w^2(K^2-\langle Y_v^4\rangle/3)\\
 &=\left\langle u X_b+wY_v^2\right\rangle^2
   +\left\langle u^2(Y_v^2-X_b^2)-2uw X_b Y_v^2-w^2Y_v^4/3\right\rangle .
 \end{aligned}
$$
若严格为负，只须固定第一个期望，使第二个期望不增即可。降维后与已证的三分量半正定性矛盾。这也解释了为什么不宜分别对两个方差和一个协方差使用不同的定位。

## 可以增添一类正测量

对有限多份 $v^{(l)}\ge0$ 和 $\lambda_l\ge0$，在原图再乘
$$
             W=\prod_l (1+\lambda_l Y_{v^{(l)}}^2)
$$
时，(1)、(2) 仍成立，所有期望都换成该倾斜下的期望。此时平面有整体 $Y$ 反号，但一般不再有未加轴场前的整体平面旋转对称。

先说明三分量证明。对实稳定铅笔还原成全部场变量的实稳定多项式 $P(a,c)=\mathcal Z(h+a,h-c)$，此处 $a,c$ 是两组逐点变量。令 $\partial_l$ 表示同时在 $a,c$ 两组沿 $v^{(l)}$ 的导数。乘一个测量权在极限中正是作用 $1-\lambda_l\partial_l^2$。这个算子分解为 $1\pm\sqrt{\lambda_l}\partial_l$ 两个算子之积，各自保持实稳定性。确实在上半平面逐变量对数导数的虚部非正，若任一活跃变量确实出现，对应的一项严格为负，若没有这样的变量则导数为零。故对任意多个测量仍可作二元实稳定代入，紧集上的导数收敛也照常保留。三分量中的 $X,Y$ 坐标在这里即前文的平面坐标，$Y$ 反号仍保持。

对高维在应用降维时，把 $W$ 放入 $g$，因为它严格正。变换后每个 $v^{(l)}$ 的系数也只乘相应半径，故仍是已处理的测量。再用极限，允许将部分因子换成 $Y_{v^{(l)}}^2$，只要最后配分严格正。取越来越多的 $(1+\lambda Y_v^2/n)$ 因子，还允许 $\exp(\lambda Y_v^2)$。这里 $\lambda\ge0$，不允许凭同一算子论证加入任意符号的平方权。

测量后仍有 $H\le K$，但由于 $K$ 本身也随测量变化，这个比较尚未使有序态的 $a_L$ 变成零。
