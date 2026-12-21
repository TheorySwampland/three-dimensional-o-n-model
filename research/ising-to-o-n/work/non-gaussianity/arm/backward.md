# 从出口反读一次首达读数的损失

**研究推导，待复核。** 取[实际首达权](cost.md)的有限反射图。记 $B=G^L$ 为自由左图二点，$P_{vv}$ 为全图带一对相反标号的普通根闭迹触面概率，$K_v=C(2v-2v')$。假设图的最大度为 $\Delta$，所有边的 $T_{ij}$ 至多 $T_*$。下文的 $C_*$ 只依赖 $\Delta,T_*$。

对从 $a$ 首次走到镜面的实际权 $k$，有逐项估计
$$
 \boxed{\qquad
   0\le (Hk)_t-G_{at}
        \le C_*\sum_{v\in L} B_{av}\,P_{vv}\,G_{vt}\qquad(t\in S).
       \qquad}                                                     \tag{1}
$$
特别，取
$$
            w_v=\mathbf1_{\{v=a\}}+ C_* B_{av}\sqrt{K_v},
            \qquad D_{uv}=G_{u,v'}\quad (u,v\in L),
$$
则
$$
 \boxed{\qquad
       J_1=k^{\mathsf T}H k\le w^{\mathsf T} D w,\qquad
       F^2\le2K_x g_b\, w^{\mathsf T}D w .
       \qquad}                                                     \tag{2}
$$
第一个界只用未受随机路径削弱的二点和荷二二点。这里的 $B_{av}$ 可保留自由左侧的边界损失。把它换为全图 $G_{av}$ 也对，但在靠近镜面处可能明显变差。这一估计没有给出最后二次型在临界大盒上的量级。

## 反读的恒等式

对于平方半径 $q$ 写 $p_i=\sqrt{q_i}$，$Z(q)$ 为边强 $p_i p_j T_{ij}$ 的真空配分，$G^q$ 为该图的单位自旋二点，$U^q_{av}$ 为其中从 $a$ 到 $v$ 避开镜面的普通开迹质量，按 $Z(q)$ 归一，未乘端点半径。全图从任意 $v\in L$ 首达 $s\in S$ 的实际测度记为 $d\kappa_{v,s}(\sigma)$。其半径记为 $q=q(\sigma)$。

从任意左侧起点走至面上的有序步列，给每次离开内点 $i$ 的动作一个非负时间，各点耗时之和分别不超过一。每步乘边权 $T_{ij}$，对各次时间取 Lebesgue 积分，以剩余时间为平方半径 $q$，再乘 $Z(q)/Z(\mathbf1)$，即得 $d\kappa$。这是[实际时间密度](../speed/residence.md#确定半径的比较)的首达形式。确实，某点 $l$ 次离开前的时间总和为 $1-q_i$，单纯形体积密度为 $(1-q_i)^{l-1}/(l-1)!$，恰为[首达展开](transfer.md#首达展开)中的配对因子。终点 $s$ 尚未配对，不读它的停留时间。

对 $t\in S$ 有
$$
 (Hk)_t-G_{at}
    =\sum_{v\in L,s\in S}
      \int
        \big(\partial_{q_v}G^q_{st}\big)
                   \,p_a p_v U^q_{av}\,d\kappa_{v,s}(\sigma).
                                                                    \tag{3}
$$
先按[单份首达权](cost.md#单份首达权)写出左端，得到各条 $a\to s$ 首段上的 $G_{st}-G^{q(\gamma)}_{st}$。与[普通链的逐点损失](../../embedding/association/three-loss.md#按实际时间展开)一样，按时间积分半径导数。这次从出口 $s$ 往前读。切口位于 $v$ 的某次停留内，把该次时间分成已经读过的部分与余下部分。于是从 $v$ 到 $s$ 的后段 $\sigma$ 形成 $d\kappa_{v,s}$，半径导数按该段留下的 $q$ 计算。余下的前段仍在 $L$ 内，从 $a$ 走到 $v$，切口前时间为它的终点停留。这些前段在当前半径 $q$ 上求和，正得到 $p_a p_v U^q_{av}$。具体地，若前段在 $i$ 有 $m_i$ 次停留，按 $q_i$ 重标时间提出 $q_i^{m_i}$，沿每条边两端各给一个 $p$，并在两个外端各再给一个 $p$，恰用掉这些因子。配分比按两阶段相乘。$a=v$ 时包括零步前段，同样有两枚端点因子。按 Ginibre 单调性所有导数非负，积分次序可交换。

## 两个局部因子

以下在半径都严格正处证明
$$
 \partial_{q_v}G^q_{st}
       \le C_1\frac{G^q_{sv}}{p_v}\,G_{vt},\qquad
 p_a p_v U^q_{av}\le C_2 p_v^2 B_{av}.                             \tag{4}
$$
边界零半径集合在各条步列积分中为零测。先说明所用局部比较。任意当前图二点记为 $\widetilde G$，若当前边强为 $\tau_{ij}\le T_*$，由[二点乘积界](../../switch/background.md#定理)及单边下界有
$$
 \widetilde G_{iz}\ge \widetilde G_{ij}\widetilde G_{jz}
               \ge c\,\tau_{ij}\widetilde G_{jz}.
$$
其中可取 $c=\min_{0\le u\le T_*}I_1(2u)/(u I_0(2u))>0$，零处取连续值。另一方面，对 $v\ne z$ 先走出第一步，由普通路径展开及单调性，
$$
        G^q_{vz}\le \sum_j p_v p_j T_{vj} G^q_{jz}
                   \le (\Delta/c)\,p_v G_{vz}.
$$
末步按原图局部比较。自由诱导图同理。由于 $U^q_{av}\le G^{q,L}_{av}$，便有 (4) 第二式，$a=v$ 时用 $U^q_{vv}\le1$。这里避开质量的上界用[配分比](../../large-charge/firstsurface.md#证明与精确余项)。

对边求导，再用[复 Wick 上界](../../large-charge/feedback.md#一个指定端头的配对)抵消配分导数，得到
$$
   \partial_{q_v}G^q_{st}
        \le \sum_j \frac{p_j T_{vj}}{2p_v}
                  (G^q_{sv}G^q_{jt}+G^q_{sj}G^q_{vt}).
$$
括号第一项用原图局部比较 $T_{vj}G^q_{jt}\le G_{vt}/c$。第二项先在当前图用 $p_j T_{vj} G^q_{sj}\le G^q_{sv}/(cp_v)$，再用 $G^q_{vt}\le(\Delta/c)p_v G_{vt}$，因 $v\notin S$。这证明 (4)。

把 (4) 代回 (3) 后，剩下的首段积分恰为
$$
                   \sum_s\int p_v G^q_{sv}\,d\kappa_{v,s}=P_{vv}.
$$
这是从 $v$ 到 $v$ 的带标签闭迹，在第一次到面时切开。最后的 $p_v$ 不能省掉。于是得到 (1)，并由[普通根触面界](../../embedding/association/probe-root.md#反射图)知 $P_{vv}\le\sqrt{K_v}$。对 (1) 乘 $k_t$ 求和，右端连同主项至多为 $\sum_v w_v G_{vS}k$，反射 Cauchy–Schwarz 给出 $\sqrt{w^{\mathsf T} D w}\sqrt{J_1}$。代入[实际首达权 (1)](cost.md)即得 (2)。
