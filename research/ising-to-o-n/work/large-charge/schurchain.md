# 串联区域的逐项正源删点比较

**研究稿，待复核。** 两个外接点之间可以有很长的内部通道，各段可以有回路。若源在各段的接点上，或在只经接点挂上的分支里，则可证明逐项的上界。这里允许同一有源连通分量的割秩为二，因而补充[各分量各自秩一的两端证明](schurpositive.md)。

## 设定与结论

任意有限零场自由铁磁 XY 图，$z_i=e^{\mathrm i\theta_i}$，乘积 Haar 概率先验，边权 $\exp(J_{ij}\operatorname{Re}z_i\bar z_j)$，$0\le J_{ij}<\infty$，零权边删去。写 $G_{uv}=\mathbb E z_u\bar z_v$。保留 $D$，删除 $S$，写 $B=G^D$。取互异的接点
$$
 v_0=a,\quad v_1,\ldots,v_{n-1},\quad v_n=b,\qquad
 a,b\in S,\qquad v_1,\ldots,v_{n-1}\in D,\quad n\ge2 .
$$
依次把任意两端连通图 $T_l$ 接在 $v_{l-1},v_l$ 之间，$1\le l\le n$，所有段的其余点均在 $D$ 且互不相交。外侧是 $S$ 上的任意图，与这一串联图只共用 $a,b$。允许在每个内接点 $v_i$ 再挂任意有限图 $H_i$，只共用 $v_i$，其余点属于 $D$，不同挂图互不相交。无挂图时记 $H_i=\{v_i\}$。除上述边外无其他边。

令 $T=\{a,b\}$。对 $u,v\in\bigcup_{i=1}^{n-1} H_i$，
$$
 \boxed{\quad
 G_{uv}-G_{uT}G_{TT}^{-1}G_{Tv}\ \le\ B_{uv} .\quad}                   \tag{1}
$$
故对这些点上的任意非负源 $w$，有
$$
 \min_{h\in\mathbb R^S}\mathbb E
    \big|\textstyle\sum_u w_u z_u-\sum_{s\in S} h_s z_s\big|^2
 \le w^{\mathsf T}B w .                                                \tag{2}
$$
事实上仅用 $T$ 预测就够。全部常数为一，和串联长度、各段大小、耦合无关。特别地，若 $D$ 是树，且 $a,b$ 各自只用一条边接入树，取树中连接两入点的路，(1) 覆盖所有保留点。

## 两端系数

记
$$
 p_l(k)=\mathbb E_{T_l}(z_{v_l}\bar z_{v_{l-1}})^k,\qquad
 r(k)=\mathbb E_S(z_b\bar z_a)^k,\qquad k\in\mathbb Z .
$$
各系数关于 $k$ 偶对称，零项为一，均非负，且为各段只保留两端相对角时归一化密度的 Fourier 系数。连通段的系数严格正，沿一条路展开 $|k|$ 单位流即知。外侧不连通时若 $a,b$ 不通，则 $r(k)=\mathbf1_{k=0}$。

每个系数列都对数凹。简证如下。由[两端密度逼近](schurpositive.md#两种径向权)，以 $t$ 记两端相对角变量，密度可由
$$
 c\prod_j(2+t+t^{-1}+y_j),\qquad c>0,\quad y_j>0
$$
一致逼近。这是将每条边的有向指数换成 $(1+J_e z_i/(2m z_j))^m$ 及其逆向因子，清分母后用实稳定性，取内点常数项，再把互反负实根配对所得。清去 $t$ 的负次幂后 Newton 不等式给出系数对数凹。逐项取极限即可。因此对 $k\ge0$，
$$
 \frac{p_l(k+1)}{p_l(k)}\le p_l(1),\qquad r(k+1)\le r(1)r(k).          \tag{3}
$$

## 将正负环流分开

挂图给定接点后的配分函数为常数，暂时去掉。对 $1\le i\le j<n$，记三个系数乘积
$$
 L(k)=\prod_{l\le i}p_l(k),\qquad
 M(k)=\prod_{i<l\le j}p_l(k),\qquad
 R(k)=\prod_{j<l}p_l(k).
$$
空积为一。自由删后图中两端的残段都只挂在单个点上，故 $B_{v_i v_j}=M(1)$。这里使用只共用一个点的两图沿接点的自由二点乘法律，它也直接来自条件独立与旋转。

沿接点积分，守恒使每一段共用同一个环流 $k$。插入 $z_{v_i}\bar z_{v_j}$ 使中间各段的指标由 $k$ 变为 $k+1$，从而
$$
 Z=\sum_{k\in\mathbb Z}r(k)L(k)M(k)R(k),\qquad
 G_{v_i v_j}=Z^{-1}\sum_{k\in\mathbb Z} r(k)L(k)M(k+1)R(k).
$$
也可直接把段角 $\theta_{v_l}-\theta_{v_{l-1}}$ 作为独立积分变量展开外侧密度，整体符号由 $k\leftrightarrow-k$ 选择。所有密度光滑，级数绝对收敛。

* $k\ge0$ 的和由 (3) 至多为 $M(1)Z$。
* 在 $k<0$ 的和中令 $k=-h-1$。除以 $Z$ 前得到
$$
 \begin{aligned}
 \sum_{h\ge0}r(h+1)L(h+1)M(h)R(h+1)
 &\le r(1)L(1)R(1)\sum_{h\ge0}r(h)L(h)M(h)R(h)\\
 &\le r(1)L(1)R(1)Z .
 \end{aligned}
$$

故有更具体的自由图乘积界
$$
                 G_{v_i v_j}-B_{v_i v_j}\le L(1)r(1)R(1).             \tag{4}
$$

## 两点投影与挂图

写 $U_i=G_{v_i a}$，$V_i=G_{v_i b}$，$g=G_{ab}<1$。Ginibre 单调性给
$U_i\ge L(1)$，$V_j\ge R(1)$，$g\ge r(1)$。另有 $U_j\ge g V_j$ 和 $V_i\ge g U_i$ 等三角乘积界。事实上条件于 $z_a=1$，其余点处于非负平行场。实部之间协方差非负，虚部乘积期望非负，见[正场下的两分量比较](../lee/response.md#正场与分离源)，故 $V_i\ge g U_i$。交换 $a,b$ 同理。

于是
$$
 G_{v_iT}G_{TT}^{-1}G_{Tv_j}
 = U_i U_j + \frac{(V_i-gU_i)(V_j-gU_j)}{1-g^2}
 \ge g U_i V_j
 \ge L(1)r(1)R(1).
$$
结合 (4) 得到 (1)。

最后，对 $u\in H_i$ 写 $c_u=\mathbb E_{H_i} z_u\bar z_{v_i}\ge0$，则给定 $z_{v_i}$ 时 $z_u$ 的均值为 $c_u z_{v_i}$。两个不同挂图上的点在 (1) 的两边只需同乘 $c_uc_v$。同一挂图中 $G_{uv}=B_{uv}$，投影项等于 $c_uc_v G_{v_iT}G_{TT}^{-1}G_{Tv_i}\ge0$，故也成立。

这一证明依赖于单个共同环流参数。若源在段内部且该段有多条绕开源的通路，插入不再是整段指标统一加一。本文没有证明[一般两端割](schurpole.md)或三维临界格的全尺度平方泡图比较。
