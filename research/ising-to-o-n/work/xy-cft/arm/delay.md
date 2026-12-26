# 按后代格块计入删路的局部误差

**研究推导，待复核。** 取三维 $\beta_\chi$ 的全格零场自由态及[联合纪录](../virial/slope.md#两项同时的单向比较)。可改用任意一列二进半径，只要[单臂占据的本地估计 (2)–(3)](../drift/occupation.md#本地数据)、普通位置比较及 $g_l,b_l$ 向内同一指数 $\rho<3$ 的上界在所用半径成立。假设非零磁场全格距极限时可以用所有充分大的二进半径。沿用[标记占据](palm.md#记号)的记号。

## 嵌套格块

取一条下降的二进半径列 $s_0>s_1>\cdots>s_n$，另有 $t_j\le s_j/100$ 及
$$
                 100D s_j\le r_j\le s_{j-1}/2
                       \qquad(1\le j\le n).
$$
全部取在上述半径中。设 $D\ge 32$ 固定，且某个 $L\ge1$ 使
$$
                  r_j/s_{j-1}\le e^{-L},\qquad
                  s_j/s_{j-1}\le e^{-L}.                           \tag{1}
$$
取边长 $s_0$ 的格块，逐级分成边长 $s_j$ 的格块。固定根 $i$，其第 $j$ 级格块记作 $B_j$。在充分大的有限自由图取初始平方振幅一。从大到小每级允许按已有记录，用[时间衰减](damping.md#有场的随机削弱)在 $B_j$ 运行时间至多一，逐点速率上界 $1/\Gamma_{s_j}$。写 $q_j$ 为第 $j$ 级开始时的平方振幅表，$q_{j+1}$ 为结束时的表。初始图只需把固定所有位置的整图读数逼近到以下阈值的足够小部分。

给定小常数 $\delta>0$。在第 $j$ 级，使用 $B=B_j,s=s_j,t=t_j,r=r_j$ 定义下列三个误差，
$$
          D_j(q;i)=E(q)+e_i(q)+E_i(q),
$$
分别见[整块的损失](palm.md#结论)、[本点附近两级损失](block.md#局部条件及结论)、[中间距离的两点损失 (4)](inherit.md#传递上界)。$D_j$ 均随图削弱不减，初始要求 $D_j(q_1;i)<\delta/2$。第 $j$ 级称为失效，若 $D_j(q_j;i)>\delta$。

## 条件延迟

存在只依赖模型与纪录常数的 $\sigma>0$。$L$ 大于依赖 $\delta$ 的常数后，对每一步 $k$ 有非负整数 $N_k$，由该步结束时为止的信息决定，满足
$$
        \Pr\{N_k\ge m\mid\mathcal F_{k-1}\}
                  \le e^{-\sigma L m}\qquad(m\ge1),                 \tag{2}
$$
其中 $\mathcal F_{k-1}$ 是该步开始前的信息。每个失效级 $j$ 都有某个 $k<j$ 满足 $N_k\ge j-k$。

事实上若 $k<j$，每个组成项都满足
$$
 \mathbb E[D_j(q_{k+1};i)-D_j(q_k;i)\mid\mathcal F_{k-1}]
                                  \le C e^{-\sigma' L(j-k)} .       \tag{3}
$$
对于相距 $\asymp l$ 的两个普通端，或在距离至多 $C l$ 时再对其中一端按至多 $C/l^3$ 的概率权平均，这个损失在 $g_l$ 单位下至多
$C(l/s_k)^{\sigma'}$，因为按[确定剂量上界](fixed.md#检查条件的平均费用)可用 $T(B_k)/\Gamma_{s_k}$ 的一阶积分。
这里及下文 $l$ 分别取 $s_j,t_j,r_j$。所需一阶估计见[单臂占据 (3)](../drift/occupation.md#本地数据)，要求起点在盒中心的地方将计时大盒外放固定倍即可。对于分离三点 $u,v,w$，点对距离均为 $\asymp l$，有
$$
    \int T_w\big(1-e^{-T(B_k)/\Gamma_{s_k}}\big)\,d\mu^q_{uv}
                  \lesssim g_l b_l(l/s_k)^{\sigma'} .               \tag{4}
$$
证明在后节给出。以 $T_w$ 作路径读数即可控制 (3) 中的全部双荷损失，包括 $w$ 是指定根的情况。

令 $N_k$ 为满足
$$
       D_j(q_{k+1};i)-D_j(q_k;i)>\delta 2^{-(j-k)-1}
$$
的 $j>k$ 所给 $j-k$ 的最大值，空集取零。由 (3) 及 Markov 对 $j$ 求和可得 (2)，并且未被这样记录的增量总和至多 $\delta/2$。记录只用于估计，不参与选择后面的删路时刻。

## 指定双荷的近区

令 $S=s_k$。先证
$$
          \int T_w T(w+Q_{C l})\,d\mu^q_{uv}
                         \lesssim g_l b_l\Gamma_l                  \tag{5}
$$
对固定 $C$ 成立。以下简记 $\mathcal A_r,\mathcal B_r$ 如[传递上界](inherit.md#传递上界)。初始 $\int T_w\,d\mu^q_{uv}\lesssim g_l b_l$，切开时间标记后所有上界可用 Ginibre 补全格。

取充分大的固定整数 $m$。对互距且与 $w,u,v$ 各相距至少 $h$ 的 $m$ 处附加时间标记 $z_j$，$1\le h\lesssim l$，有
$$
       \int T_w\prod_{j=1}^m T_{z_j}\,d\mu^q_{uv}
             \lesssim_m g_l b_l^{m+1}(1+l/h)^{\rho(m+2)}.           \tag{6}
$$
确实按时间顺序切开，在每处放置同号双腿，相邻切口交替换号，两端普通标签也令所有段首尾异号。所保留的实际配对是完整复磁矩的一部分。由[分离多点包络 (1)](../../non-gaussianity/twoplane/envelope.md#分离多点)对每处双荷付 $C b_l(1+l/h)^\rho$，两普通端合付 $C g_l(1+l/h)^\rho$。该包络证明在自由极限直接使用，其输入是有限图标签交换、全格反射和普通轴值的向外上界。此处二进与所有整数定义的包络相差至多常数倍。

对近区内边长 $a\lesssim l$ 的格块 $D$ 估计 $\int T_w T(D)^m$。按 $T_x/T(D)$ 独立抽 $m$ 个位置。若 (6) 的分离条件在 $h=a/M$ 时成立的概率至少一半，求和至多付
$$
       C_{m,M} g_l b_l \Gamma_l^m (a/l)^{3m-\rho(m+2)} .
$$
否则某个边长约 $a/M$ 的子格有质量至少 $c_m T(D)$。这是因为靠近另外一个抽样点或三个固定点各自至多涉及固定多个邻格，作并界即可。此时 $T(D)^m$ 至多是全部子格 $m$ 次幂之和的 $C_m$ 倍。选 $3m-\rho(m+2)>3$，再选 $M$ 充分大即可吸收，具体递推同[有限端分格](../amplitude/occupation.md#允许重访)。底层固定边长用 $T(D)\le |D|$ 即可，因 $\Gamma_l\gtrsim l^{3-\rho}$。由此得到 $m$ 阶上界，插值得 (5)。除以 $\Gamma_S$ 后由纪录条件已给 (4) 所需的近侧幂。

## 指定双荷的远区

对 $|z-w|\asymp r\ge C l$，$C$ 足够大，$r\lesssim S$，将 $z,w$ 两处沿普通桥切开，有
$$
        \int T_w T_z\,d\mu^q_{uv}
          \lesssim C_\infty(2w-2z+u-v)+C_\infty(2w-2z-u+v).
$$
两项均至多 $C g_l b_l\mathcal B_r$，由 (6) 所用的逐腿包络，两普通端和 $w$ 按 $l$ 计，$z$ 按 $r$ 计。下面再保留一次跨区费用。

以下在全格处理第一项，另一项调换 $u,v$。记 $W=G_\infty(w,z)$。由[六腿换位](../../large-charge/pointmirror.md#两个方向的六点交换)，
$$
 \begin{aligned}
    W C_\infty(2w-2z+u-v)
       \le {}& C_\infty(2w-2z) C_\infty(w-z+u-v)\\
             &+C_\infty(2w-z-v) C_\infty(2z-w-u).
 \end{aligned}                                                       \tag{7}
$$
若 $r/l\ge C_0(1+\log_+(S/r))^2$，取足够大的 $C_0$，则
$$
             G_\infty(u,z)\lesssim W,\qquad
                     C_\infty(2w-z-v)\lesssim W b_l .
$$
事实上[定向远腿 (3)](../virial/ratio.md#定向两端)的对数振荡参数至多 $C(1+\log_+(S/r))$，因 $S$ 为纪录，轴值分母至少是 $c g_S$ 而分子至多是 $C g_S(1+S/r)^\rho$。所以 $u,v$ 的移动在该文准许的距离内。于是 (7) 的第一项除以 $W$ 后按 Wick 至多 $C\mathcal B_r^2 g_l$，第二项用一枚远腿至多 $C b_l\mathcal A_r\mathcal B_r$。由[历史比 (1)](../virial/ratio.md#真实荷比下两侧同号腿的统一尺度代价)，
$\mathcal B_r/b_l\lesssim\mathcal A_r/g_l\lesssim l/r$，获得 $l/r$ 因子。

不满足这个条件时直接用逐腿上界。对单个二进壳求和再除以 $\Gamma_S$，在 $g_l b_l$ 单位下至多
$$
    C(r/S)^{3-\rho}\min\{1,(l/r)(1+\log_+(S/r))^2\}.
$$
由于 $3-\rho>0$，所有壳之和至多 $C(l/S)^{\sigma'}$，取充分小的 $\sigma'>0$ 即可。与 (5) 合并得到 (4)。特别是在 $b_r$ 的平方和不能直接按末尺度比较时，近区的高阶估计不需要付这一平方和。
