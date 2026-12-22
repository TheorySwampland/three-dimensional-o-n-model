# 小正场环面的两种块集中和投影符号

取三维最近邻单位球面铁磁，固定有限整数 $N\ge2$ 和有序逆温度 $\beta$，$m=m_*(\beta)>0$。在长宽比有界、最短边 $L$ 的周期长方体 $\Lambda$ 上加齐次场 $h\sum T_x$，$T_x=e\cdot s_x$。体积为 $V$，概率记 $\mu$，距离为周期最大范数。以下用
$$
                L^{1/2}\le hV,\qquad h\le h_0 .                      \tag{1}
$$
$h_0>0$ 取得充分小。常数可依赖 $N,\beta$ 和长宽比上界，不依赖 $L,h$。下文为研究证明，待复核。

取横向单位坐标 $Y$ 和正格步 $d$，写
$$
        Q_x=T_xT_{x+d}-Y_xY_{x+d},\qquad
        b=\nu_e Q_0>0 ,
$$
$\nu_e$ 是磁化 $me$ 的零场纯态。正性用[配对计数 (2)](../../phase-diagram/loop.md)和[二分量的说明](../ordering/occupation.md)。对一个点集 $B$ 写 $\overline F_B$ 为其上平均。若 $B$ 是边长在 $[R,2R]$ 内的长方体，$1\le R\le\sqrt L$，则
$$
 \boxed{\quad
   \mu(\overline T_B<m/2)+\mu(\overline Q_B<b/2)
                  \le C e^{-cR}.
       \quad}                                                        \tag{2}
$$
第一项也适用于把 $T_x$ 换成它给定任一共同信息的条件均值。

另取 $u\cdot e\ge1/2$ 的单位向量。给定全部垂直于 $u$ 的投影，$X_i=u\cdot s_i=a_i\sigma_i$ 中的 $a_i=|X_i|$ 已定，剩余符号是耦合 $\beta a_i a_j$、场 $h(u\cdot e)a_i$ 的 Ising 模型。其条件截断二点记为 $C^\sigma_{ij}$。有
$$
 \boxed{\qquad
              0\le\mu C^\sigma_{ij}\le C e^{-c\,\mathrm{dist}(i,j)^{1/4}}.
        \qquad}                                                      \tag{3}
$$
这里全图零频随 $L$ 涨落。单用周期非零频率的高斯支配还得不到 (2) 或 (3)。

## 一　零频的选择

对任意预先给定的 $\delta>0$，取充分小的 $h_0=h_0(\delta)$，则
$$
 \mu\left(\left|\overline s_\Lambda-me\right|>\delta
                \text{ 或 }|\overline Q_\Lambda-b|>\delta\right)
                     \le C_\delta e^{-c_\delta hV}.                  \tag{4}
$$
只需用到有限个固定精度。先在零场下考虑 $T$ 平均至少 $m-\epsilon$，而上面某个偏差至少 $\delta$ 的事件。将偏差按坐标和符号分成有限个线性条件，向量偏差的阈值可降到 $\delta/\sqrt N$。取充分小 $\epsilon>0$，每个事件的概率至多 $C e^{-cV}$。

事实上若否，有 $\epsilon\downarrow0$ 及体积趋于无穷的子列，其中同一个线性偏差事件的负对数概率为 $o(V)$。对此事件条件化，所得平移不变律的每个局部极限是零场 Gibbs 态。可直接对任意有界连续局部读数 $F$ 和固定有限集 $D$ 用 $F-\gamma_D F$，其中 $\gamma_D$ 为零场 Gibbs 更新。在环面放入正密度的不相邻平移窗，给定更新区外后，这些差条件独立、有界且均值为零。因此总和的对数矩母函数至多 $CVt^2$，条件化只多付 $o(V)$。用 Jensen 及平移不变性除以窗数，再令 $t$ 从两侧到零。极限态的磁化在 $e$ 上至少 $m$，由[最大面唯一性](../../continuity/face.md)只能是 $\nu_e$，与所选的线性偏差矛盾。这个体积速度在 $2h_0<c$ 时传至加场律。

