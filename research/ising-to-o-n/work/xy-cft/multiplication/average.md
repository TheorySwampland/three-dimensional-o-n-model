# 将逐点白表在每个位置只保留一枚平移窗

**原格推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。用[接近单根纪录的超三半增长](../aperture/record.md)、[全部尺度的单根界](../twoleg/complete.md)和[原格标准柱曲率](../operator/uniform.md)。取 $\chi_r=\sum_{Q_r}G_\infty(0,x)$、$g_r=(\chi_r/r^3)^{1/2}$。所用输入为标准柱曲率一致有界、某个 $1/2<\nu<3/4$ 下
$$
               g_t\lesssim g_s\lesssim (t/s)^\nu g_t
                                       \qquad(1\le s\le t).
$$
前半由[磁化率比较](../../infrared/scale.md#结论与临界点)，后半由超三半增长。这里不取全格距极限 W。将[光滑正交窗的扣初值](../sampling/window.md)改为**逐位置的平均**，保留一枚固定径向窗的全部平移，允许连续改变位置强度。

## 局部几何和报告

取 $b=8,\ H\to\infty$ 为整数，$R=bH$。用 $R$ 步作一块，中心块以零为中心，半开划分，$D(j),S(j)$ 由最大模块距离严格小于、等于 $j$ 定义。在 $Q_{8R}$ 的有限自由图上，$P$ 为中心块全部真角，$Q$ 为 $S(4)$ 上的全部真角。$\mathcal J$ 为 $D(4)$ 中除中心块以外任意子并的真角。以下估计对该有限批钉扎集一致。

取[全格平滑窗单位](../isolation/position.md#固定平滑窗) $c_H\asymp g_H$，按该文取 $\psi$，支于单位球。位置域 $D$ 为 $D(7)$ 在 $H$ 单位中的区域。置
$$
        k_i(u)=\int_{\{x:\lfloor Hx\rfloor=i\}}\psi_\ell(x-u)\,dx ,
   \qquad 0<\ell<1/10,\qquad
                   \beta(u)=\sqrt L\,a(u)/c_H ,
$$
其中 $L\ge1$ 固定，$1\le a\le2$ 为预定可测振幅，$\sum_i k_i(u)=1$。在 $D$ 上读两色独立标准白噪声加信号
$$
                  dZ(u)=\beta(u)\sum_i k_i(u)s_i\,du+dW(u).         \tag{1}
$$
逐点表的强度记为
$$
 v_i^\pm=\int_{D_\pm}\beta(u)^2 k_i(u)\,du,\qquad
 v_i=v_i^-+v_i^+\lesssim L/\chi_R,
 \qquad D_-=\{u\in D:|u|_\infty<1.8 b\},\quad D_+=D\setminus D_- .
$$
给定真角后，令 $Y^\pm$ 是两组独立的逐点报告，均值 $\sqrt{v_i^\pm}s_i$，每点另加一份标准二维高斯。定义
$$
 e_-=I(P:s_{Q_{1.65R}^c}\mid\mathcal J,Y^-),\qquad
 e_+=I(Q:s_{Q_{2R}}\mid\mathcal J,Y^+)
$$
其中外部只含本图的点。存在绝对常数 $C,c>0$ 使
$$
 \boxed{\qquad
      I(P:Q\mid\mathcal J,Z)\le
                2 e_-+e_+ + C L^C \ell^c + o_H(1) .
 \qquad}                                                          \tag{2}
$$
余量在 $L,\ell$ 固定后趋零，对 $a$ 一致。常数可依赖固定模型、窗。位置域以外不加报告。这里 $s_{Q_{2R}}$ 含 $Y^-$ 的所有信号点，$s_{Q_{1.65R}^c}$ 含 $Y^+$ 的所有信号点，均留固定余量。

## 在位置纤维内作正交分解

在每个 $i$ 各给一份独立的位置白噪声，配上信号 $\beta(u)\sqrt{k_i(u)}s_i$，记完整报告为 $Y$。每组 $i$ 分别在 $D_-, D_+$ 上取信号方向，正交补只有独立噪声，故两半等价于 $Y^-,Y^+$。合起来也等价于精度 $v_i$ 的逐点报告。另一种正交分解是在每个位置 $u$ 向单位向量 $(\sqrt{k_i(u)})_i$ 投影，得到 (1)。正交补分别按 $D_-,D_+$ 记为 $A,B$。两种分解都按颜色独立，且第二种不混合两个位置半区。

写 $d_i=E[s_i\mid\mathcal J,Y]-E[s_i\mid\mathcal J]$。用[扣除初值的条件熵 (1)](../sampling/window.md#从给定真角的预测中减去初值)，以 $\mathcal J$ 预测的正交补信号作高斯参考漂移，得
$$
 \begin{aligned}
 I(A:B\mid \mathcal J,Z)
  &\le\frac12\int_D\beta(u)^2
      E\left[\sum_i k_i(u)|d_i|^2-
               \left|\sum_i k_i(u)d_i\right|^2\right]\,du\\
  &=\frac14\int_D \beta(u)^2\sum_{i,j} k_i(u)k_j(u)
                                 E|d_i-d_j|^2\,du .                 \tag{3}
 \end{aligned}
$$
可只取各信号方向在两种分解下的投影张成的有限维子空间。由[内外两半的链式法则 (5)](../sampling/window.md#一枚局部标记)，
$$
 I(P:Q\mid\mathcal J,Z)
       \le I(A:B\mid\mathcal J,Z)+2e_-+e_+.
$$
具体地把 $(P,A)$ 与 $(Q,B)$ 的条件信息展开。给出 $A,Z$ 后 $I(P:B)$ 的条件项由 $e_-$ 控制，因内半已完整且外半全是远端的私有处理。给出 $B,Z$ 后 $I(Q:A)$ 的条件项由 $e_+$ 控制。最后给出两半后 $I(P:Q)$ 的条件项亦由 $e_-$ 控制。这里没有去掉内外交界处的信号，两个半区涉及的格点可以重合。

## 逐点预测的两项估计

一是任一当前精度不超过 $C L/\chi_R$ 的逐点报告，另给 $\mathcal J$，记 $C_{ij}$ 为 $s_i,s_j$ 的条件协方差矩阵。对 $Q_{7R}$ 内各点有与精度无关的确定表 $K_{ij}$，以及 $\gamma>1$ 使
$$
 \frac{E\|C_{ij}\|_{\rm HS}^2}{\chi_R^2}
           \le C L^C R^{-6} K_{ij},
                    \qquad R^{-6}\sum_{ij}K_{ij}^{\gamma}\le C.    \tag{4}
$$
这就是[边缘与对角同时可积 (4)、(5)](../separated/raw-touch.md#两个相邻根)丢掉回避因子。说明去掉 W 及改用有限图的输入。该文 (2) 的一阶用本图[普通桥比较](../separated/aperture.md#条件比较中的桥)再补边，由 $G_\infty(i,j)\lesssim g_R^2 (R/(1+|i-j|))^{2\nu}$ 上盖，远至 $14R$ 只多固定常数。该文 (3) 的开盒可另截在 $R/4$，只需每个根本身有完整邻域。[任意外先验下的预测高矩 (4)](../witten/lattice.md#模型与位置)所需的两尺度单位已在页首，正边界一臂由[全正边界估计](../../large-charge/arm.md#有限尺度结论)及柱曲率取得。取 $r$ 为 $R(1+L)^{-1/(3-2\nu)}$ 的固定小倍数，$\chi_r\lesssim\chi_R/(1+L)$ 即够。两处幂比较遂与该文相同，不用正规变化。未钉角距 $\mathcal J$ 的 $l$ 邻域只有 $O(lR^2)$ 点，钉住的行列取零，所得 $K$ 的 $\gamma$ 次界正由所引 (5) 取得。

二是若 $\mathcal F$ 仅用 $i+Q_r$ 外的真角和独立随机数生成，$|j-i|_\infty\le r/32$，$i+Q_{4r}$ 在图内，则
$$
              E|E[s_i-s_j\mid\mathcal F]|^2
                     \le C g_r^2 |i-j|_1/r.                         \tag{5}
$$
只需[按二幂求和 (6)](../channel/spacing.md#只按二幂求和一次)对单个自旋及其一阶差分。具体地，单镜范数 $t_h(s_i^1)$ 是镜像二点的平方根，至多 $C g_h$。所引 (5) 使一格差分的单镜范数至多 $C g_h/h$。在该文 (6) 取 $r_0$ 常数、求和幂大于 $1+\nu$，用 $g_h/g_r\lesssim(r/h)^\nu$，即得本地 $Q_{4r}$ 自由图下给定 $r$ 圈后的预测一阶范数至多 $C g_r/r$。对从 $i$ 到 $j$ 的每一格用以该处为心、半径 $\lfloor r/2\rfloor$ 的圈。本图此圈边缘由[删边比较 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)和固定比例的柱曲率界转到相应自由盒，给定圈后内核相同。望远镜及条件 Jensen 给一阶范数 $C g_r |i-j|_1/r$。[任意外角的一臂比较](../witten/lattice.md#只用单臂的有界代理)给上确界 $C g_r$，相乘即 (5)。

## 平移窗的费用

令 $\zeta=1-1/\gamma$，取 $h=\ell^{1/4}$，先取 $\ell$ 足够小。对 (3) 中 $u$ 离已钉真角不足 $2hR$ 的部分，距离在格点单位计算。只要 $k_i(u)>0$，$i$ 离这些真角就至多 $3hR$，钉住的点上 $d_i=0$。以两倍平方和上盖差的平方，积分后只需控制这些未钉行上的 $\sum_i v_i E|d_i|^2$。由[增读的创新等距](../sampling/weak.md#两次增读)，将 $v_i v_j E\|C_{ij}\|_{\rm HS}^2$ 在读完 $Y$ 的过程中积分并求和即够。由 (4) 及 Hölder，这部分至多 $C L^C h^\zeta+o_H(1)$。

其余 $u$ 处临时删去以 $Hu$ 为心、半径 $hR$ 内的所有逐点报告。用 $d_i^-(u)$ 记相应的预测变化。增读删去的报告时，凡 $k_i(u)>0$，创新中 $j$ 只在 $|i-j|_\infty\le2hR$。删法虽依 $u$，(4) 的上盖不依赖掩膜。先对这批 $j$ 求和，再用 $\int_D \beta^2 k_i=v_i$，得用 $d_i^-$ 替换 $d_i$ 的平方费用至多 $C L^C h^{3\zeta}+o_H(1)$。对同一 $u$、$k_i k_j>0$，两枚 $d^-$ 所用资料完全相同。由 (5) 用 $r=\lfloor hR/2\rfloor$，在扣除初值的两项上分别比较，得
$$
      E|d_i^-(u)-d_j^-(u)|^2\le C g_R^2 h^{-2\nu}
                                           (\ell+H^{-1})/h .
$$
故 (3) 至多 $C L^C(h^\zeta+\ell h^{-1-2\nu})+o_H(1)$。因 $1+2\nu<4$，两项都有严格正幂，证得 (2)。
