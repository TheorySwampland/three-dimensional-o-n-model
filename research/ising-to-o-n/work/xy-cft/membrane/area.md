# 薄壁上的特殊共形 Fisher 信息

**条件定理，研究推导待复核。** 在[恒定振幅整盒](../gradient/uniform.md)的三维零场自由 XY、$\beta_\chi$、W 和 U 下，令 $S_E$ 为预定可测集 $E\subset Q_L$ 上读 $\Phi+W$ 时的特殊共形 $K_e$ 得分，$L\ge2$。写 $E^{+u}$ 为最大范数 $u$ 邻域，$|\cdot|$ 为三维体积。对每个 $2\le p<\infty$ 和 $0<\theta<1$，
$$
      \|S_E\|_p\le C_{p,\theta}\left(
            L+\sum_{\substack{t=2^j,\ j\ge1\\ t\le L}}
             \sqrt{\frac{|E^{+C_\theta t(L/t)^\theta}|}{t}}\right).
                                                                    \tag{1}
$$
右侧也适用于 $E$ 上的任意固定有界线性测量加标准白噪声，常数可依赖算子范数上界。独立于真场且事先公开的随机算子可逐份使用。

特别地，设 $E$ 在 $m\ge1$ 张平面的 $w$ 邻域之并内，$0<w\le L$。对任意 $0<\epsilon<1/2$，
$$
        \boxed{\quad
          \|S_E\|_p\le C_{p,\epsilon}L\sqrt m\,(\sqrt w+L^\epsilon).
                    \quad}                                        \tag{2}
$$
故其 Fisher 信息至多 $C_\epsilon m L^2(w+L^{2\epsilon})$。平面片、立方壳和规则立方格网均可用此界。它估计给定区域本身的得分，也允许并入边沿。没有把补读区域后的增量直接压成该区域单独的得分。

## 更换标尺时保留的区域

沿用[整盒的逐级加读](../gradient/volume.md#每次升阶时换一套计划)，将[正精度表](../paths/height.md#同一张计划)在各个标尺独立取样。令 $2^J\le L<2^{J+1}$，$D_0=E$，$D_j=E^{+u_j}$，
$$
       u_0=0,\qquad u_{j+1}=u_j+8t(L/t)^\theta,
                         \qquad t=2^{j+1},\quad 0\le j<J.
$$
于是 $u_{j+1}\le C_\theta t(L/t)^\theta$，最粗的 $D_J$ 仍在 $Q_{C_\theta L}$。取 $t=2^j$ 时，在 $D_j$ 读
$$
                Y_t(z)=c\,t^{\Delta-3/2}
                         \sqrt{b_t(z/t)}\,\Phi(z)+W_t(z),
$$
各 $W_t$ 独立，$c\ge1$ 取固定值。换成 $t$ 单位后，报告在律上为该标尺的自然单位表，得分乘回 $t$。

由 $D_{j+1}$ 上的 $Y_t$ 出发，逐面加读 $D_j$ 上的 $Y_{t/2}$，再忘掉粗表。给定细计划，以粗单位计，每个正在加读的位置距粗域边沿至少 $8(L/t)^\theta$。表直径至多 $C_\theta L/t$，附加的细表前缀在各点的精度有固定上界，且不使用粗计划。因而[完整粗保护带中的根导数](../gradient/uniform.md#局部化只用于加读时刻)适用。该文用 $\sqrt{L/t}$ 作起始比较半径，此处改为 $(L/t)^\theta$，直径仍是此半径的固定幂。先裁到该半径，再逐次将半径减半到固定常数，裁剪误差按任意负幂求和，故每个位置的根导数 $T$ 在粗单位下有统一的 $p$ 阶矩。若 $L/t$ 有界，直接在固定盒中用[真实根导数粗界](../gradient/cross.md#在同一份数据上取一次微分)。这一步用的四倍环都绕正在加读的位置，不要求 $D_j$ 凸或连通。

由[逐面增量 (2)](../gradient/volume.md#两份加读的费用)及 $t$ 单位下的体积，回到原单位的增量至多
$$
                         C_{p,\theta} t\sqrt{t^{-3}|D_j|}.
$$
较粗的表在最初只付 $C_{p,\theta} L$，由[有界强度的得分](../paths/motion.md#任意测量子表)给出。遗忘为条件投影，取三角不等式即得 (1)。在 $p=2$ 时各步加读和旧得分正交，亦得到
$$
        E S_E^2\le C_\theta\left(
            L^2+\sum_{t}\frac{|E^{+C_\theta t(L/t)^\theta}|}{t}\right).
$$
最后 $c\sqrt{b_1}\ge c$，由线性压缩并补噪可读任一算子范数至多 $c$ 的表，仍用条件投影。这一推论仅传递矩界。

若 $E$ 满足平面条件，则对 $u\le C_\theta L$，
$$
                        |E^{+u}|\le C_\theta m L^2(w+u).
$$
在 (1) 取 $\theta=2\epsilon$，分别对 $t^{-1/2}$ 与 $(L/t)^\epsilon$ 作几何求和即得 (2)。