剩下的 $\overline T_\Lambda<m-\epsilon$ 用场倾斜。零场下平均自旋的长度趋于 $m$、方向均匀，见[周期红外比较及选向](../cylinder/heat.md#二移去弱场)，该步只用[等长定理](../../continuity/sphere.md)，适用于这里的全部分量数。故 $\overline T_\Lambda\ge m-\epsilon/2$ 有一致正概率。取指数权之比得 (4)。

## 二　块与全图之差

对任一自旋分量 $X$ 及所有点权 $f$，
$$
 \log\mu\exp\left(\sum_x f_x(X_x-\overline X_\Lambda)\right)
      \le C\langle f,(-\Delta)^\dagger f\rangle,                     \tag{5}
$$
右边逆在常数上取零。用[任意周期的位移证明](../cylinder/heat.md#二移去弱场)并保留同一个齐次场，取势的梯度即可。特别地，对于和为零的源可以用任一散度等于源的边流的平方和代替右边的二次型。

对 $Q$ 这里只需固定精度。给定 $\epsilon>0$，有
$$
      \mu\big(|\overline Q_B-\overline Q_\Lambda|>\epsilon\big)
                          \le C_\epsilon e^{-c_\epsilon R}.          \tag{6}
$$
说明如何在环面直接使用[两层测试的一阶差](../../continuity/local-wave.md#一两层测试的一阶差)。逐个选格轴 $v$ 作时间。若 $d$ 与 $v$ 平行，$Q$ 只读相邻两层同一横向点，若垂直则读同层两点。把有关横向位置合为 $S$，两层自旋写为 $a,b'$，跨层核 $C_S=\exp(\beta\sum_{i\in S}a_i\cdot b'_i)$。用实多项式一致逼近 $Q C_S$ 再除回，得 $\|F^{(v)}-Q\|_\infty\le\epsilon'$。对每根轴都有
$$
 \log\mu\exp\left(\sum_x t_x\nabla_v F^{(v)}_x\right)
                             \le C_{\epsilon'}\sum_x t_x^2.          \tag{7}
$$

这里给出周期化的细节。以 $K$ 表示计入半层场的正自伴一步转移，配分是 $\operatorname{Tr} K^n$。按上引证明将分子分成对称与反对称部分，时间中心和横向块按冲突图染有限个颜色，容许奇周期。对称部分用两步插入 $1+t(F_x-F_{x+v})$。在同一个时间中心，给定其余中层变量，原核是 $C_S A C_S$，中层乘子 $A$ 连同逆一致有界，齐次场只改变该常数。该文 (3) **之前**的双线性型估计直接给改动后的两步核 $B$ 满足
$$
     |\langle f,Bg\rangle|\le
       \exp(C_{\epsilon'}\textstyle\sum t_x^2)\|K f\|_2\|K g\|_2 .
$$
故 $B=K J K$，$\|J\|$ 至多为所写指数。在同一组内两步区间的内部不交。反对称部分在一步上直接插入，得到 $K^{1/2}J K^{1/2}$，对差用系数差。两种情形按环面顺序相乘取迹，Schatten Hölder 给出 $\operatorname{Tr} K^n$ 乘各个 $\|J\|$ 的积，因为 $K$ 的幂次总和仍为 $n$。小系数用 $e^{tG}\le(1+tG)e^{C t^2}$，大系数用有界性，最后对各组用 Hölder 得 (7)。

下面沿各轴分轮扩大长方体。为使逼近误差对轮次可和，需估计 (7) 的常数。对任一轴和每阶 $k\ge0$，令
$$
        F_{v,k}=Q\,\frac{(\log C_S)^k}{k!\,C_S}.
$$
它们沿各自的轴都有 (7)，常数平方根至多 $C_1^{k+1}$。同[两点次数估计](../arm/prediction.md#两点相距可增大)，两层中每一侧的总次数至多 $k+2$，故对分子施以一侧 $C_S^{-1}$ 或两侧各 $C_S^{-1/2}$ 只付 $C^{k+3}(k+2)!$，与分母的 $k!$ 约去。另一方面，$\|F_{v,k}\|_\infty\le C_2^{k+1}/k!$，且 $\sum_{k\ge0}F_{v,k}=Q$。

将长方体各轴依次扩大至两倍或该轴全长，重复到全图。第 $j$ 轮未饱和边长为 $2^j R$ 的常数倍，饱和边长与它可比。每次只有一根轴改变，故两平均之差只用该轴的 $F^{(v)}$。取该轮精度 $\epsilon_j=c\epsilon/(j+1)^2$，逼近的确定误差总和至多 $\epsilon/2$。对 $F_{v,k}$ 的和截到 $k_j=O_\epsilon(1+\log(j+2)/\log\log(j+4))$ 已足够，由 (7) 与 Hölder，该轮常数平方根至多 $C_\epsilon 2^{j/8}$。前缀和构造的一维流乘另外两轴均匀概率，每边流量至多 $C(2^jR)^{-2}$，平方和至多 $C/(2^jR)$。故所有轮的对数矩母函数二次常数开根后求和至多 $C_\epsilon R^{-1/2}$，优化即得 (6)。

同样的流对 (5) 无需逼近。与 (4) 合并给 (2)。对于第一项的条件均值，用 $\overline T_B\ge3m/4$ 的高概率和 $\overline T_B\ge-1$ 即可。

## 三　共享投影的两份符号

取 $x,y$，距离为 $D$。依[分散的盒](../../continuity/scalar-variance/path.md#分散的盒)在从 $x$ 出发首次达到距离 $D'=\min(D,\lfloor L/10\rfloor)$ 的路径前缀上选择不交的半径 $r$ 盒，$r$ 为充分大的固定整数。只需处理 $D'\ge2r$。盒族的大小 $k\asymp(D'/r)^{1/4}$，族数至多 $C_0^k$。每族和它的任意子族都可在同一个无卷绕坐标窗中处理。对子族的并 $U$，$n=|U|$，有
$$
      \langle\mathbf1_U,(-\Delta)^\dagger\mathbf1_U\rangle\le C r^2 n.
$$
这是所引文的 (2) 和周期 Green 核的上界 $C/(1+\mathrm{dist})$。后一界可将连续时间简单随机游走核在 $L^2$ 之前按周期求和，在其后用 Fourier 级数。具体地，无限格核对任意固定 $q$ 至多 $C_q(1+t)^{-3/2}(1+|x|/\sqrt{1+t})^{-q}$，由 Fourier 积分逐轴分部 $q$ 次得出。其余周期像取 $q>3$，积分总贡献为 $O(L^{-1})$。$t>L^2$ 时减去均匀律后至多 $C L^{-3}e^{-c t/L^2}$。

记 $a=m(e\cdot u)\ge m/2$，$S=\sum_U X_i$，$M_i$ 为 $X_i$ 给定投影的条件均值。由 (4)、(5) 和 Cauchy，对 $|t|\le 4/r^2$，
$$
    \mu e^{t(S-na)}
               \le C\exp(C t^2 r^2 n+|t|\delta n).                   \tag{8}
$$
事实上全图均值偏差大于 $\delta$ 的代价为 $e^{-c_\delta\sqrt L}$，而 $|t|n\le Ckr=O_r(L^{1/4})$。固定 $r$ 后，取 $L$ 充分大，(8) 右边的常数无须依赖 $r$。

给定投影，取两份独立符号，以撇标记第二份。用[共享环境 (6)](../../continuity/scalar-variance/projection.md#共享环境的两份符号)，$\sum_U(X_iX'_i-M_i^2)$ 的指数矩至多为 (8) 左边在 $\pm4t$ 的几何平均。另由条件 Jensen 控制 $\sum_U M_i<na/2$ 的概率，其余情况下 $\sum_U M_i^2\ge na^2/4$。先取 $\delta$ 充分小，再取 $t=-c_0/r^2$，$c_0>0$ 充分小，得到
$$
        \Pr\left(\sum_U X_iX'_i\le0\right)\le C e^{-c n/r^2}.         \tag{9}
$$

现在直接用[二值边图 (4)–(5)](../../continuity/scalar-variance/finite.md#二值边图与开边)，第二式以 $a_i^2$ 加权。所有正场边接到同一鬼点。两张奇边图选出的路若经过鬼点则协方差事件已不成立。否则，若某族至少四分之一的盒不触及鬼簇，用 (9) 对子族求和，包括二点乘权的代价至多 $C(2C_0)^k e^{-ckr}$。按[小振幅盒与逐盒接通](../../continuity/scalar-variance/projection.md#小振幅盒与逐盒接通)，单点条件密度上界只多一个 $e^{2h_0}$。故某族至少四分之一为振幅坏盒的概率至多 $e^{-k}$。预先揭示鬼边，再逐盒检查时，每个保留盒仍有固定正接通概率。先取 $r$ 使前一并集界至多 $Ce^{-k}$，再固定该 $r$，未接通的加权概率至多 $Ce^{-c k}$。这证明 (3)。
