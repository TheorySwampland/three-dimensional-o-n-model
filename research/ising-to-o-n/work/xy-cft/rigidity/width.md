# 真实速度的高峰有二分之一次的宽度下界

**研究推导，待复核。** 不要求无非磁荷或磁秩条件。沿三维临界自由 XY 的整条对数格长轴，取[真实散度](../copy/speed.md) $b(t)=A_{e^t}$，$H_\nu(t)=\sup_{s\ge t_0}e^{-\nu|t-s|} b(s)$。另记
$$
             R(t)=\sup_{s\ge t_0} e^{-\sqrt{|t-s|}} b(s),\qquad
             B(t)=\int_t^\infty R(s)^2\,ds.
$$

## 可以共用的一份包络

$R\ge c_\nu H_\nu$ 对每一固定 $\nu>0$ 成立。它连续，$R(t+h)\le e^{\sqrt{|h|}}R(t)$。若 $R$ 恒零，由[磁矩速度](../copy/speed.md#实际磁坐标)已得收敛，以下取 $R>0$。有 $R(t)\to0$，$B(t)\to0$，且对充分小的任一固定 $\nu>0$，
$$
 \int_t^\infty H_\nu(s)^2 ds\le C_\nu B(t),\qquad
 B(t)\le C_\nu\int_t^\infty H_\nu(s)^2 ds
                        +C R(t)^2\log^2(e/R(t)).                    \tag{1}
$$

确实只看 $s\ge t$ 的源时，对每个 $t+[j,j+1]$ 用 $H_\nu(t+j)$ 上盖 $b$，再以可和核 $e^{-\sqrt{|j|}}$ 作离散卷积即可。由[平方和](../equator/global.md)及 $H_\nu$ 的单位长可比性，所得平方积分由 (1) 右方的第一项上盖。对 $s<t$ 的源，在 $t+u$ 处的贡献至多为 $\min(R(t),C e^{-\sqrt u})$，因为 $b$ 有共同上界。把平方在 $u\ge0$ 上积分给余项。$R(t)\to0$ 由 $b(t)\to0$ 即知。

## 一段的费用

令 $0<\lambda\downarrow0$，$J=[l,u]$ 是有限时间段，$R(l),R(u)\le\lambda$，$A=\max_J R$。假定
$$
      l\to\infty,\qquad A/\lambda\to\infty,\qquad
              \log(e/A)=o(l^{\xi/2}).
$$
$\xi$ 是[实际格长](../copy/speed.md)的截断指数，可以取任何共同的更小正数。则
$$
                  \boxed{\qquad
      \liminf\ A^{-3/2}\int_J R(t)^2\,dt>0 .
                   \qquad}                                         \tag{2}
$$
特别 $|J|\ge c A^{-1/2}$。只用真实矩阵的一次导数，不需假设二阶误差可以再求导。

反证时取子列使 (2) 中的比例趋零。可取 $d\to\infty$ 充分慢，使 $A/d>\lambda$ 且比例乘上 $d^2$ 仍趋零。取达到 $A$ 的时刻周围 $R>A/d$ 的连通分支闭包 $I$。于是
$$
     |I|\le d^2 A^{-2}\int_J R^2=o(A^{-1/2}).
$$
$I$ 的端点均取 $A/d$，且 $\sup_I b=A$。最后一句因 $I$ 外源在其内任意点的贡献不超过相应端点处的贡献，内部源本身至多 $A$，无需假定 $b$ 连续。

把 $I$ 两边各加 $\tfrac14\log^2(e/A)$，这点长度为 $o(l)$。在 $I$ 内 $\int R=o(A^{1/2})$，两端的加长段上 $R\le C\sqrt A$。由[单个磁矩的速度界 (1)](../copy/speed.md#实际磁坐标)以及 $R\ge c_\nu H_\nu$，加长段内每份固定互离矩的振荡趋零，格点误差的积分也是尾小量。因而取子列后整段一致趋向某个 $P\in K$。这里用固定矩确定场和[全部聚点不动](../equator/global.md)，未对变化着的 $P$ 预设统一谱隙。

使用此 $P$ 的[完整三次矩阵方程 (1)](../extended/matrix.md#结论)。在 $I$ 内，局部指数 $\nu'>0$ 可由该方程选定，$\sigma=o(A)$，因为两端有对数平方余量且 $\log(e/A)=o(l^{\xi/2})$。写 $S=D_*$，则
$$
        v'=-S v+e,\qquad S^{\mathsf T}=S,\qquad
        \|S\|\le C,\quad |e|\le C A^2,\quad |S'|\le C A .
$$
又 $|v|\le C A$，两端 $|v|=o(A)$，且 $\sup_I |v|\ge c A$。确实该方程的局部包络 $H_{\nu'}$ 由 $C_{\nu'}R$ 上盖，同时至少为 $b$。若本处三次层为空，直接与最后一项矛盾。

置 $z=|v|^2$，$p=\langle Sv,v\rangle$，则几乎处处
$$
         z'=-2p+O(A^3),\qquad
         p'=-2|Sv|^2+\langle S'v,v\rangle
                                +2\langle Sv,e\rangle\le C A^3 .
$$
取 $z$ 的内点最大处 $t_*$。$p$ 连续，对 $z'$ 的公式在该点左右短段积分，得 $|p(t_*)|\le C A^3$。若 $p$ 大正，左邻域 $z$ 严格下降，若大负，右邻域 $z$ 严格上升，均不可能。故向右到 $I$ 的末端有
$$
             z(t_*+h)\ge z(t_*)-C A^3(h+h^2).
$$
由 $|I|=o(A^{-1/2})$，末端 $z$ 仍至少为 $c' A^2$，矛盾。该论证也表明，在上述反设中使 $z$ 下降一定比例前，必须先走至少 $c A^{-1/2}$ 的时间。不同于只取固定个单位的峰宽，本估计使用了全物理速度以及对称矩阵的同一变化式。
