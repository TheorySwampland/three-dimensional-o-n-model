# 夹角联合测试的负分数模矩判据

**条件推导，待复核。** 在[物理循环空间](physical.md#物理空间)中，取两处分别可实现的代数
$$
            M=\mathcal N(Q^c)\cap \mathcal N(W)
$$
和要扩大的测试区 $D\supset Q^c$，$Q,W$ 有界。对时间零一枚固定小窗，只要在目标时间段上知道它分别属于两处，就可用 $D$ 上联合读数的一个单侧模矩，把零附近的交换延到整段。所需模矩尚未从[夹角的容量](../action/capacity.md)取得。它不涉及代数包含的指数。

## 两个相反的能谱

先作一般论证。设 $H\ge0$，$H\Omega=0$，$\Omega$ 在冯诺依曼代数 $M$ 上分离。不假设它循环，令 $p$ 投到 $\mathcal H_M=\overline{M\Omega}$，$\Delta,J$ 为限制在 $\mathcal H_M$ 上的模算子和模共轭。若 $X$ 为有界算子，且在开区间 $I$ 上
$$
                     X(t)=e^{itH}X e^{-itH}\in M ,
$$
则对任意 $0<\theta<1/2$，向量函数
$$
                      t\longmapsto \Delta^\theta X(t)\Omega
$$
在 $I$ 内实解析。这里没有将 $\mathcal H_M$ 当作能量的不变空间。

确实，在 $I$ 内同时有
$$
          X(t)\Omega=e^{itH}X\Omega,\qquad
          \Delta^{1/2}X(t)\Omega=J e^{itH}X^*\Omega .                 \tag{1}
$$
在任一紧子区间 $I_0$ 上取实截断 $\chi_n$，于 $I_0$ 的固定邻域为一，支在 $I$ 的固定紧段上，且
$$
      0\le\chi_n\le1,\qquad
          \|\chi_n^{(j)}\|_1\le C(C n)^j,\qquad 0\le j\le n .
$$
可将稍宽区间的示性函数与 $n$ 份半宽 $c/n$ 的均匀概率核卷积，再以一个小固定光滑核卷积。每次微分用一份尚未微分的均匀核，全变差范数即为 $n/c$。

置 $u_n(\lambda)=\int e^{-i\lambda t}\chi_n(t)X(t)\Omega\,dt$。由 (1) 的图范数连续性，可以将 $\Delta^{1/2}$ 移入积分。两份 Fourier 变换的范数均不超过 $C\|X\|$。在 $\lambda<0$ 时第一份另有上界 $C\|X\|(Cn/|\lambda|)^n$，因谱点 $E\ge0$ 时 $|\lambda-E|\ge|\lambda|$。在 $\lambda>0$ 时第二份有同样上界，因 $J$ 反线性。用谱测度的 Hölder 不等式，$a=\min(2\theta,1-2\theta)$，得
$$
        \|\Delta^\theta u_n(\lambda)\|
             \le C\|X\|\min\big(1,(Cn/|\lambda|)^{a n}\big).
$$

为取 $k$ 次导数，用 $n=\lceil(k+2)/a\rceil$，在 $Cn$ 处分开逆变换积分，所得 $I_0$ 上的导数界为
$C\|X\|(Cn)^{k+1}\le C_\theta^{k+1}k!\|X\|$。
这证明了实解析性。

## 从标量到整个联合读数

对有界算子 $Y$，若存在任意小的 $\theta>0$ 满足
$$
             pY\Omega,\ pY^*\Omega\in
                           \operatorname{Dom}\Delta^{-\theta},       \tag{2}
$$
则 $\omega([X(t),Y])$ 在 $I$ 上实解析。事实上把
$\langle Y^*\Omega,X(t)\Omega\rangle$
写成 $\langle\Delta^{-\theta}pY^*\Omega,\Delta^\theta X(t)\Omega\rangle$，另一项用 $X^*$。若在任意非空开子段上为零，即在 $I$ 上为零。只要求对每个 $Y$ 各自有一个正指数，可将其缩到 $1/4$ 以下。

在三维自由 XY 的物理循环空间上，$M$ 的分离性由[远处实制备](physical.md#保持同一循环空间的局部制备)取得。设 $X(t)\in M$ 对整个 $I$ 成立，且在非空开子段上已有 $X(t)\in\mathcal N(D)$。假设 (2) 对 $D$ 上全部真实有界算子列的压缩 $Y=b(Y_R)$ 成立。则
$$
                  X(t)\in\mathcal N(D) \qquad (t\in I).               \tag{3}
$$

确实，取上述稠密制备 $v=[A]\Omega,\ w=[B]\Omega$，让 $A,B$ 支在 $Q^c$ 的物理有界远处并使它们及伴随保持物理循环空间。真实乘积 $A^*Y_R B$ 仍支在 $D$，其压缩正是 $b(A)^*Yb(B)$。而 $b(A),b(B)$ 与 $X(t)$ 在整个 $I$ 上对易，故对这份新读数的标量结论正给 $\langle v,[X(t),Y]w\rangle=0$。这一步未假设普通 $Y_R$ 保持物理能量紧性。

若只需对支在**固定有界物理窗**内的每个读数列证明 (2)，也得到这些读数的 (3)。远处制备只把读数扩大到另一有界窗。再有[远端删除](tail.md#有界区制备上的远端删除)时，可对无界读数在真空及各份有界支撑制备上作同一替换，保留 $D$ 在有界窗内的部分。这里对所选大窗 $U$ 要求 $U^c\subset D$，而 $D$ 中的测试只用 $D\cap U$ 一侧作恒等，恢复作用于原先大窗以外。按稠密性得到整个 (3)。

对严格类空的坐标矩形 $W$ 和以源为中心的方窗 $Q$，时间区间可按[方窗的传播](../action/unit.md)和[单矩形的传播](../intersect/angle.md)取得。$D=Q^c\cup A$，其中 $A\subset W$ 为角格，源与 $D$ 有正间隙时，小时间的 (3) 只用一个更小的方窗。因此 (2) 足以给这一角的欧氏时间。

## 真空小概率事件的方向

给 $w\in\mathcal K_0$。若存在 $C<\infty,\ a>0$，对 $M$ 中每个正交投影 $q$ 有
$$
                    \|q w\|^2\le C\,\omega(q)^a ,                    \tag{4}
$$
则 $p w\in\operatorname{Dom}\Delta^{-\theta}$ 对 $0<2\theta<a/(1+a)$ 成立。条件只检测 $M$ 中的真空稀有事件，$w$ 取测试的两种真空向量即可。

为证这一点，取 $m\in M$，$q=\mathbf1_{[\lambda,\infty)}(|m^*|)$。则
$$
   |\langle w,m\Omega\rangle|
     \le \lambda\|w\|+
             C^{1/2}\|m\Omega\|\,(\|m^*\Omega\|/\lambda)^a ,
$$
因为 $\|(1-q)m\|\le\lambda$ 且 $\omega(q)\le\|m^*\Omega\|^2/\lambda^2$。在 $\operatorname{Dom}\Delta^{1/2}$ 中用 Tomita 图核心，右端两范数可换成 $\|v\|,\|\Delta^{1/2}v\|$，左端用任意 $v$ 代替 $m\Omega$。令 $v$ 遍历 $\Delta^{1/2}\le s$ 的单位向量，取 $\lambda=s^{a/(1+a)}$，得
$$
            \|\mathbf1_{(0,s]}(\Delta^{1/2})p w\|
                               \le C' s^{a/(1+a)} .
$$
二进求和即得所需。

还有一个等价于存在某个正分数矩的检验。只要求对每个 $w$ 有 $0<a<1$ 和 $C<\infty$，使
$$
          |\langle w,m\Omega\rangle|
               \le C\|m\Omega\|^{1-a}\|m^*\Omega\|^a
                         \qquad(m\in M).                              \tag{5}
$$
充分性同上，对 $\Delta^{1/2}\le s$ 得 $C s^a$。反向由 (2) 及谱插值直接有 (5)，取 $a=2\theta<1$。这比只在算子范数单位球上做紧性多了一项齐次估计。对 $w=b(Y_R)\Omega$，[由信息容量得到的一致绝对连续](../action/graph.md#一致绝对连续性)估计的是 $m\Omega$ 下 $D$ 上真实小概率测试的读数。式 (4) 则估计 $w$ 下 $M$ 上投影的读数，方向与幂次均有待补足。
