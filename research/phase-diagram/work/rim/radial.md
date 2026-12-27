# 一个真实球面散度解与两臂共同到访

**研究推导，待复核。** 接原单元[中段的球面输运](../../../ising-to-o-n/work/infrared/hodge.md)及[开路的径向积分](../../../ising-to-o-n/work/continuity/noisy-path.md)。与[全纯相位下的两臂](../centerlift/pair.md)有两点区别。一是可在不分格点奇偶的原球面上解任意非负源的散度，且取到 $N-1$ 维的径向积分。二是平方只用两头都接指定源的真实开迹。代价里另有径向改键作用，下面会去掉一般的相邻接触。

## 指定源的散度

有限图，$J_{ij}\ge0$，无自环。取 $2\le d\le N-1$，单位自旋写作 $(Y_i,Z_i,S_i)$，$Z_i\in\mathbb R^d$，$Y_i$ 是一根空轴。总作用是普通点积边、$Z$ 第一根轴上的场 $h_i\ge0$ 及 $S$ 上任意实场。记 $Z$ 块作用为
$$
 V(Z)=\sum_{\{i,j\}}J_{ij} Z_i\cdot Z_j+\sum_i h_i Z_i^1,\qquad x_i=|Z_i| .
$$
以下 $\mathbb E$ 总按实际 Gibbs 律，$\mathbb E_x$ 给定全部 $x$。在 $\mathbb E_x$ 下，$Z$ 块是固定半径的球面图，独立于其余坐标。令
$$
   H_{ij}(x)=\mathbb E_x Z_i^2 Z_j^2,\qquad
   K_{ij}=\mathbb E Y_iY_j=\mathbb E H_{ij}(x).
$$
这里 $Z_i^2$ 是第二分量。给定任意源 $\ell_i\ge0$，不限于场表。记 $D_{ia}$ 为 $Y_i,Z_i^a$ 平面的转动，$D_{ia}Y_i=Z_i^a,\ D_{ia}Z_i^a=-Y_i$。

存在非负光滑 $A_i=A_i^\ell(Z)$，使任意光滑测试 $F$ 满足
$$
 \boxed{\qquad
     \mathbb E[(\ell\cdot Y) F]
      =\mathbb E\sum_{i,a}A_i Z_i^a D_{ia}F,\qquad
      x_i^2\mathbb E_x A_i=(H(x)\ell)_i .
       \qquad}                                                        \tag{1}
$$
因此当 $\ell\le h$ 时，$x_i\mathbb E_x A_i\le1$，由横轴 Ward 和逐项非负即得。点 $i$ 的试验速度平方恰是 $x_i^2 A_i^2 (Y_i^2+x_i^2)\le x_i^2 A_i^2$，$d=N-1$ 时取等。其在给定 $x$ 后的二阶矩是下节的对象。

取 $Z^{i,t}$ 只把 $Z_i$ 换成 $tZ_i$。取如下从零开始的正迭代之和，即最小非负解，
$$
        A_i(Z)=\int_0^1 t^{d-1} e^{V(Z^{i,t})-V(Z)}
             \left(\ell_i+\sum_j J_{ij}x_j^2 A_j(Z^{i,t})\right)\,dt .
                                                                    \tag{2}
$$
具体地，对从 $i$ 沿图走到任意 $a$ 的游走 $\pi$（含零步）记 $k=k(\pi)$ 为各点到访次数，含首末点，零步只算一次。写 $W_\ell(\pi)=\ell_a\prod_{e\in\pi}J_e$。用以下未归一测度及其质量
$$
  dB_0(r)=d\delta_1(r),\qquad
  dB_m(r)=\frac{r^{d-1}(1-r^2)^{m-1}}{2^{m-1}(m-1)!}\,dr,\quad
  b_m=\int dB_m=\frac{2^{-m}}{(d/2)_m}\qquad(m\ge1),
$$
其中 $(a)_m$ 为上升阶乘，$b_0=1$。写 $B_k$ 为乘积。则
$$
 x_i^2 A_i(Z)=\sum_{\pi:i\to a}W_\ell(\pi)
      \prod_v x_v^{2k_v}\int e^{V(r Z)-V(Z)}\,dB_k(r).                   \tag{3}
$$
这里 $(rZ)_v=r_v Z_v$。每次经过同一位置，后续的每个 $x_v^2$ 都多一个该次 $t^2$ 因子。故 $m$ 次经过的 $t$ 乘积有 $p$ 阶矩 $\prod_{j=0}^{m-1}(d+p+2j)^{-1}$，这正是 $B_m$。比较矩即可合并。固定图上指数比有界，任一路径至少在某点有按长度除以点数计的到访数，阶乘使 (3) 逐项收敛。在 $x_i=0$ 处先约掉根部的 $x_i^2$，同一论证在紧邻域及任意固定阶导数下仍成立。

