# 真实球面削弱后磁化的必要放大

研究推导，待复核。以下用 $d=3,4$ 的**整块**球面图作反向前缀。前缀中磁化是削弱了普通边和场后的真实 $O(d)$ 均值，不包含对角半径表的条件化。结合[投影平均](../disorder/average.md)还能把一个改幂条件传给所有 $N\ge d$。

## 真实场的微分

取任意有限的 $O(d)$ 铁磁球面图，$z=X+\mathrm iY$，纵场为 $h b_i X_i$，$h>0,b_i\ge0$。写
$$
       m_i=\langle X_i\rangle,\quad
       c_k(i)=\langle z_i^k\rangle,\quad
       A_{ij}=\langle z_i z_j\rangle,\quad A_i=A_{ii},
       \quad T_{ij}=\langle Y_iY_j\rangle,\quad
       G_{ij}=\langle s_i\cdot s_j\rangle.
$$
则
$$
 \boxed{\begin{aligned}
       &0\le h\partial_h m_i\le m_i,\qquad
           0\le h\partial_h A_{ij}\le2 A_{ij},\\
       &-\frac{d-2}{2}\,\partial_h A_{ij}
                 \le\partial_h G_{ij}\le\partial_h A_{ij},\\
       &c_3(i)\ge m_i A_i^2,\qquad A_i\ge m_i^4 .
 \end{aligned}}                                                       \tag{1}
