# 余面上任意位置的一条细缝

**原格定理，研究推导待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 用[盒和单位 (1)](../twoleg/design.md#单步的原格输入)，记 $X_r\asymp r^3 a_r^2$。取全格自由态，$\Pi$ 表示时间零平面，各字母也表示对应的真角。本文全用经典条件信息。沿用[稀疏双孔](../cofinal/slit.md#两组都稀疏时)的思路，借平移不变性消去例外缝。无需 W 或尺度平均。

## 交点的代价

对 $1\le r\le R$ 及[固定张数图上的任意预读](square.md#先测任意面片后的经典费用) $J$，有固定 $\lambda>0$ 使
$$
          I(Q_r:Q_{2R}^c\mid J)\lesssim(r/R)^\lambda .             \tag{1}
$$
这里半径仍为格单位。先证 $r\ge\sqrt R$，$8r<R$。在 $u=r,R$ 各用一次[辅助报告 (4)](../twoleg/ramp.md#辅助报告与一次分隔)，取 $N_u\in[N,2N]$ 使 $u/N_u$ 为二幂，$N$ 大，$r\ge(2N)^{1+2\sigma}$。两份报告 $Y_u$ 用独立噪声，只读 $Q_{2u}\setminus Q_u$ 中离 $J$ 至少 $c u N^{-3\beta}$ 的点，精度 $v_i\le C N^C/X_u$。真角条件可以无限，先截断并保留确定候选区上的参数平均，再用条件鞅，见[先分隔再投到磁表](../armmotion/subsequence.md#先分隔再投到磁表)。由链式法则及小表是 $Q_R$ 的私有处理，
$$
 \begin{aligned}
 I(Q_r:Q_{2R}^c\mid J)
   &\le I(Y_r:Y_R\mid J)
       + I(Q_r:Q_{2R}^c\mid J,Y_r)+ I(Y_r:Q_{2R}^c\mid J,Y_R)\\
   &\le I(Y_r:Y_R\mid J)+C N^{-\xi}.
 \end{aligned}
$$
在两表精度各自乘 $t,s\in[0,1]$ 后，记相应条件协方差矩阵为 $C_{ij}$，$i$ 属于小表，$j$ 属于大表。[高斯微分及两个开盒的估计](../separated/raw-touch.md#两个相邻根)给
$$
 2I(Y_r:Y_R\mid J)=
      \int_0^1\!\!\int_0^1\sum_{i,j}v_i v_j E\|C_{ij}\|_{\rm HS}^2\,dt\,ds,
 \qquad
 \|\|C_{ij}\|_{\rm HS}\|_1\lesssim a_R^2,\qquad
 \|\|C_{ij}\|_{\rm HS}\|_4\lesssim N^C a_r a_R .
$$
一阶界用[普通桥 (2)](../separated/aperture.md#条件比较中的桥)，两根距离与 $R$ 可比。四阶界在两根分别取半径 $\lfloor c u N^{-C_0}\rfloor$ 的开盒，$C_0$ 固定足够大，$c$ 足够小。两盒不相邻，各自避开 $J$ 和另一表，盒内每点精度乘本盒的 $X$ 有界。公开两盒外全部真角后，两根的联合预测分解，单根预测的八阶范数由[匹配预测 (4)](../witten/lattice.md#模型与位置)及[尺度比 (1)](../twoleg/design.md#单步的原格输入)至多 $C N^C a_u$。若半径不到一，公开该根并用有界性即可。收回外角用 Jensen，再减两预测的乘积。

由 Hölder，二阶矩至多 $C N^C(a_R^2)^{2/3}(a_r a_R)^{4/3}$。精度和的乘积至多 $C N^C/(a_r a_R)^2$，故
$$
                  I(Q_r:Q_{2R}^c\mid J)
                  \lesssim N^C(a_R/a_r)^{2/3}+N^{-\xi}.
$$
取 $N=(R/r)^\tau$，$\tau>0$ 充分小，由 $a_R/a_r\lesssim(r/R)^{d_-}$、$d_->1/2$ 得幂次。若 $N$ 不够大，用[固定比上界 (2)](square.md#先测任意面片后的经典费用)。$r<\sqrt R$ 时将 $r$ 扩至 $\lceil\sqrt R\rceil$，至多把幂次减半。平移中心及实半径取整只改常数。

## 稀疏双孔

以下距离均用格距 $1/R$ 的物理单位，$R\to\infty$。设 $J\subset\Pi$，其补集在任一单位方片内至多有 $o(R^2)$ 点，余项对方片一致。$U,V$ 是补集中任意两组，间隔至少 $b>0$，$U$ 的直径至多 $L<\infty$。则
$$
                         I(U:V\mid J)=o(1).                         \tag{2}
$$
不要求两组的并等于补集。将 $U$ 分成固定数目的小片，每片能放进一座半径为 $c_b$ 的立方体，$V$ 在其二倍之外。按链式逐片证明，之前的小片并给 $J$ 后稀疏性仍然成立。

在一片上用[辅助报告 (4)](../twoleg/ramp.md#辅助报告与一次分隔)，先固定 $N$ 大，将报告记作 $Y$。剩余信息至多 $CN^{-\xi}$，而报告位置到 $J$ 有正物理间隔，只依赖 $N,b$。每个面点到 $J$ 的物理距离一致趋零，否则漏读固定正面积。因此 $Y$ 离整面亦有固定正距。分成正、负两表 $Y_+,Y_-$，给定 $\Pi$ 后两表独立，从而
$$
 I(U_{\rm 片}:V\mid J)\le C N^{-\xi}+ I(\Pi:Y\mid J)
          \le C N^{-\xi}+\sum_{\pm} I(\Pi:Y_\pm\mid J).
$$
对每张表，最后一项为 $o_N(1)$。确实，在同侧取固定有界大盒包含该表，保留一半离面距离。按格平移可使小片中心在原点附近。大盒上精度 $T_N/X_R$ 的全白表可私有加工出原表，$T_N$ 固定。沿任意反例列，在 $1/a_R$ 单位取磁收敛子列。由[两侧增长 (1)](../armmotion/subsequence.md#两个原格指数)与位置比较，满足[匹配报告的幂上盖 (1)](../pressure/matched.md#结论)，故可用[整份有噪未来 (5)](../separated/aperture.md#整份有噪未来的预测)。若按格胞常值大盒取白表，取整时包含所有所需格胞即可。最后送 $N\to\infty$，得 (2)。

## 同一条缝的多次平移

设 $H\subset\Pi$，$W\subset H$ 在一段长度至多 $L$ 的直线段的 $h$ 邻域内，$h\to0$。取 $A\subset W$，且 $\operatorname{dist}(A,H^c)\ge b>0$。允许以上各集、方向随格距任意变化。则
$$
                     \boxed{\quad I(A:H^c\mid H\setminus W)=o(1).\quad}       \tag{3}
$$
$H^c$ 总指面内补集。$W$ 的其它部分可到达 $H^c$ 附近。

取任意固定 $m$，沿直线法向在 $[0,b/8]$ 内选 $m$ 个等间距的不同位移，向量取最近格向量。以 $A_i,H_i,W_i$ 表示平移后的三组点。$H_0=\bigcap_{i=1}^m H_i$ 包含所有 $A_i$ 且留有 $b/2$ 的余量。$W_i'=W_i\cap H_0$ 两两有正距，下界可依赖 $m$。把 $H_i\setminus H_0$ 内的已知条件并给远端，再扩大远端，得
$$
 I(A:H^c\mid H\setminus W)
   = I(A_i:H_i^c\mid H_i\setminus W_i)
   \le I(A_i:H_0^c\mid H_0\setminus W_i').
$$
记 $J_0=H_0\setminus\bigcup_j W_j'$，$J_i=J_0\cup\bigcup_{j<i}A_j$，$D_i=(H_0\setminus W_i')\setminus J_i$。由两种次序展开，
$$
 I(A_i:H_0^c\mid H_0\setminus W_i')
   \le I(A_i:H_0^c\mid J_i)+I(A_i:D_i\mid J_i,H_0^c).
$$
第二项由 (2) 为 $o_m(1)$，因为所有未读点都在 $m$ 条细带上，$D_i$ 只在别的带上。第一项求和得到 $I(\bigcup_i A_i:H_0^c\mid J_0)\le C_{b,L}$，这是[逐片经典界 (2)](square.md#先测任意面片后的经典费用)，总直径和余量与 $m$ 无关。故 (3) 的上极限至多 $C_{b,L}/m$。送 $m\to\infty$ 即证。

若 $W$ 落在固定有限条线段的缩小邻域内，(3) 仍成立。先把重合的支撑直线合并，划去各直线交点的 $\epsilon$ 邻域。余下的每条直线部分同其它线段有正隙，按链式逐条展开。对当前部分取一个小的固定厚度邻域作新 $H$，使之位于原 $H$ 内且不碰其它线段的细带。把新 $H$ 外的旧条件及已读部分并给远端，应用单线的 (3)。最后按点加入交点的 $\epsilon$ 邻域，原远端仍与所读点相隔 $b$，由 (1) 每点付 $O_b(\epsilon^\lambda)$。先取原极限，再送 $\epsilon\downarrow0$。若几何可变但线段数和总直径有界，沿任一反例列取平移后端点均收敛的子列，将 $h$ 加上端点偏差即可。退化的点也可直接归入 (1)。
