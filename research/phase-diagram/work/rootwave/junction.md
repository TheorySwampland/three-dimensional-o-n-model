# 固定一端后用两路的场腿位置约束逐键热响应

研究推导，待复核。有限球面铁磁图，$N\ge2$，作用 $\sum_{i<j}J_{ij}s_i\cdot s_j$，零场。任选一个顶点 $o$，取另两张支在其余点上的非负表 $a,b$。记
$$
                    G=\langle s_a\cdot s_b\rangle .
$$
固定 $s_o=e_X$ 后删去 $o$，其余图的真实同向场恰为 $h_i=J_{oi}$。用此图的[经线读数](meridian.md#尖锐的逐点式) $L,T,D,A_i,B_i$，令 $P=L+T$。则
$$
                  G=L+(N-1)T,\qquad
                  D=\frac{N\langle (s_a\cdot s_o)(s_b\cdot s_o)\rangle-G}
                            {N-1}.
$$
第一式因 $G$ 为标量，其余内轴条件二点都等于 $T$，后式由 $L=\langle(s_a\cdot s_o)(s_b\cdot s_o)\rangle$。取 $G>0$，定义
$$
          R_i=T\partial_i L-L\partial_i T,\qquad
          W_i=\frac{L}{P}\min_{\substack{0\le u,v\le1\\uv=T/L}}
                                         (uA_i+vB_i).
$$
$\partial_i$ 既是删点后实场偏导，也是原图的单键 $J_{oi}$ 偏导。若 $T=0$，取 $R_i=W_i=0$。

## 逐键及整颗星

任意分量数都有
$$
 \boxed{\quad
       \partial_i G=\frac G P\partial_i P-(N-2)\frac{R_i}{P},
           \qquad
       |R_i|/P\le W_i\le\frac{\sqrt{LT}}P(A_i+B_i) .
       \quad}                                                       \tag{1}
$$
因此
$$
  \sum_{i}J_{oi}
     \left|\partial_i G-\frac G P\partial_i P\right|
        \le (N-2)\sum_i h_i W_i
        \le 2(N-2)\frac{\sqrt{LT}}P D .                              \tag{2}
$$
这是对一颗星内任意有符号改动的一致误差。固定 $o$ 时误差所用的 $D$ 只读同一点的二次球谐。第一等式是二乘二消元，其余均由[两标签式 (1)、(2)](meridian.md#尖锐的逐点式)得到。若 $T=0$，没有同时触及两张表的删点后连通分量，故 $T$ 关于同面实场恒零，(1) 直接成立。

在 $N=2,3,4$，有 $\partial_i P\ge0$。确实删点后 $P$ 是活动平面上的点积。固定该平面半径后，方向有圆周 Ginibre 正关联，平面点积和场轴一点的条件均值随全部半径不减。$N=3,4$ 时另一个块只有符号或圆周，半径平方的边缘满足 FKG 格条件，用[两个条件角图](../thermal/frequency.md)中的证明即可。故
$$
         (-\partial_i G)_+\le (N-2) W_i .                             \tag{3}
$$
对于 $N\ge5$，(1)、(2) 仍成立，但不能略去平面项。

## 终点的两份边缘

设 $T,D>0$，令
$$
             p_i=\frac{h_i A_i}{D},\qquad
             q_i=\frac{h_i B_i}{D}.
$$
两者都是概率。在带外腿的实配对中给 $a,b$ 各一枚第一色标签，其余场腿在各点按 $h_i$ 的指数展开。$D$ 是限定两枚标签各自连到一枚不同的场腿的总质量，归一采用原实场配分。确实两标签互连的项恰由 $T$ 扣掉。把从 $b$ 出发的路及其场终点改用 $Y$ 色，固定此终点位置在 $i$，得到 $h_i A_i$，场腿的选择抵消阶乘。另一条路同理。因此 $p,q$ 正好是同一对路在 $b,a$ 两侧的终点边缘。即使两枚场腿在同一个格点，仍按不同标号区分。

置 $r=T/L$，记
$$
 \begin{aligned}
       E&=\{i:\min(p_i,q_i)<r\max(p_i,q_i)\},\\
       \mathcal H_r(p,q)&=
          2\sqrt r\sum_{i\notin E}\sqrt{p_i q_i}
                 +\sum_{i\in E}[\min(p_i,q_i)+r\max(p_i,q_i)] .
 \end{aligned}
$$
于是
$$
          \sum_i h_i W_i=\frac{D}{1+r}\mathcal H_r(p,q),\qquad
           \mathcal H_r(p,q)\le2\sqrt r .
$$
该式在两终点边缘相异时保留了一项改进。若支撑互不相交，$\mathcal H_r$ 恰为 $2r$。

## 同一组格点的共同温度

取周期立方盒 $J_{ij}=\beta$ 于每条最近邻边，$a,b$ 为两个不同格点。对每个 $o\notin\{a,b\}$ 分别计算上式，加下标 $o$。令 $C_{\rm end}$ 为触及 $a$ 或 $b$ 的普通边对 $\beta\,\partial_\beta G$ 的贡献，共有边只计一次。由每条其余边计两次、每条只有一端接标签的边计一次，有
$$
 \begin{aligned}
   2\beta\partial_\beta G
     &=\sum_{o\ne a,b} \frac G{P_o}
                     \sum_{i\sim o}\beta\,\partial_i P_o
           -(N-2)\sum_{o\ne a,b}\sum_{i\sim o}\frac{\beta R_{o,i}}{P_o}
               + C_{\rm end} + \mathbf1_{\{a\sim b\}}\beta\partial_{J_{ab}}G .
 \end{aligned}                                                       \tag{4}
$$
例如 $N=3,4$ 且两标签不相邻时，[原两端下界 (6)](../../../ising-to-o-n/work/phase-diagram/star.md#三应用到真实的端点导数)给 $C_{\rm end}\ge 2w(6\beta\,G_{01})G$，其中 $G_{01}$ 为最近邻点积。此时负项的绝对上界可以用 (2) 的终点边缘式。但仅逐点应用它会保留大距离的二次球谐质量，还需与 (4) 的第一项比较。没有由此证明温度导数的符号。
