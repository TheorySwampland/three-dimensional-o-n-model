# 用一列普通磁化率节点排除上指数超过三半

**研究稿，待复核。** 三维最近邻临界自由 XY，假设全部磁场子列极限满足四点 Wick 条件 W。用[平台上的单臂](step.md)的 $X_r,g_r,p_r,t_r,a_r,H_r(\delta)$。所有半径取二进。以下条件只涉及原格点普通磁二点，允许有任意长的磁化率平台及纯接触子列。

## 一个判据

设有无界递增节点列，满足以下三项。节点间距可以任意。

1. 对任意两个节点 $S<T$，有 $X_S/X_T\lesssim(S/T)^\gamma$，某个固定 $0<\gamma\le2$。
2. 对任意相邻节点 $S<T$，有
$$
                    X_r\lesssim X_S+(r/T)^2 X_T\quad(S\le r\le T).
                                                                    \tag{1}
$$
3. 对每对相邻节点，取 $D$ 为 $T\sqrt{X_S/X_T}$ 向上取整至二进后再与 $S$ 取大。在 $\log(D/S)\to\infty$ 的每列上有[平台中段的磁二点条件 (2)](step.md#一段磁化率平台能否造成单臂的幂次下降)，此处中段指 $S,D$ 之间。也允许该文末尾的光滑源或次幂误差版本。

则
$$
                \boxed{\qquad p_+=\limsup_{r\to\infty}\log_r X_r
                                      \le 3/2.\qquad}               \tag{2}
$$
应用见[正质量混合](resolvent.md)。本页不假定 $b_r\lesssim p_r$，且 $\gamma$ 可任意小。第三项的定量速度仍是附加条件。

## 节点与平台末端

用第一项和 (1) 把较小半径插入，可得任一节点 $T$ 有 $X_r/X_T\lesssim(r/T)^\gamma$ 对所有 $r\le T$ 成立。由[舍去小固定内盒](record.md#先用普通臂归一)，$g_T\asymp a_T$。对相邻节点 $S,T$，由滑动红外 $X_T/X_S\lesssim(T/S)^2$，有
$$
  D\asymp T\sqrt{X_S/X_T},\qquad
    X_D\asymp X_S,\qquad
    g_D\gtrsim (T/D)g_T\asymp X_S/D^3
$$
其中用了[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。所以 (1) 的左段 $S,D$ 满足[平台条件 (1)](step.md)。右段由[单臂相对损失 (1)](arm.md#按磁化率付费)得
$$
                t_D/t_T\lesssim_\epsilon(T/D)^\epsilon
                                  \quad(\epsilon>0).                \tag{3}
$$

固定小的 $\zeta>0$。取 [平台判据 (3)](step.md#必须先有历史损失)中按 $\zeta/4$ 选出的 $\kappa$。固定 $0<\delta<\min(\kappa,\gamma/4,1/2)$，写 $\rho=3-\delta$。给定有限常数 $B\ge1$。若 $H_S(\delta)\le B$，则对相邻节点，在 $S$ 与 $\log(T/S)$ 均充分大时有
$$
                         t_S/t_T\le(T/S)^{\zeta/2}.                \tag{4}
$$
确实，若 $\log(D/S)\to\infty$，平台判据给 $t_S/t_D<(D/S)^{\zeta/4}$。若它有界，行列式给 $t_S/t_D\lesssim D/S$。再用 (3) 取 $\epsilon=\zeta/4$ 即得，两个门槛可依赖 $B$。

## 历史最大值可以移到节点

记 $F_r=r^\rho p_r$，$H_T(\delta)=\max_{u\le T}F_u/F_T$。先说明若 $H_u(\delta)=1$，则
$$
                       X_s/X_u\lesssim(s/u)^{\delta/2}
                                         \qquad(s\le u).           \tag{5}
$$
取 $\lambda=3-\delta/2$。对任一 $s\le u$，选 $v\le s$ 最大化 $v^\lambda b_v$。由[合格壳 (3)](../../embedding/association/residence-power.md#结论)
$$
          b_s\le(v/s)^\lambda b_v\lesssim(v/s)^\lambda p_v
                       \le (u/s)^\rho p_u .
$$
又由该文 (1) 有 $p_u\lesssim\max_{s\le u}(s/u)^\lambda b_s$。所以最大化的 $s$ 至少为 $cu$，且 $b_s\gtrsim p_u$。对 $s/2$ 用刚得的上界，以荷二轴向对数凸性推到 $u$ 得 $b_u\gtrsim p_u$，同[普通纪录的末步](record.md#再恢复大端的二荷)。故 $u$ 二荷合格于 $\lambda$，所引合格壳给出 (5)。

对于起始节点 $S_0$ 和任一更大的节点 $T$，
$$
       H_T(\delta)\le C_1\max(1,H_{S_0}(\delta))
                   \max_{\substack{S_0\le V\le T\\ V\ {\rm 节点}}}
                                              F_V/F_T .             \tag{6}
$$
取 $u\le T$ 达到历史最大值。如果 $u\le S_0$ 已够。否则取相邻节点 $S<U$ 使 $S<u\le U\le T$。若 $u/S$ 在固定门槛以内，由 $p_u\le p_S$，有 $F_u\lesssim F_S$。否则，由 (5) 可将 (1) 的第一项吸收，得 $X_u\lesssim(u/U)^2 X_U$。用[单臂相对损失 (1)](arm.md#按磁化率付费)于 $u,U$，
$$
 \frac{p_u}{p_U}\lesssim_\epsilon
        \frac{a_u}{a_U}(U/u)^\epsilon
                   \left(\frac{u a_u}{U a_U}\right)^{1/2}
             \lesssim_\epsilon (U/u)^{1+\epsilon}.
$$
取 $\epsilon<\rho-1$ 得 $F_u\lesssim F_U$。这证明 (6)。常数 $C_1$ 只付在实际最大处，不随相邻区间数增长。

## 从一个足够大的节点向后推

反设 $p_+>3/2$，原先的 $\zeta$ 取小于 $\min\{\gamma/4,p_+-3/2\}$。由 (1)，$p_+$ 也在节点子列上取得。确实，若对某个 $a\in[3/2,2]$ 所有大节点有 $X_T\le T^a$，(1) 即给全部大半径 $X_r\lesssim r^a$。因此有任意大的节点 $S_0$ 在节点上刷新 $X_S/S^{3/2}$ 的纪录。再用 (1) 插入中间半径，$S_0$ 对全部向内半径满足 $3/2$ 的幂界。由[普通纪录 (3)](record.md#先用普通臂归一)，这些节点 $H_{S_0}(\delta)\le C_0$，其中 $C_0$ 固定。

现说明可取 $B$ 与随后充分大的 $S_0$，使全部后续节点 $H_T(\delta)\le B$。若已知从 $S_0$ 到 $T$ 以前的节点均满足这个界，则对任意节点 $S_0\le V<T$，
$$
                        t_V/t_T\le C_2(T/V)^\zeta .                 \tag{7}
$$
**常数 $C_2$ 可取与 $B$ 无关。** 取充分大的固定整数 $M$，使长度超过 $M$ 的相邻节点步可用 (4)，允许 $M$ 和 $S_0$ 的下限依赖 $B$。从 $V$ 起每次向前走 $M$ 格内不超过 $T$ 的最远节点，若没有就走至下一节点。短步的 $t$ 比由[固定倍率改进 (4)](arm.md#两种端点)有独立于 $M$ 的上界 $C_*$，只要求 $S_0$ 足够大。步数至多 $2\log(T/V)/M+2$。取 $2\log C_*/M<\zeta/2$，再计入长步，(7) 中可用 $C_2=C_*^2$。

于是 $F_V/F_T\lesssim (V/T)^{\gamma-\delta-\zeta}$，常数不依赖 $B$。代入 (6)，得到 $H_T(\delta)$ 的固定上界。先选 $B$ 大于该上界与 $C_0$，再按刚才的规则选 $M,S_0$，即由归纳证成。特别 (7) 可一直用到无穷。

最后 $t_T\gtrsim_{S_0}T^{-\zeta}$。由 W 的[荷二次幂判据](../../large-charge/chargecriterion.md)及[普通单臂平方和](../../xy-threshold/dormant/residence.md#盒和与检测)，$T^{3/2}p_T\le T^{o(1)}$。故
$$
                   X_T\asymp T^3p_T/t_T\lesssim T^{3/2+\zeta+o(1)}
$$
在节点上成立，与 $p_+>3/2+\zeta$ 矛盾。
