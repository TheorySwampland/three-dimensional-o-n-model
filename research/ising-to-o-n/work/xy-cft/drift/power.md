# 原格二荷对普通盒平均有严格的幂次损失

**研究推导，待复核。** 三维最近邻铁磁 XY，零场，取自由磁化率端点 $\beta_\chi$。令
$$
  G(x)=\langle z_0\bar z_x\rangle,\quad
  K(x)=\langle z_0^2\bar z_x^2\rangle,\quad
  X_R=\sum_{[-R,R]^3}G(x),\quad a_R=X_R/R^3,\quad b_R=\sqrt{K(Re_1)} .
$$
不要求 $\beta_\chi=\beta_{\rm ord}$，不假定格点全列指数、正规变化、磁场全列收敛或连续场尺度协变。

## 结论

存在常数 $\delta>0,C<\infty$，使
$$
                \boxed{\qquad b_R\le C R^{-\delta} a_R
                       \qquad(R\ge1).\qquad}                       \tag{1}
$$
特别
$$
        \boxed{\quad p_+=\limsup_{R\to\infty}\log_R X_R>3/2.\quad}  \tag{2}
$$
(1) 的右侧是盒平均。在 $G(Re_1)\asymp a_R$ 的任意一列，才可直接将其换成轴值。旧的[真格点融合消失](../../xy-threshold/zero.md)给 $K(x)/G(x)^2\to0$；(1) 另给关于盒单位的幂次。

## 要用的复返场矛盾

设取一列 $5/4$ 纪录 $N$，即在 $i\le N$ 上 $x_i-5i/4$ 于 $N$ 取得最大值，$x_i=\log_2 X_{2^i}$。设某个 $7/4<\rho<3$ 的[两种历史上包络](ratio.md#任意前两尺度的单向界)满足
$$
                 \log_2 Q_N=o(N),\qquad Q_j=B_j/A_j.               \tag{3}
$$
则在这一列的平移经验极限上，沿用该文的 $T,D,\lambda$。其三项结论仍然成立。确实用于证明三项的端点输入只有 $\log Q_N=o(N)$ 及 $T_N=o(N)$。前者为 (3)，后者由 $5/4$ 纪录及 $3-\rho<5/4$ 给 $T_N=0$。此处不预设 $p_+=3/2$。

假设存在正概率的非高斯表同时满足 $1<\lambda<2$、$T_0,D_0<\infty$。取其中一张满足[双向复返](recurrence.md#结论与复返的用法)及该文所有可数次返回要求的典型表。由[一远标后任意多近标](visits.md)及[同号点裂正下界](recurrence.md#同号点裂及正下界)，$b_2(4)>0$。此处 $b_2(4)$ 指连续场两枚同号点裂的归一反射平方。所需的两尺度荷比可比性来自 (3) 给出的[全部固定间隔比较 (4)](ratio.md#与非高斯选择共用)，并不另外需要 (2) 的反设。

于是该场有[有限同号次数](recurrence.md) $d\ge2$。以[最高次与两枚重叠 (6)](high.md#两枚互离重叠的正项)的两枚固定互离窗 $f,g$ 和互补端考察 $\mathcal L_R$，远半径沿返回列。一方面
$$
         \mathcal L_R(1)\to0,\qquad
         \liminf_R\mathcal L_R(Q(f)Q(g))>0 .
$$
另一方面，[复返半径上的带号比较](../endpoint/recurrent.md)使前一极限迫使后一读数趋零。说明各输入的尺度归属。

* $T_0<\infty$ 给实现该场的原列母尺度 $L$ 上 $X_l/X_L\lesssim(l/L)^{3-\rho}$ 对所有 $l\le L$ 成立，$3-\rho>0$。因此[短边分格](../endpoint/local.md)可以在原格上进行。此处没有以连续二点的双向幂次代替格点的全过去上界。
* 转移所用的内环在[返回尺度 (2)](recurrence.md)上选，具有同一行和与跨环比较。每个固定几何先送母尺度 $L\to\infty$。再送内环倍率、组数及剂量，使用[平均强降阶 (5)](high.md#一组许多小环的强降阶)。
* 远端费用以 $G_{\rm lim}(R)^{-2d}$ 归一，$G_{\rm lim}$ 是连续复二点。可取 $G_{\rm lim}(1)=1$。对远端的 $2d$ 枚负腿逐条使用[远端整团比较](high.md#整团跟随远半径)，使常数在大 $R$ 上一致。最后才送 $R\to\infty$。

这给出矛盾。故只要 (3) 成立，非高斯且 $1<\lambda<2$ 的典型表就必须在普通历史或真二荷历史中有逃逸。

## 对历史逃逸收费

按[非高斯频率的严格下界 (2)](../../non-gaussianity/recurrence/strict.md)，有独立于 $5/4$ 纪录子列及经验极限的 $d_*>0$，使
$$
            \int_{\mathcal P}(\lambda-1)_+\,d\nu\ge d_* ,
$$
$\mathcal P$ 表示非高斯表。$\lambda=2$ 的分量几乎处处是高斯。固定 $7/4<\rho<3$ 使 $3-\rho<\min(1,d_*)$。由[普通历史的均值 (3)](ratio.md#平移经验极限)，
$$
           \int_{T_0=\infty}(\lambda-1)_+\,d\nu
               \le(3-\rho)\nu(T_0=\infty)<d_* .
$$
故有正概率的非高斯表满足 $1<\lambda<2$ 及 $T_0<\infty$。在此处 $\lambda>3-\rho$，由同文第三项 $D_0$ 亦几乎处处有限。与上节矛盾。因此不存在满足 (3) 的纪录列。因 $Q_N$ 有统一上界，必有 $\kappa>0$ 使得每个充分大的 $5/4$ 纪录 $N$ 都满足
$$
                              Q_N\le 2^{-\kappa N}.                  \tag{4}
$$

## 取回所有半径

给定任意大 $j$，在 $i\le j$ 上取使 $x_i-5i/4$ 最大的 $N$。由[全尺度反射下界 (5)](../../os/reflection.md#所有尺度的幂次)及滑动红外，
$$
            3N/4+O(1)\ge x_N-5N/4\ge x_j-5j/4\ge j/12-O(1).
$$
所以 $N\ge j/9-O(1)$。现在把包络指数换成任意固定的 $\rho<\rho'<3$，以撇号记新上包络。在 $N$ 处 $A'_N=A_N=a_{2^N}$，$B'_N\le B_N$。由[任意尺度的单向比较 (2)](ratio.md#任意前两尺度的单向界)，
$$
            B'_j/A'_j\lesssim_{\rho'} B'_N/A'_N
                       \le Q_N\le C 2^{-\kappa j/9}.
$$
指数 $\kappa$ 不依赖新选择的 $\rho'$。而 $X$ 不减给 $A'_j\le 2^{(3-\rho')j}a_{2^j}$。选 $3-\rho'<\kappa/18$ 得 (1)，还得到相同的 $B'_j$ 界。任意整数半径由二荷轴值递减及盒单位的固定倍率比较填入。

若 $p_+=3/2$，则[反射折叠的二荷幂次 (1)](../../large-charge/foldcharge.md)给 $b_R=R^{-3/2+o(1)}$，而 (1) 给 $b_R\le R^{-3/2-\delta+o(1)}$。由于[反射尺度二分 (7)](../../os/reflection.md#指数和纪录的二分)已有 $p_+\ge3/2$，即得 (2)。
