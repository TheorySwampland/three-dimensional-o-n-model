# 在固定比例的好尺度上积累小接线的严格幂

**研究推导，待复核。** 三维最近邻零场 XY，取 $\beta_\chi$ 的全格自由态。写 $T_i=\mathcal T_{2^i}$ 为[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，**不要求全尺度有界**。固定足够大的二幂 $B$，令 $r_i=B2^i$。小接线的记号取自[接线串联与分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)，
$$
       \tau_{i,j}=\tau(Q_{r_i},\partial Q_{r_j}),\qquad
       \mathcal C_{i,j}=T(Q_{r_i},\partial Q_{r_j}),\qquad i<j .
$$
前者是两组分别只锁成自由角时的点积，后者是两组全钉扎的相对角曲率。常数允许依赖 $B$。

## 结论

给定 $K<\infty$。存在 $\epsilon=\epsilon(K,B)>0$，对任意 $K'\ge K$ 都有
$$
 \boxed{\qquad
   \mathcal C_{i,j}\le C_{K',K,B}\,2^{-(1/2+\epsilon)(j-i)}
 \qquad}                                                                 \tag{1}
$$
只要 $T_i,T_j\le K'$，且 $[i,j]$ 内至少 $3/4$ 的指标满足 $T_l\le K$。指数与放宽后的端点门槛 $K'$ 无关。分数 $3/4$ 没有特殊意义。目标是[全区间小接线严格幂](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)的稀疏版本。下文只在一部分尺度使用压强检验。

## 两个端点

若 $T_i,T_j\le K$，则
$$
                  \tau_{i,j}\le C_K 2^{-(j-i)/2}.                         \tag{2}
$$
凡两端直径至多 $D r_i$、距离至少 $r_i/1000$，可用固定多个半径 $2^i$ 的片分割第一端，每片将远端增到自身四倍盒外，再用[六面标准柱比较](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)。取 $B\ge2^{16}$，曲率即有 $C_{B,D}K$ 上界。类似结论用于 $r_j$。

把远壳分成固定多个直径至多 $r_j/200$ 的小片。对各片与内盒分别接自由角，先预测到各自的外套壳，内盒用半径 $5r_i$，远片用绕片中心半径约 $r_j/40$。按[一对远角块 (4)](../../../ising-to-o-n/work/xy-cft/stress/hole.md#一对远处的角块)的证明，所需两份局部读数的界只用了上述两个尺度的曲率。用全格自由态的[任意块最大相关](../../../ising-to-o-n/work/continuity/maximal.md#结论)，再分片求和即得 (2)。小倍率只用一。需要时 (2) 的常数取至少一。

## 好尺度占正比例时的严格下降

先证明对任意固定 $\lambda>0$，
$$
 \lim_{h\to\infty}
  \sup\left\{
       2^{(j-i)/2}\tau_{i,j}:
       \begin{array}{l}
         T_i,T_j\le K,\ j-i\ge h,\\
         \#\{l\in[i,j]:T_l\le K\}\ge\lambda(j-i+1)
       \end{array}
            \right\}=0 .                                                \tag{3}
$$
空上确界取零。这里沿用[局部钉扎密度及牛顿核排除](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)。说明哪些估计只需单个小尺度，以及如何保证在取得牛顿核时仍有混合压强上界。

固定满足 $T_i\le K$ 的小尺度。以 $l=64r_i$，在 $l x+Q_{r_i}$ 读全钉角 $\alpha$ 的条件密度，条件为 $l x+\partial Q_{5r_i}$，除以其无条件密度得 $H_x^\alpha$，$x\in\mathbb Z^3$。记 $X_x=H_x^0-1$，$C_i(n)=E X_0X_{ne_1}$。以下均一致于这样的 $i$。

* [局部密度 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#局部钉扎密度)给 $0\le H_x^\alpha\le C_K$。两盒各自的近壳比较结合最大相关，给两小盒之间的 $T\le C_K/(1+|x-y|_\infty)$，$x\ne y$。距离有界时以小盒到自己外壳的曲率控制。故所引推导的单点加入 (4)、对称部分 (5) 均不需更大尺度的曲率。任意多个盒同时钉扎时，加入一盒的比值用 $H_x^0\le C_K$ 截住，再按单盒对各盒分片求和。
* 对 $q\to\infty$ 的场 $Z_q(f)=q^{-5/2}\sum_x f(x/q)X_x$，于是有[弱密度插入 (6)、(7)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#弱密度插入)的反号近似与正向指数矩。其极限抽取、平方一致可积、极限反射正性、矩界及分离聚簇仍成立。极限二点有径向连续代表 $C(r)$，$0\le C(r)\le C_K/r$，无接触质量。由[二维平面窗的凸性](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#牛顿核的取得)，$r C(r)$ 不增。这些步骤都没有用到所引文的两大组混合压强 (8)。
* 取 $q=2^t$，$t$ 为正整数。对任何固定 $a>0$，沿一个上述收敛子列有 $q C_i(\lfloor a q\rfloor)\to C(a)$。确实由[分离位移 (7)](../../../ising-to-o-n/work/continuity/maximal.md#从大盒方差到两块)，在编号距离 $\asymp q$ 处一个编号格步使协方差变化至多 $C_K/q^2$，以固定比例邻域的平均和连续核识别点值即可。

令 $b_i(t)=2^t C_i(2^t)$。由最后两点及反证抽列，
$$
   0\le b_i(t)\le C_K,\qquad
       \sup_{i:T_i\le K}\big(b_i(t+1)-b_i(t)\big)_+\longrightarrow0
                          \quad(t\to\infty).                            \tag{4}
$$
因此任意 $n\to\infty$ 时，$\sum_{t=1}^{n-1}|b_i(t+1)-b_i(t)|=o(n)$ 一致成立。因为向上的总量如此，向下的总量也只多一个常数。

反设 (3) 失败，记 $n=j-i\to\infty$。按[从零极限到接线](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#从零极限到接线)的远端分片、混合压强下界及一次中间反射，用 $T_j\le K$ 控制大端局部密度，得
$$
                 C_i(k)\ge c 2^{-n}\qquad
                     \text{某个偶数 }k\asymp 2^n .
$$
具体地，$\tau_{i,j}\gtrsim 2^{-n/2}$ 迫使至少一大端片与小端的曲率 $\gtrsim 2^{-n/2}$，故两份中心化的全钉零密度配对也至少此量级。反射面可取坐标为 $l$ 的整数倍。小端读数为立方标量，反射像是自身平移。用[近反射到远反射 (1)](../../../ising-to-o-n/work/continuity/prediction.md#结论)，以 $lk/2$ 和 $l2^t/2$ 为两次反射距离，得
$$
                      b_i(t)\ge c'\qquad (1\le t\le n-C_1) .                 \tag{5}
$$

至少 $\lambda(n+1)$ 个指标满足 $T_{i+t}\le K$。由 (4) 可在其中选 $t=t_n$，使 $t,n-t\to\infty$，且对任意固定整数 $u$，
$$
                          b_i(t+u)-b_i(t)\longrightarrow0 .
$$
对每个固定窗口长度，不合格的中心只占 $o(n)$，再作对角选取。按 $q=2^t$ 抽取极限。由 (5) 和径向单调性，$2^u C(2^u)$ 对所有整数 $u$ 是同一正常数，故 $C(r)=c_*/r$。由[反射零范数及聚簇](../../../ising-to-o-n/work/continuity/ergodic.md#四反射零范数与聚簇给出全部-wick-式)，这一极限是中心高斯场。

取两枚非负、不为零的光滑凸起 $f,g$，支撑于固定紧集，距离至少一。在这些 $q$ 上，两组物理盒的距离至少 $l q/2=32r_{i+t}$，故只用 $T_{i+t}\le K$ 即有[任意正强度混合压强 (8)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#所有正强度的指数矩)。传到极限后 $E e^{Z(uf+vg)}/(E e^{Z(uf)} E e^{Z(vg)})$ 对全部 $u,v\ge0$ 有共同上界，违反正协方差高斯律。这个选点步骤避免在另取更小尺度时丢掉压强控制。得证 (3)。

## 串联时跳过坏段

取 $\lambda=1/4$，选固定 $L$ 使 (3) 在长度至少 $L$ 时给系数 $1/(2C_K)$，$C_K$ 来自 (2)。把 $[i,j]$ 分成不交的连续 $8L$ 个指标的组，余段舍去。若全区间至少 $3/4$ 的指标好，至少固定正比例的整组各有一半以上指标好，长度有界时可放大常数。各此类组截至第一、最后一个好指标，所得区间仍长于 $L$，且好比例至少 $1/4$。设有 $p\ge c(j-i)/L-O(1)$ 个这样的区间。

在这些区间端点的整壳依次用[串联 (1)](../../../ising-to-o-n/work/lee/series.md#串联与分片)。每一段的内端均可增到相应整盒。所选的 $p$ 段各用 $1/(2C_K)$ 倍的平方根幂。相邻两段间无论有多少坏指标，只用一次 (2)，因为两端都满足原门槛 $K$。首尾至多各一次用 $C_{K'}$ 代替 $C_K$。乘起后
$$
                 \tau_{i,j}\le C_{K'}^2\,2^{-(j-i)/2}\,2^{-p} .
$$
无所选段时直接用 (2) 及长度有界。远倍率由[角度与双幽灵比较](../../../ising-to-o-n/work/lee/phase/angle.md#反向控制与等价判据)即得 (1)；剩下有界倍率由 $T_i\le K'$ 分片控制。对删边子图，相应曲率上界按 Rayleigh 比较保留。