$$
给定 $XY$ 平面的半径，余块为一或二分量。用[两块圆周比较](../disorder/charge.md#两个平面比较)的格条件，半径随场尺度增加而随机增加。角图中一次磁化、和角余弦、差角余弦乘回半径后均随半径和场不减。因此 $m_i,A_{ij},A_{ij}+2T_{ij}$ 均不减。$T_{ij}$ 可换用余块的一个分量，故不增。由 $G_{ij}=A_{ij}+dT_{ij}$ 得中间一行。第一行上界为[同号荷导数](../disorder/average.md#角模型的局部导数)，其中只用共同转动及同号 Rayleigh 的步骤适用整块球面。最后一行在给定半径时用圆周的 $C_3\ge C_1 C_2^2,\ C_2\ge C_1^4$，乘回半径后这些方向不变，再作 FKG 和 Jensen。

特别地，在任意零场图上将触及 $a$ 的各强度同时乘 $t$，其余不改。取 $i,y\ne a$，钉住 $s_a=e_X$，用[访问权](visit.md#访问)
$$
                D_a(t)=G_{iy}(t)-dK^a_{iy}(t).
$$
在这张钉住图中 $D_a=A_{iy}$，故对 $0\le v\le t$ 有
$$
     \boxed{ -[D_a(t)-D_a(v)]
          \le G_{iy}(v)-G_{iy}(t)
          \le \frac{d-2}{2}[D_a(t)-D_a(v)] . }                        \tag{2}
$$
若 $y$ 是同向场点，左侧中间的变化就是把 $a$ 处作用一起削弱时 $i$ 处磁化的变化。右侧控制的是不利方向，未假设磁化随削弱不增。对 $a=i$，削弱不会增加 $G_{iy}$，直接用 (1) 第一项。

## 整块的反向前缀

再假定图度至多 $D$，普通强度 $0\le J_{ij}\le L$，$0\le b_i\le1,\ 0<h\le1$。给各点附加 $0\le p_i\le1$，普通强度改成 $p_i p_j J_{ij}$，场强改成 $h b_i p_i$。当前表上的量写作 $m_i(p),A_i(p),c_k(p,i)$。沿用[反向前缀](../disorder/charge.md#反向前缀)的 $\mathcal L_h,\mathcal Q_i$，其中维数取 $d$，但 $\mathcal Q_i$ 的起点因子是 $h b_x$。在 $\mathcal L_h$ 一步中从 $x$ 出发只减小 $p_x$，不改其它点。写 $B(h)=\sum b_i m_i$，则
$$
  \boxed{\quad
    h(B-hB')\le C\sum_i\mathcal Q_i(m_i(p) A_i(p)),\qquad
      \mathcal Q_i(c_k(p,i))\le C_k c_{k+1}(i). \quad}                \tag{3}
$$
常数只读 $d,D,L$ 及标注的次数。第二式由该页 (8) 原证，终止处一枚新场腿正好收取 $h b_x$。非齐次不改普通局部度数估计，因可把所有场接到同一角点，各位置至多多出一条边。

说明第一式。设 $p'$ 是一步削弱，$R_h=Z(p',h)/Z(p,h)$。由 (1) 有 $|h\partial_h G_{ij}|\le2 A_{ij}$。将 $\log Z$ 在 $p_x$ 的变化沿线段积分，再沿 $h$ 微分。使用 (1) 的 $m_x$ 导数及[局部度数 (7)](../disorder/charge.md#有限荷下的局部度数)，得
$$
      |h\partial_h\log R_h|
           \le C\left[h b_x p_x m_x(p)+
                      \sum_j J_{xj}p_x p_j A_{xj}(p)\right]
           \le C A_x(p).
$$
段内磁化和同号荷可换到起点，未归一分子的非负级数随 $p_x$ 增大而增加，配分比只读局部有界作用。对[球内散度式 (11)](../disorder/charge.md#正场削弱)求导，方括号中的一换成 $b_x$。写 $D_x(p)=m_x(p)-h\partial_h m_x(p)$，由乘积法则得
$$
                  D_x(p)\le C A_x(p)m_x(p)
                                     +(\mathcal L_h D)(p,x).
$$
原页的阶乘尾允许迭代至余项消失。乘起点权 $h b_x$ 后求和即得 (3)。

## 同阶序列

取 $N=d=3$ 或 $4$，齐次三维偶周期图，逆温在正紧区间，$M=u^5\to0$，并设
$$
          h\asymp u^{11},\qquad h(M-hM')\ge c u^{16}.
$$
固定 $i$，将 $\mathcal Q_i$ 以 $m_i(p) A_i(p)$ 改权再归一。对任意 $\epsilon>0$，在该概率至少 $1-\epsilon$ 的一部分上，
$$
       \boxed{\quad m_i(p)\asymp u,\qquad
                    A_i(p)\asymp u^4,\qquad c_3(p,i)\asymp u^9 .
                \quad}                                             \tag{4}
$$
这里是从 $m_i(\mathbf1)=u^5$ 真正放大了 $u^{-4}$ 阶。令 $p^l$ 为每一步之前的表，$a_l$ 为这一出发点。用 $D_{a_l}(p)$ 记将场边接至共同的 $y$ 后以 $i,y$ 为端点的 (2) 读数，则同一部分上
$$
       \sum_{l:\ a_l\ne i}
           \frac{D_{a_l}(p^l)-D_{a_l}(p^{l+1})}
                      {m_i(p^l)}
                         \ge \frac{8}{d-2}\log(1/u)-C_\epsilon.     \tag{5}
$$
所有分子非负。这里左侧没有改动其它步的场强。

确实，由平移和 (3)，改权总质量至少 $c'u^{16}$。用 $m=m_i(p),A=A_i(p),D=c_3(p,i)$，则
$$
      \mathcal Q_i(A)\le C u^{15},\qquad
      \mathcal Q_i(D)\le C u^{20}.
$$
用 (1) 得 $m A\le A^{4/5}D^{1/5}$，Hölder 将总质量从上估为 $C u^{16}$。改权概率下 $u/m$ 及 $D/(u^4 m A)$ 的均值皆有界。后者至少是 $A/u^4\ge(m/u)^4$，于是得到 (4)。最后沿真实前缀逐步用 (2) 及 $\log v\le v-1$，在 $a_l=i$ 时该步对数增量非正，其余步以上式差商乘 $(d-2)/2$ 控制。将 $\log(m_i(p)/M)\ge4\log(1/u)-C_\epsilon$ 代入即得 (5)。

## 只需低维块有任意严格改幂

假设某个固定的 $d\in\{3,4\}$ 及 $2\le p_*<4$ 满足如下条件。在三维齐次偶周期图的每点给任意 $0\le w_i\le1$，强度为 $J_{ij}=\beta w_iw_j$，同向场为 $h w_i$，其中 $\beta$ 固定，$0<h\le1$。若有只读 $d,\beta,p_*$ 的 $c>0$ 使这些 $d$ 维球面图都满足
$$
                       A_i\ge c m_i^{p_*},                         \tag{6}
$$
则对同一 $\beta$ 和每个固定 $N\ge d$ 有
$$
  \boxed{\qquad
     \beta\in\mathcal D_N\quad\Longrightarrow\quad
           M_\infty(h)\gtrsim h^{1/(2+1/(p_*+1))}.
          \qquad}                                                   \tag{7}
$$
若 $N=d$，另一项充分条件是仅对所有上述 $w$ 有 $m_i(w)\le C M(h)^\alpha$，其中 $M$ 取同一有限周期图未削弱的均值，$\alpha>1/5$。此时 (7) 的分母可换成 $2+\alpha$。

事实上取 $\delta=1/(p_*+1)$，在整块前缀上由 $D\ge m A^2\ge c m^{p_*+1} A$ 得
$$
        m A\le C A^{1-\delta}D^\delta .
$$
对 $N>d$，先给定各点沿包含场轴的 $d$ 维子空间的投影半径 $r_i$，读条件球面时 $b_i=r_i$，前缀后 $w_i=r_i p_i$，所以 (6) 的图类没有扩大。对 (3) 用上述插值和 Hölder 得条件上界 $C\sum_i c_3(i)^{1-\delta}c_4(i)^\delta$。撤去半径条件时，[全方差式](../disorder/average.md#在当前场强下平均)只使 $h(B-hB')$ 变小。各 $c_k(i)$ 的条件均值至多为原 $N$ 维相应矩的常数倍。这里不需要 $d$ 维角谐波有径向单调性，给定其余半径后，本点读数在 $r_i\ge1/2$ 上与本点半径置一的值一致可比，在其余处有相同的上界。这由[有限荷的局部度数](../disorder/charge.md#有限荷下的局部度数)沿单点强度在 $[1/2,1]$ 积分，以及未归一分子的非负展开得到。$\Pr(r_i\ge1/2\mid r_{\ne i})$ 一致离零。故可乘回 $r_i^k$ 再平均，只损失常数。

再用原模型的同号荷矩上界和 Hölder，得 $h(M-hM')\le C M^{3+\delta}$。若用 $N=d$ 的另一项条件，则直接在 (3) 中提出 $C M^\alpha$，余下 $\mathcal Q_i(A_i)\le C M^3$。按[周期盒与二分](../disorder/average.md#周期盒与二分)即得两项结论。条件 (6) 尚未证明，现有[四次幂](../inequality/harmonic.md)只给 $p_*=4$。
