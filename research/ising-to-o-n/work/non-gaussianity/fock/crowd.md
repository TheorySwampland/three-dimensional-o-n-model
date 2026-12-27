# 用四枚互离二荷去掉两枚二荷的二次增长

**研究推导，待复核。** 这是[角场平均](align.md#两点的一次比较)的一个补充。纵场放大到 $\lambda$ 时，若两枚横向二荷的代价已经增长到 $O(\lambda^2)$，仅按距离分壳就不能从角比较得到消失。下面只须四枚互离横向二荷的代价也为 $O(\lambda^2)$。

## 同一份半径上的估计

给定有限铁磁球面图的三根实轴，分成单独的 $X$ 和带实场 $\lambda Y(g)$ 的圆 $(Y,Z)$，$g$ 是非负窗，$\lambda\ge1$。三轴可以只是原图的一部分，其余轴可以另带场。都读含实际半径的 $\sqrt2$ 倍实坐标。给出这两块各自的逐点半径和其它坐标后，两块独立。下面用帽号表示按这份条件积分。令
$$
  K_{ij}=\widehat E X_iX_j,\quad
  L_{ij}=\widehat E Z_iZ_j,\quad
  v_i=\lambda^{-1}\widehat E Y_i,\qquad
  R_{ij}=\lambda^{-2}\widehat E(Y_iY_j-Z_iZ_j).
$$
$K$ 是零场符号核，$L$ 是带场圆的横向核。$R_{ij}$ 是在该圆中另开两条普通桥 $i\to g,\ j\to g$ 的指定质量，保持所有场腿在余图上，因而非负。令
$$
         B_{ij}=K_{ij}L_{ij},\qquad
         D_{ij}=K_{ij}R_{ij},\qquad
         C_{ij}=K_{ij}v_i v_j .
$$
$C$ 逐项非负且半正定。由[角比较 (2)](align.md#两点的一次比较)，逐项有
$$
    0\le C_{ij}-D_{ij}
          \le\min\{2\lambda^{-2}B_{ij},
                              c\lambda^{-1}\sqrt{D_{ij}B_{ij}}\}.    \tag{1}
$$
还满足
$$
       B_{ij}B_{kl}\le
            \widehat E\big[(X_iZ_i)(X_jZ_j)(X_kZ_k)(X_lZ_l)\big] .
                                                                    \tag{2}
$$
确实，$X$ 块用 Ising 的第二 Griffiths 不等式。对带场圆，按 $Z$ 轴平方振幅条件化，余下是两张独立的符号图。振幅律对逐点偏序满足 FKG。其相对乘积 Beta 测度的密度是两个 Ising 配分的乘积。令 $r_i$ 为 $Z$ 轴所占的平方比例。每一配分对数在相异 $r_i,r_j$ 的混合偏导都非负，因为耦合为同一侧振幅的乘积，场为非负数乘 $Y$ 轴振幅，同一块的一阶导数同号，配分的交叉项由第二 Griffiths 给出。再按连续性包括零半径，参见[两块振幅](../../os/vector/cluster.md#振幅单调差与正链权)。$Z_i Z_j$ 和 $Z_k Z_l$ 的条件均值都随 $r$ 增大，先在 $Z$ 符号内用第二 Griffiths，再用振幅 FKG，便得 (2)。

## 选一对小胞

考虑固定紧盒中的格点，空间格距 $1/R$。取确定性点权 $w_i\ge0$。以 $\mathcal E$ 表对半径和其它资料的有限正测度积分，可以依赖 $R,\lambda$，要求 $\limsup_R\mathcal E[1]$ 一致有界。下式的 $d$ 是最大模距离与 $1/R$ 的较大值。设 $3/2<\sigma<2$，$\eta>0$ 充分小使 $\gamma=3-3\sigma/2-\eta/2>0$。要求对二进距离档
$$
 \begin{aligned}
   \mathcal E\!\sum_{r\le d(i,j)<2r} w_iw_j D_{ij}
                       &\lesssim r^{3-\sigma-\eta},\\
   \mathcal E\!\sum_{r\le d(i,j)<2r} w_iw_j B_{ij}
                       &\lesssim \lambda^2 r^{3-2\sigma}.
 \end{aligned}                                                       \tag{3}
$$
这里只须在每一固定 $\lambda$、固定 $r$ 的格距上极限有给定的统一常数。在先对格距取限时，另须两行同时对所有距离档成立，允许常数依赖 $\lambda$。再要求对每一固定 $\epsilon>0$，
$$
      \limsup_R\mathcal E
           \sum_{\min d\ge\epsilon}
              w_iw_jw_kw_l B_{ij}B_{kl}
                               \le C_\epsilon\lambda^2,             \tag{4}
$$
其中最小值取四点的六个点对。于是
$$
       \boxed{\qquad
         \lim_{\lambda\to\infty}\limsup_R
             \mathcal E\sum_{i,j}w_iw_j(C_{ij}-D_{ij})=0 .
               \qquad}                                               \tag{5}
$$

以 $A(E,F)$ 简写带 $w_iw_j$ 的矩阵 $A$ 在两集合上的求和，$\Omega$ 是全盒。先按 (1) 的平方根界及 (3) 作 Cauchy，得
$$
   \limsup_R\mathcal E\!\sum_{d(i,j)\le c_0\delta} w_iw_j C_{ij}
                       \lesssim_{c_0}\delta^\gamma,\qquad
   \limsup_R\mathcal E C(\Omega,\Omega)\lesssim1 .
$$
固定 $\lambda$ 时先依允许依赖它的常数舍去底部小档，再以统一常数求和。以边长 $\delta$ 的半开立方胞分盒，先去掉胞指标最大模距离至多二的全部胞对，代价 $O(\delta^\gamma)$。

对每份半径，在余下胞对中取使 $B(E,F)$ 最大的一对 $E_*,F_*$。若已无余项则不用取。删去至少有一端与 $E_*,F_*$ 之一的胞指标最大模距离至多一的胞对。被删项的 $(C-D)$ 代价至多为固定常数个
$$
           C(E,\Omega)
                \le C(E,E)^{1/2} C(\Omega,\Omega)^{1/2}
$$
的和，因 $C$ 半正定且逐项非负。即使 $E$ 依赖半径，$C(E,E)$ 仍由上面的全体近对之和支付，故此步总价在上极限至多 $O(\delta^{\gamma/2})$。

最后每个未删对满足
$$
         B(E,F)^2\le B(E,F) B(E_*,F_*)
                        \le\sum_{\min d\ge\delta/2}w_iw_jw_kw_l B_{ij}B_{kl}.
$$
由 (4) 及 Cauchy，各对未删时的 $B$ 代价在上极限至多 $C_\delta\lambda$，由 (1) 的第一界即得 $O_\delta(1/\lambda)$。固定 $\delta$ 时胞对只有有限个，先送 $\lambda$ 再送 $\delta$ 即得 (5)。
