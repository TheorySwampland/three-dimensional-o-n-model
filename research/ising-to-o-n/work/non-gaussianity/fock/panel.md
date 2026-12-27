# 多个磁窗的同向偏差迫使高次同号角矩

**研究推导，待复核。** 三维最近邻零场 $N=3,4$，偶周期磁化率端点原温度的周期热力学极限。先作有限图论证。不用 W，亦不用任何二荷纪录。对[盒外两色预测](exterior.md)所用的单调事件，同时检验许多协方差算子范数有界的磁窗，可以用任意高阶同号角矩取代一阶触壁费用。对一张面用反射即有任意次幂，对整盒则需要多条共表桥**同时**触壁的质量。这里不在远处逐点插入二荷。

## 以一根被动轴控制虚部

把分量分成两个块，各至多二维，$a$ 为主动块的平方振幅。$X,Y$ 分别取主动、被动的一根实际实轴，都乘 $\sqrt2$。对 $m$ 枚非负磁窗 $f_i$ 置
$$
     X_i=X(f_i),\quad Y_i=Y(f_i),\quad
     c_i=\pi X_i^2=\pi Y_i^2,\qquad
     \|(\pi X_iX_j)_{i,j\le m}\|_{\rm op}\le C .
$$
取 $U=U(a)$ 非负有界递增。写
$$
 A=\sum_i X_i^2,\qquad B=\sum_iY_i^2,\qquad
 Z=\sum_i X_iY_i,\qquad D=\sum_i(X_i+\mathrm iY_i)^2.
$$
有只依赖 $k,C$ 的常数，对每个整数 $k\ge1$，
$$
 \boxed{\quad
       \tfrac14\pi[U |A-B|^{2k}]
          \le \Re\pi[U D^{2k}]+C_k m^k\pi U .
            \quad}                                                   \tag{1}
$$

确实，对每个有重数的词 $\prod_l X_{i_l}Y_{i_l}$，给定振幅后两块独立，主动角均值非负递增，被动角均值非负递减，分别由圆周 Ginibre 或单轴 Griffiths 及实际半径因子。用[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)将被动词放在独立原图上，得到
$$
 \pi[U Z^{2k}]
       \le\pi\left[U\,\pi'\left(\sum_i X_iY'_i\right)^{2k}\right]
       \le C_k\pi[U A^k] .
$$
第二步先固定全部 $X_i$。用绝对值 $|X_i|$ 替换系数只增大内层均值，再用[单窗高斯矩上界](../amplitude/tilt.md)及给定的算子范数。按同样的格条件，
$\pi[U B^{2k}]\le(\pi U)\pi B^{2k}\le C_k m^{2k}\pi U$。
逐点有
$$
    \Re D^{2k}\ge\tfrac12 |A-B|^{2k}-C_k |Z|^{2k},
       \qquad A^k\le C_k(|A-B|^k+B^k).
$$
所以可用任意小系数的 $|A-B|^{2k}$ 加上 $C_k m^k$ 支付积分后的虚部误差，得 (1)。

特别是 $\epsilon>0$ 固定，$m\ge m_0(k,C,\epsilon)$ 时，
$$
 \pi[U(A-B)]\ge\epsilon m\pi U
       \quad\Longrightarrow\quad
       \Re\pi[U D^{2k}]\ge c_{k,C,\epsilon} m^{2k}\pi U.             \tag{2}
$$
只须在 $U$ 权下用 Jensen。这里 $m$ 必须足够大，理由是虚部的代价以 $m^{k}$ 计。

## 外部可以各不相同

第 $i$ 个窗选定一个位置集 $S_i$。记 $H_i^X=\pi[X_i^2\mid a_{S_i}]$，$H_i^Y=\pi[Y_i^2\mid a_{S_i}]$。
选择下列任一事件，选择预先确定，
$$
         E_i=\{H_i^X>c_i+\epsilon\}
           \qquad\text{或}\qquad
         E_i=\{H_i^Y<c_i-\epsilon\}.
