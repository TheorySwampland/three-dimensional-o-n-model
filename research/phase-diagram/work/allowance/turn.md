# 真零场半径表的两端倾斜与逐点余量

研究推导，待复核。三维最近邻，$N=3,4$，$m_*(\beta)=0$，无需假定磁化率发散。把坐标分为 $P,Q$ 两块，每块维数一或二。记 $a_i=|\Pi_P s_i|^2$。在任意有限点集 $S$ 上，$\lambda$ 是真实零场平移不变态 $\pi$ 的 $a$ 表边缘。采用[单点倾斜和对数坐标](entropy.md)的 $\lambda_{\pm t},u_i$。有常数 $c,C>0$ 使对任意 $0<t,\delta\le1$，存在耦合 $a^+\sim\lambda_t,\ a^-\sim\lambda_{-t}$，满足
$$
 \boxed{\qquad
       \sup_{i\in S}\mathbb E(u_i(a^+)-u_i(a^-)-\delta)_+
              \le C\exp\left(-\frac{c\log^2(1/t)}{1+\log(1/\delta)}\right).
         \qquad}                                                      \tag{1}
$$
同一耦合可用于全部 $\delta$。常数可依赖 $\beta$。不要求 $S$ 的几何或稀疏性。

## 两个方向的场

可以先在充分大的偶环面上计算。令 $r_i=\sqrt{a_i},\ v_i=\sqrt{1-a_i}$。取单位轴 $X\in P,Y\in Q$，选 $H>0$ 小。外场 $H X$ 施加在全图，半径平方律记为 $\xi_X$。由两块的格条件及 Ginibre，
$$
               \lambda_t\preceq (\xi_X)_S,\qquad
               (\xi_Y)_S\preceq\lambda_{-t}
                        \qquad (t\le c_0 H^2).                       \tag{2}
$$
这里 $\lambda$ 先取周期边缘。确实在全表上，场引起的对数配分增量对 $a_i$ 的导数至少为
$H\langle X_i\rangle_{a,H}/(2a_i)\ge c_0 H^2$。后一界只保留本点的场，前一界中略去的部分是非负键强乘场引起的角二点增量。即使只在 $S$ 上施加 $t\sum a_i$ 的单点倾斜，密度比仍递增。交换两块给另一方向。

在场 $H(\cos\phi\,X+\sin\phi\,Y)$ 下，用[真实球面旋转的条件速度](../enhancement/weak.md#旋转一座盒的整套场)，从 $\phi=0$ 转到 $\pi/2$。一块为一维时角图换成符号，偶幂光滑性和条件独立相同。速度为
$$
       \dot a_i=-2\langle X_i\rangle_a\langle Y_i\rangle_a,\qquad
       -\dot u_i=2\,\frac{m_i^P}{r_i}\frac{m_i^Q}{v_i},
$$
其中 $m_i^P,m_i^Q$ 是条件单位方向均值。沿途 $a_i$ 不增。

对符号和圆周均有
$$
             m_i^P/r_i\le H+\beta\sum_{j\sim i}r_j m_j^P .
                                                                      \tag{3}
$$
对符号可把非负场接到共同点，展开高温图，在从 $i$ 去该点的简单路上只留第一步，以原图二点上估剩余图的和，即得。具体将带源奇偶边集的一个首边删掉，剩余奇偶集连相邻点与共同点，乘回原边的双曲正切。圆周时先给定全部 $c_j=|\cos\theta_j|$，用同一符号式，乘 $c_i$ 后以 $c_i^2\le1$ 上估，再平均。第二块同样。

至少一块是圆周，不妨取为第一块。由 (3)，第二因子一致有界，第一因子可用起点 $\xi_X$ 的 $H+\beta\sum_{j\sim i}m_j^P$ 控制，因该块所有长度及场均不超过起点。若第二块是圆周则用终点。故有
$$
        0\le u_i(0)-u_i(\pi/2)
                   \le C\left(H+\sum_{j\sim i}m_j^{\rm circ}\right)
                   \le C'.
                                                                      \tag{4}
$$
这里每一个圆周读数都取同一端点。式 (4) 同时控制极小的本块长度与极小的互补长度。

## 费用

在该端点只有一根轴加齐次场，由[条件角高矩 (1)](../anisotropy/clock.md#结论)及其 $A_j\le M_j^2$，对二的幂 $k\ge1$ 有
$$
       \limsup_{\Lambda}\mathbb E (m_j^{\rm circ})^{k^2}
             \le C k^{(N-2)/2}(C\sqrt k\,H^\alpha)^k
$$
其中 $\alpha>0$ 来自[零磁化点的小场界](../sampling/sparse.md#任意点集上的全自旋输运)，周期上极限用压强到 $2H$ 的割线即可。取 $H=\sqrt{t/c_0}$。当 $\log(1/t)\ge C_1(1+\log(1/\delta))$，取不超过 $c_1\log(1/t)/(1+\log(1/\delta))$ 的最大二次幂，$c_1$ 足够小、$C_1$ 足够大。由 (4) 和 Markov 得到 (1) 的上界。若该条件不成立，目标右边可能仍然很小。此时直接在 (4) 用 $k=1$ 得 $C H^\alpha$ 的费用，缩小 (1) 中的 $c$ 即可。

粘合 (2) 中的随机序，正部费用只会下降。对固定 $S,t$ 在周期上取联合弱极限，边缘为所需的两份倾斜，非负费用可由下半连续性或有界截断传递。小 $t$ 范围之外用任意耦合的单点对数矩即可。
