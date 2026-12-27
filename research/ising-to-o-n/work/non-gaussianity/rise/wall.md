# 增长的钉集迫使活动响应在中间距离转移

**研究推导，待复核。** 三维、零场、最近邻单位球面，$N=3,4$，偶周期磁化率端点取原温度周期热力学极限。用[活动点平方权](reverse.md)的 $p=9/8$、两窗 $w,f$、普通桥、$q_s,h_s,W_i,I_t,V$ 及 $A$。不要求 W。下面在同一条真实桥上按
$$
                 d\nu(t,\gamma)=A^{-1}h_t^2\,d\ell_t\,
                                        d\mathbb P_{wf}(\gamma)
$$
选择一枚时间。假定某列上
$$
                       A\ge R^{-1/8+\alpha},\qquad \alpha>0 .
                                                                    \tag{1}
$$
若所有列都不满足 (1)，则对长度 $\asymp R$ 的独立均匀高度 $b$，首次入面活动点的远窗响应满足
$$
       \Pr\{G_{q_{\sigma_b}}(y_b,f)>R^{-9/16+\epsilon}\}=o(1)
                                                                    \tag{2}
$$
（$b$ 取自分隔两窗的带）。事实上在本次入步的 $q_{\sigma_b}(y_b)=1$，停留超过 $1/2$ 的条件概率有统一正底，见[首达报告](../harmonic/infinite.md#非爆炸与局部访问)。在这次停留上 $h_t$ 与入步值固定倍可比，见[一星比较](../harmonic/ceiling.md#真实到达及停留)。每个访问只对应一个高度，因而高度均值的二次矩至多 $C A/R$。这里先取体积极限，支撑在带上方的终窗保证实际首达。即使只把 (1) 的右端削到足以给 $A\le R^{-c}$ 的程度，也能越过[首越的半幂门槛](../harmonic/spacing.md#转成首达点的必要上冲)。

## 结论

对固定时间 $t$ 及整数 $d\ge2$，设
$$
    D_s=\bigcup_{\substack{t\le u\le s\\
                      |I_u-I_t|_\infty\le d}}
                      \{I_u\text{ 及其全部邻点}\},\qquad
              M_s=M_{D_s}^{q_s}(f),\qquad s\ge t .
$$
这里[同向钉住](pin.md#一批钉住的位置)使用单位长度，连已消耗过的中心也钉到单位长度。集合只用截至 $s$ 的资料。$M_s$ 在加点时只可能向上跳。微分只计开停留内的连续变动。

在 (1) 的列，给定任意固定 $0<\eta<1$，存在 $\delta\in(0,\eta)$、$\zeta>0$，使任意确定的 $2\le d\le R^\delta$ 都有
$$
 \boxed{\begin{gathered}
    M_t\ge c h_t,\qquad
    M_T+\int_{s>t:\, |I_s-I_t|_\infty\ge R^\eta}
                                 |d_s M_s|\le R^{-2\zeta}h_t,\\
    \int_{s>t:\, d<|I_s-I_t|_\infty<R^\eta}
                   (-d_s\log(M_s+R^{-\zeta}h_t))_+
                            \ \ge\ \tfrac12\zeta\log R .
 \end{gathered}}                                                   \tag{3}
$$
后两项同时成立的 $\nu$ 概率至少为 $1-O(R^{-c'})$。可同时选对数多个预定 $d$。特别可以要求 $d=\lfloor R^\delta\rfloor$，从而必须在离活动点达到一固定正幂的区域中支付对数变化。对选中的固定点本身，[远处估计 (1)](reverse.md#平方权与相对变化)则把全部此类距离上除以 $h_t$ 的变差压至零。

### 初值与末值

第一个停留和出步的[单点界](terminal.md#事件概率还能带到哪一档)给
$$
        h_t\le C\left(f_{I_t}+\sum_{v\sim I_t}G_{q_t}(v,f)\right).
$$
涉及的根全在 $D_t$，故由[钉住的上盖](pin.md#一批钉住的位置)得第一项。加点时的单调性由[同向场的序](../../center-plane/twoblock.md#两个有序测试)先在新点取趋于无穷的场，再补外部长度差得到。按对真图的局部改权传到热力学极限即可。

先固定大常数 $B$。用 $Q'=Q_{R^B}$，$p_*=q_T$。对每个 $u\in V$ 定义
$$
           b_u=\sum_{|v-u|_1\le2}\left(f_v+G_{p_*}(v,f)\right).
$$
按[末值的二次可积性](reverse.md#起端和末端的二次可积性)同一证明，
$$
                         \mathbb E\sum_{u\in V} b_u^2
                                  \lesssim_* R^{-1/8}.
$$
只把原来的邻点换成两步内的点。固定两步的新增腿同样可用[指定配对移步](../returnpath/offset.md#按指定配对移动一步)。由[钉壁的边界和 (3)](pin.md#一批钉住的位置)，
$$
              M_T\le C\sum_{\substack{u\in V\\|u-I_t|_\infty\le d}} b_u .
$$
因此
$$
              \mathbb E\int_{I_t\in Q'} M_T^2\,d\ell_t
                                \lesssim_* d^6 R^{-1/8}.              \tag{4}
$$
每个方向至多 $C d^3$ 项，$W_i\le C\log R$ 的截断同所引稿。除以 $A$ 后即为 $M_T/h_t$ 在该处的二阶矩。

在 $\nu$ 下 $I_t$ 在 $Q'$ 外的概率可取成任意负幂，只要 $B$ 足够大。事实上 $h_t\le C\|f\|_1$，按所引稿中 $\mathbb E W_i$ 的外档界求和即可。在更大的一座 $Q''=Q_{R^{B'}}$，取 $\sigma$ 为出盒与寿命之先。$\Pr_{wf}(\text{出盒})\lesssim R^\lambda R^{-B'}$ 由[触面上界](../twoplane/cut.md#跨盒桥)及滑动红外成立，这里 $\lambda=15/8$。对 $I_t\in Q'$ 的平方权，其总量在 $\mathbb P_{wf}$ 的二次矩至多为 $R^{C(B)}$，同样由 $W_i$ 的二阶矩。故 $B'$ 可取得使 $\nu$ 下全路未留在 $Q''$ 的概率也是任给负幂。以下上估正积分时只须在 $\sigma$ 以前，未以留盒事件去改变条件律。

### 远处变差

在 $s>t$ 且 $j=I_s\notin D_s$，用[场的无对数加强 (2)](../../../../phase-diagram/work/turn/pin.md#钉住一批点)，或[带对数的版本 (3)](pin.md#一批钉住的位置)。于是
$$
   |d_s M_s|\le C h_s\,
      \mathbb E\left[
        \sum_{u\in D_s}\sum_{v\sim u} G_{p_*}(j,v)
                    \ \middle|\ \mathcal F_s\right]d\ell_s .
                                                                    \tag{5}
$$
确实 $U_j^0(v,f)=2 G_{q_s}(j,f)\mathbb E_s G_{p_*}(j,v)$。$j\in D_s$ 则导数零。因此用 $h_t\,d\ell_t$ 乘上 (5)，只在 $t<s<\sigma$、$|I_t-I_s|_\infty\ge R^\eta$ 上积分，再取一次均值，右边可去掉条件期望。此时才能放大成全部 $u\in V$ 距 $I_t$ 至多 $d$ 的情形，每个 $u$ 给距离至多二的有界份末图腿。

用[远处核 (3)](reverse.md#对数时间上的远处核)的证明，距 $u$ 两步的末图腿到 $j$ 的核在 $|j-u|_\infty\ge R^{\eta/2}$ 时仍有算子范数 $O(R^{-\xi})$，按 $V\cap Q''$ 的普通计数测度，也不要求逆余量。$\xi$ 在 $B',\eta$ 及任给负幂的例外预算后选定。将 $h_s\,d\ell_s$ 按所在点合并，其二范数至多
$$
         \left(\max_{i\in Q''} W_i
                  \int h_s^2\,d\ell_s\right)^{1/2}.
$$
早时刻同理，但还须与半径 $d$ 的盒指标卷积，二范数至多增加 $C d^3$ 倍。因此
$$
       \mathbb E\int_{0\le t<\sigma}h_t\,d\ell_t
          \int_{\substack{t<s<\sigma\\|I_s-I_t|_\infty\ge R^\eta}}
                               |d_s M_s|
                 \le C d^3(\log R)R^{-\xi} A+R^{-5} .                \tag{6}
$$
选取例外预算时可先用 $d\le R$、$h_s\lesssim\|f\|_1$ 和 $\sum_{i\in Q''} W_i$ 的四次矩。取 $\delta<\min(\alpha/12,\eta/4,\xi/6)$，再取 $\zeta$ 充分小。(4)、(6) 和 Markov 不等式给 (3) 次项。最后考虑 $\log(M_s+R^{-\zeta}h_t)$。从初值到末值至少下降 $\zeta\log R-O(1)$，跳跃非负，远处的连续变差至多 $R^{-\zeta}$，距离不超过 $d$ 的位置没有连续变化。即得末项。

这里有意使钉集只随**看过的**位置增长。钉满几何盒时边界腿不再靠近真迹，不能直接套 (6)。目前还没有将 (5) 在 $d<|I_s-I_t|_\infty<R^\eta$ 上的小量化推广到 (3) 的全部尺度，尤其走到新外点时可能刚好挨着先前的钉集。