令径向欧氏向量 $u_i=A_i Z_i$。直接对 (2) 在第 $i$ 点径向微分，得
$$
      \operatorname{div}_{Z_i}u_i+
               (\partial_{Z_i} V)\cdot u_i
                       =\ell_i+\sum_j J_{ij} Z_j\cdot u_j .
$$
对 $D_{ia}$ 求伴随后求和，余项正是
$-\sum_i(Z_i\cdot u_i)\sum_j J_{ij}Y_j$，故上式给 (1) 首式。为证第二式，写 $\mathcal Z(x)$ 为 $Z$ 块单位方向先验的配分。先对 $Z$ 块角度平均 (3)，指数比换成 $\mathcal Z(r x)/\mathcal Z(x)$。按[一条标记路](../../../ising-to-o-n/work/continuity/noisy-path.md)从 $Z_i^2$ 抽到 $\ell\cdot Z^2$，正得此和。逐点核对时，原来 $2c$ 条剩余腿和 $m$ 次指定配对在球面先验中给额外分母 $2^m(d/2+c)_m$。这就是 $\int r^{2c}dB_m$ 的倒数。指定的边副本抵消展开阶乘，沿途各次配对来自同一条第二色路。至此 (1) 已在原模型上成立。

## 用一枚真实开迹根计算二阶矩

在 $x$ 固定下对 $Z$ 块作[普通实色配对](../../../ising-to-o-n/work/infrared/orientation.md#局部递推)，保留每条普通边和场腿的副本及各点配对。以下取 $0\le\ell\le h$，把场腿各自独立按 $\ell_j/h_j$ 标记，零分母时无此腿。记 $\mathcal O_i^\ell$ 为位于 $i$、所在开迹两头均带标记的全部配对，并给每个这样的根**两个方向各算一次**。沿两个方向走到两端得从 $i$ 开始的 $\pi,\pi'$。两条臂的访问数为 $k,k'$，同一开迹上的总访问数为
$$
                        m=k+k'-\delta_i .
$$
这里根配对只出现一次，途中重访仍保留。可定义
$$
  \Lambda_d=\prod_v\frac{b_{k_v} b_{k'_v}}{b_{m_v}},\qquad
  R_x(k,k')=
   \frac{\displaystyle
       \int d\bar B_k(r)d\bar B_{k'}(s)
           \int e^{V(r Z)+V(s Z)-V(Z)}\,d\omega}
        {\displaystyle
       \int d\bar B_m(q)\,\mathcal Z(qx)} ,
                                                                    \tag{4}
$$
上横线逐点归一，$d\omega$ 为 $Z_v=x_v\omega_v$ 的独立方向先验。则有
$$
 \boxed{\quad
        x_i^2\mathbb E_x(A_i^\ell)^2
         =\mathbb E_{\mathrm{pair}|x}\sum_{o\in\mathcal O_i^\ell}
                                    \Lambda_d(o)\,R_x(k,k').
       \quad}                                                        \tag{5}
$$
右端还可先取 $d=N-1$，再把 $x$ 放回。此时先对全部 $N$ 轴作配对，再只留 $Z$ 块的副本与配对给出的轨迹有相同的边缘律。事实上给出 $x$ 时两套剩余方向独立，积分 $x_v^2$ 的 $\operatorname{Beta}(d/2,(N-d)/2)$ 矩即合并两个球面分母。权 $R_x$ 仍要使用这份联合抽样中的 $x$，不能把它当作只读配对。

为核对 (5)，在 (3) 取平方后除 $x_i^2$。径向幂恰变成 $\prod_v x_v^{2m_v}$，给定 $x$ 的期望给出 (4) 分子的方向积分除以 $\mathcal Z(x)$。现从真实图标出一条两端带标记的开迹及根，沿选定方向标出它的两条臂，删去这条开迹的所有副本，留下的边与场副本不作限制。标记权和两份场腿强度给出两端的 $\ell$，选有序编号副本正好约去相应阶乘。每个访问位置上的配对已由次序指定，与 (3) 后的单路核对相同，余图的配分于是
$$
   W_\ell(\pi) W_\ell(\pi')
    \prod_v x_v^{2m_v}\,
      \frac{\int\mathcal Z(qx)dB_m(q)}{\mathcal Z(x)} .
$$
即使两枚场腿在同一点也要按不同编号抽取，零步加零步的情形也有两个方向。乘回 (4) 即得 (5)。

(5) 也允许分别取 $\ell,\ell'$，左端改成 $x_i^2\mathbb E_x(A_i^\ell A_i^{\ell'})$，右端在两个有序末腿上分别放标记。单份 (1) 不要求 $\ell\le h$，这里只用标记解释才加此限制。
