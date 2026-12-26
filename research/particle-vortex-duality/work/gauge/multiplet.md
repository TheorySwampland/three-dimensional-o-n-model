# 非中性点组的相对行列式

**研究推导，待复核。** 用[全表的无质量回路](../lattice/fusion.md#逐点常数和全表公式)及[移动短弦 (5)](holder.md#停层行列式差)。目的在[板算子合并](fusion.md)中给同一个定标，适用于从未分开的标签、多个尺度的分离以及非中性表。

## 逐点定标与任意内距

整数表 $p=\sum d_i\delta_{x_i}$ 在无限对偶格上，$Q=\sum d_i$。$x_i$ 以格步计，物理位置为 $\epsilon x_i$。记长度 $l$ 的闭游走根点和为 $A_l(p)$，单个 $Q$ 荷时为 $A_l[Q]$。相位以任一整数填面的 Coulomb 通量乘 $2\pi$ 读，改变填面只差 $2\pi$ 整倍。记 $b[Q]$、$\Delta_Q=2C_Q$ 为[逐荷常数](../lattice/fusion.md#逐点常数和全表公式)，下标零时全取零。定义
$$
   \mathscr D_\epsilon(p)
        =b[Q]+\Delta_Q\log(1/\epsilon)
              +\sum_{l\ge1}\frac{A_l(p)-A_l[Q]}{l}.                \tag{1}
$$
该和绝对收敛。中性时恰为原来的 $\mathcal D(p)$。单点时恰为逐点定标除去自能后的对数。有限格上同站标签先相加，零荷删去，不会改 (1)。

若剩余不同格点的最小间距为 $r\ge1$，则
$$
 \boxed{\quad
     \mathscr D_\epsilon(p)
      =\sum_i\big(b[d_i]+\Delta_{d_i}\log(1/\epsilon)\big)
           +F_{\boldsymbol d}(\epsilon\boldsymbol x)
                         +O(r^{-1/2048}) .
 \quad}                                                             \tag{2}
$$
$F$ 为[布朗回路有限部分 (1)](../lattice/fusion.md#布朗回路的有限部分)，非中性亦可。常数只用荷数和荷量的上界，独立于最大间距。单点及空表误差为零。

## 每长度的两个比较

给任意有界个荷，$A_l$ 一致有界，且距每枚荷至少 $D\ge1$ 的根点之和至多 $C\sqrt l/D$。在[回路的远端计算 (7)](../lattice/string.md#每一回路长度的相位损失)中单根用 $C\sqrt l/d^4$，$d$ 为最近距离。在 $D\lesssim\sqrt l$ 时只需总界。局部填面避开荷即可应用该计算。若两组 $p_1,p_2$ 的组间距离至少 $D$，则
$$
   I_l(p_1,p_2):= A_l(p_1+p_2)-A_l(p_1)-A_l(p_2),\qquad
       |I_l(p_1,p_2)|\le C\min(1,l^{1/4}/\sqrt D).                 \tag{3}
$$
因交叉项由两个相位差的模的乘积控制，每个根距至少一组不小于 $D/2$，应用 Cauchy–Schwarz。

同一组内每枚荷移动至多 $R\ge1$ 格，表变成 $p'$，则
$$
               |A_l(p)-A_l(p')|
                   \le C\min(1,\sqrt R/l^{1/4}).                   \tag{4}
$$
两组相位的商只读中性短弦，故[短弦损失 (5)](holder.md#停层行列式差)在 $l\ge R^2$ 给其相位差的平方积分 $O(R/\sqrt l)$。再用 $A_l(p), A_l(p')\le C$ 及二阶三角不等式。把一组移到同点即得 (1) 的收敛。

## 从格到布朗回路的误差

令 $S=\sum_i C_{d_i}-C_Q$，$J(t)=J_{\boldsymbol d}(\boldsymbol x/\sqrt t)-C_Q$。在 (1) 的级数中扣除
$$
             \sum_{k\ge1} J(2k/3)/k .
$$
再扣除每个单荷的[逐点常数级数 (4)](../lattice/fusion.md#逐点常数和全表公式)的级数部分之和，补回总荷的级数部分。余下每个偶数长度的分子是格点的全表减各单荷，再减去对应的两倍布朗差，$Q$ 的各项已完全抵消。对 $l\le r$ 用 (3) 及[连续交叉界](../lattice/fusion.md#布朗回路的有限部分)，分子至多 $C l^{1/4}/\sqrt r$。对 $l>r$ 用[全表桥比较](../lattice/holonomy.md#定量的桥比较)，分子至多 $C l^{-1/2048}$。该速率在有界个荷下保留，因为坏球、根点近区和截断通量误差逐点相加，只多荷数常数。除以 $l$ 求和为 $O(r^{-1/2048})$。

另有
$$
     \sum_{k\ge1} J(2k/3)/k
       = F_{\boldsymbol d}(\boldsymbol x)
                     + S(\gamma_{\rm E}+\log(3/2))+O(r^{-1/4}).
$$
按[尺度变化界 (6)](../lattice/fusion.md#逐点常数和全表公式)，比较第 $k$ 项和 $[k,k+1]$ 上积分时先减去 $S(1/k-\log(1+1/k))$。$k\le r$ 时用 $|J(2v/3)-S|\le C v^{1/4}/\sqrt r$，求和只付 $C r^{-1/4}$，$k>r$ 则每项至多 $C k^{-5/4}$。补回 $[0,2/3]$ 的差额为 $O(r^{-1/2})$。合并上述逐点常数及[缩放式 (3)](../lattice/fusion.md#布朗回路的有限部分)得 (2)。

## 两组之间的系数

用 $E(p)=\langle p,G_{\mathbb Z^3}p\rangle$，置
$$
             N_\epsilon(p)=
           \exp\big(E(p)/(2c)+\mathscr D_\epsilon(p)\big),\qquad
                         c=e^2\epsilon/(4\pi^2) .
$$
若 $p_1,p_2$ 物理组间距至少 $\rho>0$，两组都在固定物理紧集内，则
$$
   \left|\log\frac{N_\epsilon(p_1)N_\epsilon(p_2)}
                             {N_\epsilon(p_1+p_2)}\right|\le C_\rho .
                                                                    \tag{5}
$$
同一对数在各标签物理位移至多 $\lambda$ 时的变化至多 $C_\rho\lambda^{1/4}$，允许组内任意重合。对 Coulomb 交叉项用[一阶格差分](green.md#粗协方差和插值)。对 (1) 的变化，所有单个总荷项抵消，只余 (3) 的交叉项变化。$D$ 取两张表的最小组间距，$R=\lambda/\epsilon$，两者按格步计。有实际移动才需 $R\ge1$。按 (3)、(4) 在 $l\le RD$ 与 $l>RD$ 分别求和，得 $C(R/D)^{1/4}$。最后，在每组任选一枚原站把本组荷并到此处。两组间距仍满足假设，位置变化有固定上界。合并后的对数由单点公式及 (2) 有界，于是有 (5)。此处无需 $p_1+p_2$ 中性。
