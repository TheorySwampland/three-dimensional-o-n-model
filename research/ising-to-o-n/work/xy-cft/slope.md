# 三半以上的频率与同列选择

**研究推导，待复核。** 三维最近邻零场自由 XY，温度取 $\beta_\chi$。用[二进取根](../non-gaussianity/selection/return.md#用磁场律作为表中坐标)的联合表，记
$$
   x_j=\log_2 X_{2^j},\qquad y_j=x_j-x_{j-1},\qquad
   X_R=\sum_{|x|_\infty\le R}\langle z_0\bar z_x\rangle .
$$
取任一 $1\le j\le N$ 等权前缀经验极限 $\nu$。写 $\lambda$ 为 $y$ 在平移不变事件族上的条件均值，$\mathcal P$ 为零号场非高斯的事件。以下 $E$ 对 $\nu$ 取期望。$0\le\lambda\le2$，$p=E\lambda$ 为给定列上 $x_N/N$ 的极限。

## 两个无条件下界

存在固定的 $e,c>0$，对**每份**这样的经验律都有
$$
       \boxed{\qquad E(\lambda-3/2)_+\ge e,\qquad
                                     \nu(\mathcal P)\ge c .\qquad}   \tag{1}
$$
而且在实际的二进指标中满足
$$
       X_l/X_{2^j}\le 2^\sigma(l/2^j)^\sigma
          \quad (1\le l\le 2^j),\qquad \sigma=3/2+e/2              \tag{2}
$$
者有正下密度。这里 $\lambda$ 衡量一份场的两向长尺度增长，(2) 衡量一枚原格根的全部过去。

第二个下界是[非高斯频率](../non-gaussianity/selection/density.md)的推论。具体可在一枚固定正光滑窗上要求方差归一的四阶亏损超过固定正常数，这给出传到极限的闭条件。第一个下界用[真二荷幂降后的前缀估计 (2)](drift/record.md#全部前缀)。减小 $e>0$ 后有
$$
             \max_{0\le j\le N}(x_j-3j/2)\ge e N-O(1).
$$
整数半径向上取整为二进半径只付常数。取实现最大值的 $n\le N$。对固定 $h\ge1$，
$$
   \sum_{j=h}^N\left(\frac{x_j-x_{j-h}}h-\frac32\right)_+
       \ \ge\ x_n-3n/2-O(h)
$$
由只保留到 $n$ 并望远镜相消即知，首尾误差用 $y_j$ 一致有界。先除以 $N$ 取经验极限，再送 $h\to\infty$ 用逐点遍历定理得 (1)。取 $x_j-\sigma j$ 的过去最大值，其截至 $N$ 的净增长至少 $eN/2-O(1)$，单步增量有界，故刷新最大值的指标有正下密度。对这些指标补齐中间半径即得 (2)。

## 合并两种选择时的精确损失

给定 $\sigma>3/2$，向表加入
$$
 D_j^\sigma=\max_{0\le i\le j}\{\sigma(j-i)-x_j+x_i\}
                       \quad\text{在 }[0,\infty]\text{ 中取值}.
$$
任取扩充经验极限。有限的 $D_0^\sigma$ 足以在该样本的某条实际实现列上取得 (2) 的历史界，常数改为 $2^{\sigma+D_0^\sigma+1}$。特别地，若
$$
       \boxed{\qquad
                E[\mathbf1_{\mathcal P}(\lambda-3/2)_+]
                                  > E(3/2-\lambda)_+ ,
           \qquad}                                                  \tag{3}
$$
则可选一份**非高斯双向复返场**，有 $3/2<\lambda<2$，其实现列还满足某个 $\sigma>3/2$ 的原格历史界。因而同列分片二点局部强 $L^2$ 收敛，单层磁迹收敛，$k\ge2$ 全部同号点裂反射态为零。

事实上 $I_\sigma=\{D_0^\sigma=\infty\}$ 是不变事件。由
$D_j^\sigma=(D_{j-1}^\sigma+\sigma-y_j)_+$，差在紧化后延为有界连续函数，在无穷处取值 $\sigma-y_j$。格点差在前缀上的均值非负。极限中在有限部分先截断两项再相减，期望为零，增量有界允许去截断。所以
$$
             E[\mathbf1_{I_\sigma}(\lambda-\sigma)]\le0 .
$$
由此对任意不变事件 $B$ 都有
$$
  E[\mathbf1_{B\cap I_\sigma^c}(\lambda-\sigma)_+]
     \ \ge\ E[\mathbf1_B(\lambda-\sigma)_+]- E(\sigma-\lambda)_+ .    \tag{4}
$$
尤其对 $B$ 为全集且 $p>\sigma$，左侧至少 $p-\sigma$。取 $B=\mathcal P$，(3) 使 (4) 的右侧在 $\sigma>3/2$ 充分接近三半时严格正。$\lambda=2$ 的分量是[无质量高斯场](../non-gaussianity/selection/power.md#只有短偶极的亏欠还可能抵消低速部分)，可以去掉。

在正测度部分将 $D_0^\sigma$ 限在一个固定有限界内，将一枚正磁窗的四阶亏损限在固定正数以上。取满足遍历、双向返回及[同号点裂消失](kelvin/orbit.md)的支撑点。用开邻域逼近这个点，格点上可把历史界常数放大一倍、亏损门槛减半，因此相应的格点集合沿所取前缀仍有正的频率下界。对格距 $a=2^{-j}$，在固定有界区中，二点核受 $C(|x|+a)^{\sigma-3}$ 控制。分离极限及支配收敛给三维局部平方收敛，也给固定平面上的局部一次收敛。

具体地，在格轴正交层用面积元 $a^2$ 读取切向光滑窗，在法向另作宽度 $b$ 的概率平滑。两者的自配对及交叉配对，切向间距不超过 $r$ 的部分均为 $O(r^{\sigma-1})$，这里先取 $a<r$，用切向距离给上述二点的上界。其余部分由分离核收敛，先送 $a\to0$，再送 $b\to0$，三项取得同一极限。故原层与薄层的均方差消失。磁矩上界给一致的各阶可积性，按有限槽逐个替换即得与体窗、其它层的联合收敛。连续平面迹本身的非高斯性见[共面四点](../non-gaussianity/recurrence/trace.md)。没有使用极限场的精确尺度律。

## 一个容许固定误差的判据

减小 (1) 的常数使 $e,c\le1$。若
$$
                    E|\lambda-p|<ce/8 ,                             \tag{5}
$$
则 $p-3/2>7e/8$，因为 $(p-3/2)_+\ge e-E|\lambda-p|$。于是 (4) 取 $\sigma=3/2+e/2$ 和 $B=\mathcal P$ 时右侧至少
$$
             c(p-\sigma)-2E|\lambda-p|>ce/8.
$$
故可固定这个 $\sigma$。若 $\lambda=p$ 几乎处处，则任意 $\sigma<p$ 都有 $\nu(I_\sigma)=0$。对可数个 $\sigma\uparrow p$ 取交，可让几乎每个非高斯样本沿**同一列**同时取得每个 $\sigma<p$ 的界，各自常数可变。这里在每个逼近邻域只要求有限多个历史界。

写 $P_n$ 为[真整层预测方差](axis/plane.md#读数)，$a_M=1-\log X_M/(2\log M)$。存在模型常数 $\eta>0$，只要
$$
 \boxed{\quad
 \liminf_{M\to\infty}
  \left[\frac{\sin(\pi a_M)}{\pi}
              -\frac{2}{\log M}\sum_{n\le M}P_n\right]<\eta ,
       \quad}                                                       \tag{6}
$$
便有上述非高斯与强 $L^2$ 的同列结论。不要求预测本身取等，也不用任何高阶读数量化 (6)。一个定量依据是沿产生 $\nu$ 的前缀列，$M=2^N$ 时
$$
        \limsup \frac{2}{\log M}\sum_{n\le M} P_n
                 \le\frac1\pi E\sin(\pi\lambda/2).                  \tag{7}
$$

为证 (7)，记 $\vartheta$ 为[预测相位](axis/trace.md#预测是一个相位的-fourier-系数)，在第 $j$ 个倍频段取
$$
        u_j=\frac1{\log2}\int_{2^{-j}}^{2^{1-j}}
                             \vartheta(\omega)\frac{d\omega}\omega
                           \in[0,\pi].
$$
由该文 (5)，$\sum_{j\le n}u_j=\pi(n-x_n/2)+O(1)$，误差对每个 $n$ 一致。故把 $u$ 加入平移表后，任意 $h$ 个相邻指标的和与 $\pi\sum(1-y_j/2)$ 只差统一常数，在极限中仍如此。送 $h\to\infty$ 得 $u$ 对不变族的条件均值为 $\pi(1-\lambda/2)$。这里 $\lambda$ 仍是原表的逐点平均。对该文 (4) 先在每个倍频段上用正弦的凹性，再在不变分量上用一次，即得 (7)。可以先对左侧取到上极限的子列。一般 $M$ 改取下方二进数，$P_n\le1/(n+1)$ 和盒和倍增给 (6) 中 $o(1)$ 的误差。

由[严格普通幂上界](../large-charge/magneticpower.md)和[反射下界](../os/reflection.md#所有尺度的幂次)，$p$ 在 $(0,2)$ 的固定紧段内。故有统一的 $c_1>0$ 使
$$
         \frac{\sin(\pi p/2)-E\sin(\pi\lambda/2)}{\pi}
                          \ge c_1 E(\lambda-p)^2 .
$$
这是在 $p$ 处减去切线后的二次下界。取 $\eta=c_1(ce/8)^2$，(6) 与 (7) 即给 (5)。已知[对数级下界](axis/lower.md)，尚未得到 (6) 所需的系数。

## 与有号反演合用

在[平均反演 (2)](average.md#一个可在原格计算的量)中，可以指定每段所用的维数为
$$
                           d_N=(3-x_N/N)/2 .
$$
若这份指定版本成立，那里所得非高斯共形子列还能要求原格二点局部强 $L^2$ 收敛，且原列有所有 $\sigma<3-2\Delta$ 的历史界。事实上最终取到的经验律是前缀极限的弱极限，也可对角化为一个前缀极限。$p=3-2\Delta$ 由有界增量取平均得到。在这一律上，平均反演的双团论证给每份样本的分离二点都是同指数幂核，允许系数为零。接触质量在倍率二归一换元下只能减小，所以由不变性，几乎处处只可能是纯接触或无接触。于是 $\lambda\in\{0,p\}$，又 $E\lambda=p>0$，故 $\lambda=p$ 几乎处处。用 (1)、(4) 即得加强。只问同列选择和纯幂二点时，指定维数的**四点**平均反演一项就足够，尚不推出高阶共形。
