# 激活三或四根轴的一次条件输运

**研究推导，待复核。** 任意度数至多固定 $b$ 的有限零场铁磁球面图，分量数 $N\ge5$，边 $J_{ij}\ge0$ 的每点总强度至多 $B$。真实律记为 $\mu$。固定二维平面 $P$，再取 $Q\subset P^\perp$，$\dim Q=q=1$ 或 $2$。以下不对真实 $P$ 半径表假设格条件。使用[单点倾斜的熵界](../allowance/entropy.md)、[两个方向的转动](../allowance/turn.md)和[条件角高矩](../anisotropy/clock.md)。

令 $W=P\oplus Q$，$K_W$ 表保留 $\Pi_{W^\perp}s_i$ 全表、对其余坐标在原律中重抽一次的概率核。记
$$
 t_i=|\Pi_W s_i|^2,\qquad x_i=\frac{|\Pi_P s_i|^2}{t_i},\qquad
 r_i=|\Pi_P s_i|,\qquad l_i=\log r_i .
$$
有限熵下零长度为零测。给定保留表后 $t$ 已定，余下的单位自旋 $\omega_i=\Pi_W s_i/\sqrt{t_i}$ 是 $d=2+q$ 分量模型，边为 $J_{ij}\sqrt{t_i t_j}$。记此条件模型加上 $H\sum_i X_i$ 时的磁化为 $M_i(t,H)$，$X_i$ 为 $\omega_i$ 在 $P$ 内一根固定轴的坐标。这里用的是**单位自旋场**，不是先给全图加上齐次场再给定长度。

## 结论

取有限点集 $S$，$n=|S|\ge1$，$0<\delta\le1$，$0<H\le H_0$，$L\ge1$。在 $S$ 上定义有向代价
$$
              c_\delta(a,b)=\sum_{i\in S}(l_i(a)-l_i(b)-\delta)_+ .
$$
对任意 $\nu\ll\mu$，令
$$
             D_W(\nu)=D(\nu\Vert\mu)-D(\nu K_W\Vert\mu)
$$
并假定右侧两项有限。存在 $\nu,\nu K_W$ 的耦合，保持 $W^\perp$ 完全相同，满足
$$
 \boxed{\begin{aligned}
 E c_\delta(a,b)
   &\le C L H^{-2}D_W(\nu)+C n e^{-cL}
                         +C E_\nu\sum_{i\in S}\Phi_\delta(M_i(t,H)),\\
 \Phi_\delta(v)
   &=\exp\left(-\frac{c\log^2(1/v)}{1+\log(1/\delta)}\right),
   \qquad 0<v\le1 .
 \end{aligned}}                                                  \tag{1}
$$
允许改为 $c_\delta(b,a)$ 并重选耦合。所有常数只读 $B,N,b$。右侧最后一项只读保留表，其期望也可用 $\nu K_W$ 计算。

## 逐份保留表的证明

给定 $t$，$x$ 在真实未加场的条件模型下有格条件。密度是逐点 $\operatorname{Beta}(1,q/2)$ 乘两块的符号或角配分。单点条件密度与先验之比有统一正上下界，因为出边总强度不超过 $B$。给定整个 $W^\perp$ 后，$x_S$ 的边缘仍有这两项性质。这里没有在放开 $W^\perp$ 之后继续使用格条件。

对给定保留表后的两份 $x_S$ 条件律，分别用[倾斜后的单向费用](../allowance/entropy.md#返回耦合)，以 $\pm u\sum_{i\in S} x_i$ 为两端倾斜，$u=c_0 H^2$。条件模型在整个图中施加单位场 $H$，方向分别放在 $P,Q$ 中，所得 $x_S$ 边缘分别在上述上倾斜之上和下倾斜之下。由[同向场比的导数](../allowance/turn.md#两个方向的场)，局部新增项在 $P$ 方向至少给 $c H^2$，在 $Q$ 方向反取变量 $1-x_i$ 即可。采用单位场避免在小 $t_i$ 上支付 $1/t_i$。

在带场两端之间用该文的双块旋转。写 $u_i(x)=\log(x_i/(1-x_i))$，令 $m_i$ 为起点时给定整张 $x$ 后 $P$ 圆周的单位纵向均值。该文速度界 (3)–(4) 及每点总强度界给
$$
       0\le u_i(0)-u_i(\pi/2)\le
                       C\Big(H+\sum_jJ_{ij}\sqrt{t_i t_j}\,m_j\Big).
 \tag{2}
$$
可直接用起点本点场与邻点单位均值的和作为上盖，因为第一圆周的全部边和场在转动时只降，另一因子一致有界。

将 (2) 的邻点项改由本点的 $M_i(t,H)$ 控制。真实 $d$ 分量条件模型给
$$
 J_{ij}\sqrt{t_i t_j}\, M_j(t,H)\le C M_i(t,H),
 \qquad M_i(t,H)\ge cH .
$$
确实先给定各点的纵轴绝对值 $b_i$ 及其正交补方向，令 $\sigma$ 为纵向符号，$\kappa_{ij}=J_{ij}\sqrt{t_it_j}$。按 Griffiths，
$$
 b_i\langle\sigma_i\rangle_b
    \ge b_i\langle\sigma_i\sigma_j\rangle_b\langle\sigma_j\rangle_b
    \ge c\kappa_{ij} b_i^2 b_j\langle\sigma_j\rangle_b .
$$
给定 $b$ 的其余点后，$b_i$ 落在 $[1/2,1]$ 的条件概率有正底，而 $b_j\langle\sigma_j\rangle_b$ 随 $b_i$ 不减。一维正关联即可去掉 $b_i^2$，再积分得邻点比较。单点用 $b_i\langle\sigma_i\rangle_b\ge b_i\tanh(Hb_i)$ 即可。

对每个二次幂 $k$，在固定 $t$ 下按起点的带场条件表平均，[条件角高矩 (1)](../anisotropy/clock.md#结论)及其无易轴 $A_j\le M_j^2$ 给
$$
       E[m_j^{k^2}\mid t]\le C k^{(d-2)/2}
                                   (C\sqrt k\,M_j(t,H))^k .
$$
乘以 $(J_{ij}\sqrt{t_it_j})^{k^2}$，先将边强除以 $1+B$ 使其不超过一，剩余 $k$ 次边强用以上相邻均值比较。故 (2) 的右侧除以某个固定常数后，其 $k^2$ 次矩至多是 $C k^{(d-2)/2}(C\sqrt k\,M_i(t,H))^k$。按[取整矩阶](../allowance/turn.md#费用)以 $\delta$ 为门槛得到 $C\Phi_\delta(M_i)$，低矩阶时直接用第一矩。最后 $\log r_i=(\log t_i+\log x_i)/2$，第一项在两表相同，第二项随 $u_i$ 递增且导数至多 $1/2$。粘合各比较并按保留表积分，条件熵链式给出 $D_W(\nu)$。由有限维最优输运的可测选取，或先用截断的有限分箱再取极限，得到 (1)。反向交换两份条件律即可。