$$
它们均递增。令 $U=U_0\prod_i\mathbf1_{E_i}$，其中 $0\le U_0\le1$ 也递增。则 (2) 左式自动成立。以第一种为例，固定 $a_{S_i}$ 后，$U$ 与主动词的角均值仍同向，条件格条件给
$\pi[U X_i^2]\ge\pi[U H_i^X]\ge(c_i+\epsilon)\pi U$。
被动词直接用未条件化的格条件得 $\pi[U Y_i^2]\le c_i\pi U$。第二种将条件格条件用在被动词上即可。故不必把全部事件先改为给定同一个外部的条件均值。

若第 $i$ 个试验是[旧桥监测](../arrival/monitor.md)中的余图自配 $V_q(f_i,f_i)$，要求 $q=1$ 于 $S_i^c$，则该自配超过 $c_i+2\epsilon$ 或低于 $c_i-2\epsilon$ 时，分别有 $\rho_q(E_i)\ge b(C,\epsilon)>0$。确实用[固定外侧振幅的比较](../arrival/scout.md#只在外面保留被动块的振幅)，高偏差在事件内再付同窗四阶矩。旧桥取主动平面读取，监测所用的被动振幅等于原图 $1-a$，在余图仍将事件看成被动振幅的函数。于是对任何预定的偏差方向表，所有这些偏差在各自允许的时刻发生，其未归一质量至多
$b^{-m}\pi U$，这里 $U_0=1$。两种偏差都许用时可以求和。该步只花每个事件一个常数。

## 一面与六面

设 $S$ 包含全部 $S_i$ 以及 $U_0$ 的振幅支撑。全部磁窗支在 $Q_s$，写 $h_i=\|f_i\|_1$，$g_L=\pi(X(0)X(Le_1))$，括号内点表示单点窗。$L\ge4s$。若 $S$ 在 $x_1\ge L$，则
$$
 \boxed{\qquad
    \pi U\ \le C_{k,C,\epsilon}
                  \left(\frac{g_L}{m}\sum_i h_i^2\right)^{4k}.
       \qquad}                                                       \tag{3}
$$
确实将 $D^{2k}$ 投到第 $L$ 层全部真实自旋，由整面 Markov 性、反射和 Cauchy，
$$
    |\pi[U D^{2k}]|
        \le \sqrt{\pi U}\ \pi[D^{2k}\theta\bar D^{2k}]^{1/2}
        \le C_k\sqrt{\pi U}\left(g_L\sum_i h_i^2\right)^{2k}.
$$
这里 $\theta$ 只反射位置。每个词在一侧有 $4k$ 根同号腿，由[逐对剥取](../../large-charge/labelexchange.md)和[分离距离比较](../../continuity/prediction.md#逐点的尺度比较)，每条配对都付一次跨面二点。与 (2) 合用得 (3)。在有限周期上同时将周期对面放入割，支撑在所说的两侧，先固定距离再取极限。

对任意外部 $S$，定义 $\mathcal H_r(S;f)$ 为 $r$ 条共表普通桥从相同的窗 $f$ 各到 $f$，指定配对，**每条都触及** $S$ 的质量。端点用 $X$ 的单位，不除自配。对固定 $m$，令 $f=\sum_i f_i$，有
$$
 \boxed{\quad
     \pi U\le C_{k,C,\epsilon}\,\pi[U\widehat{\mathcal H}_{2k}(S;f)]
           \le C_{k,C,\epsilon}\,\mathcal H_{2k}(S;f).
       \quad}                                                       \tag{4}
$$
帽表示在给定全部主动振幅 $a$ 后的主动角图上读同一份共表质量，仍含实际半径。
展开 $D^{2k}$ 的 $4k$ 枚标签，每枚选主动实色或被动实色。给定一份指定配对，每条路的两端必须同色，分别给正号或负号。由[真实染色 (2)](../traceaxis/color.md#一份公共的底层测度)，所有色表共用同一份路径及末振幅。只要有一条路不触及 $S$，改动其颜色不改变 $U$，两项相消。其余项逐项取模，$U$ 的输入在所有路都归入主动块时最大，因为振幅增加的正是各路的时间。将端窗都放大为 $f$，再用真实染色公式逆向还原主动角图，每个词上界为 $C_k\pi[U\widehat{\mathcal H}_{2k}(S;f)]$。共 $m^{2k}$ 个词，正好付清 (2) 中同一因子。最后用 $U\le1$ 得第二个上界。第一步保留了**同一个**监测事件的权。

现假设 $S\subset Q_L^c$，选 $r=\lceil 2k/6\rceil$。任意 $0<\gamma<1$ 还有
$$
       \pi U\le C_{k,C,\epsilon,m,\gamma}
            \sum_{P}\mathcal H_{r}(P;f)^\gamma,                    \tag{5}
$$
其中 $P$ 取六张外邻整面。确有至少 $r$ 条路碰同一张面。指定这批路并先读它们，在其余图上用同窗矩上控另外 $2k-r$ 条路。此上界的任意固定整数次幂对已读路的未限制测度积分有界。只须先由 Jensen 在余图改用更高阶同轴磁矩，再接回已读路，放开配对得到原图磁矩，$\pi X(f)^2\le C m$。用 Hölder 即得 (5)。

例如不同二进尺度 $u_i\le s$ 上的体积窗，若 $\pi X_i^2\lesssim1$，$h_i\lesssim g_{u_i}^{-1/2}$，高度至多 $C u_i^{-3}g_{u_i}^{-1/2}$，并有 $\chi(u_i)/u_i^3\asymp g_{u_i}$（$\chi(u)$ 为二点盒和），则对 $u_i\le u_j$ 的交叉项按大窗先求和得 $O(\sqrt{g_{u_j}/g_{u_i}})$。在[向外增长](../frame/stay.md)下行和一致有界，因而上述 $C$ 可与 $m$ 无关。$S_i=Q_{Au_i}^c$ 时用 $L=A\min_i u_i$。固定有限档可预取 $A$ 使 $L\ge4s$。

## 外部只用有限个格点

假如 $\#S\le d$ 固定，对 $r=\lceil 2k/d\rceil$ 及 $0<\gamma<1$，有
$
     \pi U\le C_{k,C,\epsilon,m,\gamma,d}
                       \left(g_L\sum_{i=1}^m h_i^2\right)^{r\gamma} .
                                                                    \tag{6}
$
此时用与 (5) 相同的分组，每个 $P$ 改为一个格点 $\{x\}\subset S$。只须证明
$
     \mathcal H_r(\{x\};f)
          \le \frac{\kappa^r}{(\kappa)_r}\,
                       \mathcal H_1(\{x\};f)^r,\qquad \kappa=N/2.
$
按[钉点计数](polynomial.md#另一个格点的访问条数)在该文 $P(0)$ 处的计算，若 $P_x(f^j)$ 表钉住 $s_x=e_1$ 后用 $j$ 根 $s^1(f)+\mathrm i s^2(f)$ 的同号矩，则
$P_x(f^{2r})=(\kappa)_r\mathcal H_r(\{x\};f)$。
这里 $r!$ 种配对等权，已将排列和转成指定配对。再由[同号矩比递减](../harmonic/gate.md#已经命中时的任意阶)，
$P_x(f^{2r})\le P_x(f^2)^r$。最后 $\mathcal H_1(\{x\};f)\lesssim g_L\|f\|_1^2$，由[六面触壁](exterior.md#一张共同的外部表)立即得到。即使 $S$ 的选择依赖格距，此上界也只依赖所列几何参数。

(5) 尚需多条共表桥同时触及一张整面的估计。[单点的访问数实根](polynomial.md#另一个格点的访问条数)不能直接代替整面。即使有了这一项，不同批次之间仍需处理[外部递推](../frame/drop.md#嵌套外部)的长跳。这里仅在单批给出比一条触壁更严格的必要事件。
