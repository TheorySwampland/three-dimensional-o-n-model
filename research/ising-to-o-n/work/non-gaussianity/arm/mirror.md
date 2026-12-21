# 把荷二移到未削弱的一侧

**研究推导，待复核。** 沿用[反读首达](backward.md)的有限反射图，$a,x$ 在 $L$，$b$ 在 $R$。写
$$
      H_{ij}(u)=C(2u-i-j),\qquad K_{uv}=C(2u-2v).
$$
本页不再用 $H$ 表示镜面二点矩阵。对 $x\to a$ 触面的 $H_{ab}(x)$ 质量 $F$ 有
$$
 \boxed{\quad
 F \le H_{ab}(x')
        + C_*\sum_{v\in L} B_{av}
            \left(P_{vv}H_{vb}(x')+ G_{vb} K_{v x'}\right).
 \quad}                                                            \tag{1}
$$
$B=G^L$，$P_{vv}$ 为单份普通根闭迹触面概率，可用 $\sqrt{K_{vv'}}$ 上界。$C_*$ 仅依赖最大度 $\Delta$ 与边强上界 $T_*$。这一次不平方 $F$，且把起点附近 $x,a$ 的距离从主项中移走。$x'$ 与 $b$ 之间的距离在应用时仍需考虑。

## 先反射未削弱图

对任意 $s\in S$，
$$
                       H_{sb}(x)\le H_{sb}(x').                     \tag{2}
$$
按[折叠后的标记换向](../../sector/marked.md#两个核)，折叠右半，$\eta$ 保持两边方向，$\alpha$ 给右边反向。两种方向在左内点都平衡，带上相应外腿，镜面只需 $\eta$ 平衡。输入在 $\alpha$ 中有三枚正腿 $x,x,b'$，均匀配对到镜面为止，三条各自都必通面。只翻转两枚 $x$ 的 $\alpha$ 迹，保留 $\eta$，按原有编号可逆，得到输出的部分配对。若 $b'=x$，仍用标号指定翻转的两个端头。镜面内边和面上负标签 $s$ 始终可以不动。这证明 (2)。

从 $a$ 先读首段 $\gamma\to s$，用[单条首段的两个公式](rank.md#单条首段的方向可以反过来)。只对 $F$ 恢复全图，用 (2) 后再减去 $H_{ab}(x')$ 的原式，得到
$$
 F-H_{ab}(x')
    \le\sum_s\int (H_{sb}(x')-H^{q(\gamma)}_{sb}(x'))\,
                                 d\kappa_{a,s}(\gamma).
$$
不能直接对每一张已削弱的图套用 (2)。从 $s$ 反读，用[反读恒等式 (3)](backward.md#反读的恒等式)的同一时间拆分，右端等于
$$
 \sum_{v\in L,s\in S}
      \int \big(\partial_{q_v} H^q_{sb}(x')\big)
                    p_a p_v U^q_{av}\,d\kappa_{v,s}(\sigma).
                                                                    \tag{3}
$$
这里 $q=q(\sigma),\ p_i=\sqrt{q_i}$。$x',b$ 都没有被削弱，因此不用对端点半径求导。

## 保留两枚同址正腿

对边 $vj$ 求导时，在每个方向上只指定新出现的**正端头**配对。配到同一条边的负端头时与配分导数抵消。由[指定端头上界](../../large-charge/feedback.md#一个指定端头的配对)，写 $H^q_{ij}=H^q_{ij}(x')$，得
$$
 \partial_{q_v} H^q_{sb}
    \le \sum_j\frac{p_j T_{vj}}{2p_v}
         \left(G^q_{sv}H^q_{jb}+G^q_{bv}H^q_{js}
              +G^q_{sj}H^q_{vb}+G^q_{bj}H^q_{vs}\right).
$$
这样两枚正腿一直留在 $x'$。在任意当前图上，若边强为 $0<\tau\le T_*$，则总正荷至多二的中性 $P$ 满足
$$
             \tau\, C(P+v-j)\le C_* C(P).                          \tag{4}
$$
这是[有界电荷的局部换位](../../embedding/energy.md#有界电荷的局部换位)带回边强的形式。该处证明中有 $\sum_k |k|p_k\le C(2,2T_*) Z(P)$，故先将删边展开的导数乘以 $2\tau$，再用 $I'_k(t)=k I_k(t)/t+I_{k+1}(t)$，无需固定正的边强下限。零强边直接略去。

此外 $v\ne b,x'$，故对 $H^q_{vb}$ 先从 $v$ 走一步再恢复原图，用 (4) 得 $H^q_{vb}\le C_* p_v H_{vb}(x')$。对二点同理。由[反读的两个局部因子](backward.md#两个局部因子)，$p_a p_v U^q_{av}\le C_* p_v^2 B_{av}$。从而
$$
 \big(\partial_{q_v} H^q_{sb}\big)p_a p_v U^q_{av}
  \le C_* B_{av}
       \left(p_v G^q_{sv} H_{vb}(x')
               +G_{vb} p_v H^q_{vs}\right).
$$
具体地，第一、四项在原图用 (4) 把 $j$ 移到 $v$，保留带 $s$ 的当前图因子和 $p_v$。第二、三项在当前图用 (4) 把带 $s$ 的因子中 $j$ 移到 $v$，用掉 $p_vp_j T_{vj}$，再从带 $b$ 的因子取回 $p_v$。

代入 (3)，第一个含 $s$ 的因子按首达积分给出 $P_{vv}$。第二个有精确式
$$
         \sum_s\int p_v H^q_{vs}(x')\,d\kappa_{v,s}(\sigma)
                           =K_{v x'} .
$$
确实在 $C(2x'-2v)$ 中指定一枚 $v$ 的负腿走至镜面，必然到达，另一枚留在 $v$，带一个 $p_v$。于是得到 (1)。本页没有将两项求和误差统一吸收到主项。
