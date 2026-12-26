# 任意有限圆周图二点亏损的标记核上界

**研究推导，待复核。** 有限铁磁 XY 图，内部点集 $D$，内边强 $L_{ik}\ge0$，外边强也任意非负，外点方向各自固定。用 $+$ 表示把外角全换成零的图。取 $i,j\in D$，记
$$
    G_{ij}=\langle v_i\cdot v_j\rangle_+,\qquad
    g_{ij}=\langle v_i\cdot v_j\rangle,\qquad
    m_i=\langle v_i^1\rangle_+ .
$$
$K_{ij}$ 为[全部内部有限路的标记核](sweep.md)，用实际外角，路访问一个内点时也削弱其外边。$K^+_{ij}$ 才是对齐图的核。则
$$
 \boxed{\quad
   0\le G_{ij}-g_{ij}
           \le 4\sqrt{2K_{ij}m_i m_j}+2 m_i m_j .
 \quad}                                                            \tag{1}
$$
对任意外角的混合仍可用，右侧的 $K$ 换成实际混合平均。下文把[径向差的似然式](../interface/escape.md#两条路径)改写在有限图上，给外逃部分留出费用。这里没有对任意外角给 $K$ 一个独立于图的上界。

## 同一份路径的两种结束

给各内点取平方半径 $t_i\in[0,1]$，写 $q_i=\sqrt{t_i}$，外点取 $q_k=1$。边强改为 $L_{ik}q_i q_k$。用 $Z_+(t),Z(t)$ 记两图配分分别除以各自未改时的配分，令
$$
    G_i(t)=q_i q_j\langle v_i\cdot v_j\rangle_{+,t},
      \qquad g_i(t)=q_i q_j\langle v_i\cdot v_j\rangle_t ,
$$
也对 $i$ 为外点使用。令 $J_{ik}=L_{ik}/2$。在内点有
$$
   \partial_{t_i}(Z_+ G_i)
       = Z_+\left[\mathbf1_{i=j}+\sum_k J_{ik}G_k\right] ,          \tag{2}
$$
另一图同理。这是[球面递推](sweep.md#消去余项)在二维的微分形式，也可沿圆周切向分部积分验证。$i=j$ 时 $G_i=t_i$，由配分导数直接得到。

从 $t=\mathbf1$ 开始，对 (2) 一次将 $t_i$ 向下积到零，第一项结束，两点配完。第二项带一步 $i\to k$ 和积分 $J_{ik}\,dt_i$，把降低后的整张表带到下一步。到达外点时用该处的 $G_k(t)$ 结束，不再往下递推。每条路最后乘当时的 $Z_+(t)$。内部结束部分为 $2K^+_{ij}$，由[球面积分的访问次数权](subspace.md#球面积分与首出)即得。外部结束质量记为 $E_{ij}$。它非负，因对齐图的所有方向二点非负。上述迭代可完全展开。固定有限图时配分比有界，前 $l$ 跳的积分域包含于总消耗至多 $|D|$ 的单纯形，故未结束项可用常数倍的 $(|D|\max_u\sum_v J_{uv})^l/l!$ 控制。

因此
$$
          G_{ij}=2K^+_{ij}+E_{ij},\qquad 0\le E_{ij}\le m_i m_j .   \tag{3}
$$
最后的上界由[实向量场协方差 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)沿两根轴分别应用。实际外角图也有相同的内部结束公式，给 $2K_{ij}$，对它不需要外部结束项非负。

## 按配分比停下

令
$$
     V=\log(Z/Z_+),\quad F_i=G_i-g_i,\quad
         a_i=\partial_{t_i}\log Z_+,\quad b_i=\partial_{t_i}\log Z .
$$
[逐荷比较](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)给 $|g_i|\le G_i$，也给 $a_i\ge b_i$。后者只需把配分导数写成相邻点积的非负组合，外边项用相应的单点上界。故 $V$ 从零开始随每次消耗不减。取 (2) 的差并换成几何平均配分，内点上有
$$
 \begin{aligned}
    \partial_{t_i}\big(\sqrt{Z_+ Z}\,F_i\big)
     &= \sqrt{Z_+Z}\left[
        \sum_k J_{ik} F_k-\tfrac12(a_i-b_i)(G_i+g_i)\right]\\
     &\le \sqrt{Z_+Z}\sum_k J_{ik} F_k .
 \end{aligned}
$$
固定 $H>1$。在上述积分递推中，若 $V$ 在一段消耗中首次达到 $\log H$，就截在这里，保留该处的未展开函数。对未遇到此门槛的历史，内点半径耗完的端值为零，只有外点结束保留端值。每个保留项上
$$
            \sqrt{Z_+ Z}\,F_k\le2\sqrt H\,Z_+ G_k .
$$
把右边的 $Z_+G_k$ 依 (2) 继续展开，恢复对齐图中的完整历史。若最后在外点结束，其总质量至多 $E_{ij}$。若最后在内点结束，途中必已遇门槛，最终的 $Z_+(t)\le Z(t)/H$。同一路的其余步权与结束项均相同，故这部分至多 $2K_{ij}/H$。于是
$$
           G_{ij}-g_{ij}
                    \le 2\sqrt H\left[E_{ij}+2K_{ij}/H\right].
$$
这里对内部和外部结束分别计费，避免对实际外角的外部项作正性假设。令 $\sqrt H=\max(1,\sqrt{2K_{ij}/E_{ij}})$，端点取极限，再用 (3) 得 (1)。

## 三维 XY 的直接必要条件

在三维最近邻 XY 的零磁化点，若某一全格 Gibbs 态 $\eta$ 在固定边 $ij$ 上有 $d=\pi(v_i\cdot v_j)-\eta(v_i\cdot v_j)>0$，则在 $Q_R$ 内限定路径的标记核满足
$$
             K^{Q_R}_{\eta}(i,j)\ge c d^2 R^{2\kappa}
                           \qquad(R\ge R_0(d,i,j)) .
$$
这里 $\kappa>0$ 是[同向磁化的指数](../interface/stiffness.md#结论)。给定外角后应用 (1)，由 Cauchy 合并标记核，逐条路平均回 $\eta$ 即可。对齐图的 $G_{ij}$ 至少为 $\pi$ 对应值。异态必在某一边有这样一个亏损，见[最近邻读数的恢复](../../../ising-to-o-n/work/continuity/state.md#平移不变-gibbs-态)。故[标记核无穷](sweep.md#不均匀圆周图)在这里有了有限盒增长速度。
