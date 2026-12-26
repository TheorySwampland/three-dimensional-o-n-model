# 跨割转移一层水平作用

**研究推导，待复核。** 使用[两列计数](raise.md)的半格割。将右侧第一层的一部分水平作用移过割。转移在角计数上每次同时添加一正一负两枚腿，在可见记录上是热演化。它保持旋转公式，也保留真实首穿的正分解。由预测的平方增量，可把同面相邻位置的净荷搬运一起放入能量式。

## 割上算子

使用[原文的记号](raise.md#产生与消去)，初始高斯参数取 $a=b=c$。在最近邻周期柱的割上，各条割边对应右侧第一层的不同格点。各边强度同为 $J=c^2$。取割上横向最近邻邻接矩阵加 $5I$ 为 $S$，故 $I\preceq S\preceq9I$。设
$$
 \begin{aligned}
   \mathcal L
       &=\tfrac12 \sum_{ij} S_{ij}\nabla_i\cdot\nabla_j
                    +\sum_{ij}S_{ij} C_{i+}^* C_{j-}^*,\\
   T_v&=\exp(v\mathcal L),\qquad 0\le v\le v_0=1/20 .
 \end{aligned}                                                       \tag{1}
$$
$\nabla_i$ 取 $y_i$ 的全部可见分量。$T_v$ 积分一份相加的中心高斯，协方差 $vS$ 作用在每个可见轴。计数部分将每个 $C_{i+}^*C_{j-}^*$ 的指数逐项展开。两部分均为正核，$T_v^*$ 仍相对于 $d\lambda$ 取伴随。

左侧向量一律用 $T_v^*$ 作用于初始向量，记作下标 $L$，如
$$
    H_L=T_v^*H_c,\qquad F_{L,p}^\chi=T_v^*F_{c,p}^\chi,\qquad
    Y_{L,p}^\chi=T_v^*Y_{c,p}^\chi
                    =\frac c{\sqrt2} C_{p-} F_{L,p}^\chi .
$$
最后一步用了产生算子的交换性。右侧向量下标 $R$ 表将半图首层所有水平边强度改成 $(1-v)J$，整体再乘
$\exp(-vJ\sum_i S_{ii}/2)$，保留原归一。这样
$$
                 T_v B_R(A)= B_c(A)                                 \tag{2}
$$
对任意自旋插入 $A$ 成立，包括定义 $H$ 的插入。确实对割因子作用 $\nabla_i$ 给 $cV_{x_i}$，$C_{i+}^*,C_{i-}^*$ 分别给 $cz_{x_i}/\sqrt2,c\bar z_{x_i}/\sqrt2$。故 (1) 的指数补回
$vJ\sum_{ij}S_{ij}s_{x_i}\cdot s_{x_j}/2$，对角只产生常数。右侧为真实的正半图。

以 $D=D_c$ 表旋转算子。有
$$
     [\mathcal L,D]=0,\qquad D B_R=0,\qquad
     D^*Y_L^\chi=2P_L^\chi,\qquad
     M_\chi(f,g)=\langle Y_L^\chi,B_R(z_g)\rangle .                  \tag{3}
$$
第一式中，计数消去与 $C_{j-}$ 的交换项同热算子与 $\delta_i$ 的交换项相消。第二式由改强度后半图仍旋转不变得到。其余用[原文 (1)](raise.md#产生与消去)及 (2)。这些式子可以先在有限柱使用。对固定自旋直接作高斯平移和计数指数求和，带固定阶升降算子时不过增加多项式因子；涉及有号前缀时用 $|F^\chi|\le F$ 及有界剩余半径。高斯伴随平移后的方差矩阵至多 $I+vS\prec 2I$。因此有限柱上的积分分部也可由截断取限。

## 同时读出两类能量

按[前文的临界设置](raise.md#临界结论)，取三维、固定有限整数 $N\ge3$ 的最近邻零场球面，在偶周期磁化率端点取指定周期极限态。窗 $f,g,h$ 是支在距割正定标距离的非负光滑体窗，半图反射至同侧后取 $h\ge f,g$。先按柱极限取热力学上极限，再沿宽二荷纪录取 $R$。下标 $R$ 表右半图时由上下文区分。置
$$
   H_R=B_R(e^{t(z_h+\bar z_h)}),\quad
   m=m_R=B_R(X_g e^{t(z_h+\bar z_h)})/H_R,
   \qquad q^{ij}=q+\mathbf1_{i+}+\mathbf1_{j-}.
$$
以下 $t>0$ 固定。无需 W 即有
$$
 \boxed{\begin{aligned}
 \int_0^{v_0}\int H_L(q)\bigg[&
         H_R(q)\sum_i|\nabla_i m(q)|^2\\
    &+\sum_{ij}S_{ij}\sqrt{(1+q_{i+})(1+q_{j-})}\,
              H_R(q^{ij})|m(q^{ij})-m(q)|^2\bigg]\,d\lambda\,dv
                       \ \lesssim_t R^{-1}.
 \end{aligned}}                                                      \tag{4}
$$
这里及下文 $d\lambda$ 含所示计数表的求和。取 $t=0$ 时只需保留总荷零的表，(4) 同样成立。

事实上对
$$
                I(v)=\int H_L H_R m^2\,d\lambda
$$
微分，左侧导数为 $\mathcal L^*H_L$，右侧 $H_R,H_Rm$ 的导数为 $-\mathcal L H_R,-\mathcal L(H_Rm)$。移项后热算子给 $\sum_{ij}S_{ij}\nabla_i m\cdot\nabla_j m$，每个消去算子给 (4) 中的对应平方差。由 $S\succeq I$ 即知左侧至多 $I(v_0)-I(0)$。有限柱的微分可由有界读数与同一正权上固定次升降的积分控制。特别 $m$ 的实导数是有界自旋的协方差。

为界增量，按 (2) 先积原割，再作上述正转移，最后从右侧首层传到再向右一格的原参数割。后一段仍是正核，因为余下的水平边强度非负；可将内部角计数都展开，逐点配平。它们的合成就是原先两割之间的转移，(2) 在首层自旋上逐项成立。故以新割预测 $X_g$ 的平方积分至少是 $I(v_0)$。与 $I(0)$ 的差由[前文 (6) 的一格比较](raise.md#辅助场下的连续能量)界为 $O_t(R^{-1})$。该处的柱极限论证也适用于这里，两端的预测平方均值仍用原参数割。

## 原桥的配对

在 W 下，对所有真实首穿测试 $|\chi|\le1$ 和 $0\le v\le v_0$，有
$$
         \langle Y_L^\chi,D(B_R m)\rangle=M_\chi(f,g)+o(1).         \tag{5}
$$
由 (3)，误差恰为 $2\langle P_L^\chi,B_R(m-m_R^0)\rangle$，其中 $m_R^0$ 表取 $t=0$ 的预测。核 Jensen 给
$$
               \int |P_L^\chi|^2 B_R/B_L\,d\lambda
                         \le\int |P_c^\chi|^2\,d\lambda\lesssim1 .
$$
用转移联合权 $H_c(\xi)T_v(\xi,d\xi')H_R(\xi')\,d\lambda(\xi)$，其中 $\xi=(y,q)$。在此权下 $m_R(\xi')-m_c(\xi)$ 的平方积分为 $I(v)-I(0)\lesssim_t R^{-1}$。该权支配同式以 $B$ 代 $H$ 的零源权。对零源预测也用一次平方增量，再用[前文 (8)](raise.md#在旋转前换预测)，即得 $\int B_LB_R |m-m_R^0|^2\,d\lambda=o(1)$。由 Cauchy 得 (5)。

下文在[相邻位置的搬运](adjacent.md)中把 (4) 用于 (5) 的局部项。这里的角转移特指同时添加相反符号的两枚腿，且每一步限于同点或相邻点。
