# 极限 Wolff 簇与独立白噪声

## 定理

取[条件磁场](quenched.md)的三维无限体积自由态、两轴 Wolff 簇和方差尺度 $N_R=(R^3 X_R)^{1/2}$。本页假设 $\beta_\chi\le\beta\le\beta_m$ 且[标准柱曲率](../lee/spectrum.md)一致有界。**不假定纯接触或无接触。** 若

$$
 \Phi_R=N_R^{-1}\sum_x s_x\delta_{x/R}\ \Longrightarrow\ \Phi ,
$$

记单分量极限二点测度为 $K(dx,dy)$。采用[接触分解](field.md)的记号，取单分量的接触系数 $\alpha\ge0$，

$$
 K(dx,dy)=\alpha\,dx\,\delta_x(dy)+k(y-x)\,dx\,dy .
$$

可以在进一步子列上取两族随机局部有限正测度 $\mu^a_j$，$a=1,2$、$j\ge1$。每个非零测度都无原子。两族的联合分布不要求独立。存在以下**分布分解**，

$$
 \boxed{\qquad
 \Phi^a=\Psi^a+\sqrt{\alpha}\,W^a,\qquad
 \Psi^a=\sum_{j\ge1}\epsilon_j^a\mu^a_j .
 \qquad}                                                                \tag{1}
$$

$\epsilon_j^a$ 是彼此独立的公正符号，$W^1,W^2$ 是独立标准白噪声。这些附加变量全部独立于测度族，且符号与白噪声独立。级数对每个紧支光滑测试在均方中收敛，给出温和随机分布，并且

$$
 \mathbb E\sum_j\mu^a_j\otimes\mu^a_j=k(y-x)\,dx\,dy.                    \tag{2}
$$

簇测度的联合律可能依赖所取子列，$\Psi$ 的场律由 $\Phi$ 唯一确定。$\Psi$ 继承空间对称性、内部 $O(2)$、反射正性和聚簇。在分离点它与 $\Phi$ 有相同的 Schwinger 函数和相同的重构。这里尚未证明 $\alpha=0$。

这种用随机符号还原磁场的思想可与 [Camia–Newman 的平面 Ising 簇测度](https://arxiv.org/abs/0812.4030)及 [Camia–Conijn–Kiss](https://arxiv.org/abs/1507.01371)对照。下文直接处理当前两套相关的随机幅度与簇，并识别小簇尾在可能有接触质量时的全部剩余方差。没有假设三维簇边界的几何极限存在。

## 簇和协方差的共同紧性

以下对一个轴写出，两轴总在同一列上抽取。对格点簇 $C$ 写

$$
 \mu_{R,C}=N_R^{-1}\sum_{x\in C}|X_x|\delta_{x/R},\qquad
 V_R=\sum_C\mu_{R,C}\otimes\mu_{R,C}.
$$

这里 $X_x$ 是这一个自旋分量。$V_R$ 给出已知两个轴的全部幅度和无符号边记录后的条件协方差。对任意非负 Schwartz 函数 $w$，任意整数 $p\ge1$，由条件 Jensen 及[统一矩界](field.md)，

$$
 \mathbb E V_R(w,w)^p\le \mathbb E|\Phi_R^1(w)|^{2p}\le C_{p,w} .
$$

第二轴同理。取处处正的 $w(x)=e^{-\sqrt{1+|x|^2}}$，按质量 $\mu_{R,C}(w)$ 从大到小排列，平局任意可测打破，有限时补零。记所得测度列为 $\mu_{R,j}$。在单点紧化空间取 $w\mu_{R,j}$ 和 $(w\otimes w)V_R$ 的共同弱收敛子列，条件方差的界保证总质量紧。可同时保留磁场。不会有质量留在无穷点，因为 $\sqrt w$ 仍为 Schwartz 函数，在 $|x|>L$ 时 $w(x)\le e^{-L/2}\sqrt{w(x)}$。协方差见此于任意一槽，单簇质量的平方再由协方差控制。回到普通空间并去掉乘子，记极限为 $\mu_j,V$。

局部弱收敛和一致高矩给 $\mathbb E V=K$。对任何固定 $m$，减去前 $m$ 项后仍是正测度，故

$$
 D=V-\sum_j\mu_j\otimes\mu_j
$$

是正测度。这里的正性指对非负二变量测试积分非负。特别地，固定 Lebesgue 零测集在任一坐标槽上的 $V$ 质量为零，所有 $\mu_j$ 在该集合上也给零质量，结论几乎必然成立。因此下文可在一列确定的立方网格和有理矩形上同时读数。

## 远离对角线的尾

给定紧盒 $B$ 和 $\delta>0$，有一致界

$$
 \mathbb E\sum_{C:\operatorname{diam} C\ge\delta R}\mu_{R,C}(B)
 \le C_{B,\delta}.                                                        \tag{3}
$$

确实，任一点所在簇若有如此直径，就须连到距它至少 $\delta R/3$ 的方壳。由[一臂上界](../continuity/arm.md)及有界曲率给出的[固定比例面比较](../lee/plateau.md)式 (4)，此概率至多 $C\sqrt{g(\lfloor c\delta R\rfloor)}\lesssim_\delta\sqrt{X_R/R^3}$。其中 $g(l)=G(le_1)$，最后一步用位置比较和固定倍数易感率比较。求和并除以 $N_R$ 即证。此处只使用上界。

若两个有界紧支测试 $f,h$ 相距至少 $\delta$，支撑含于 $B$，绝对值至多一，则

$$
 \sum_{j>m}|\mu_{R,j}(f)\mu_{R,j}(h)|
 \le \frac{V_R(w,w)^{1/2}}{\sqrt{m+1}\inf_B w}
      \sum_{C:\operatorname{diam} C\ge\delta R}\mu_{R,C}(B).
$$

右边先一致于 $R$ 再令 $m\to\infty$，依概率趋零。对连续测试先固定 $m$ 取极限，再令 $m$ 增大，得 $D$ 只支在对角线上。该论证容许一个格点簇在极限中有不连通的测度支撑。

## 细网格读数

固定有界立方体 $B_0$，按各轴等分成边长 $l$ 的小立方体 $B$，取一列嵌套二进划分。记 $v(B,H)=K(B\times H)$，$V(B,H)=V(B\times H)$。由局部可积性和位移形式，

$$
 v(B,B)\le C_{B_0}l^3,\qquad
 \sum_{B,H} v(B,H)=K(B_0\times B_0) .
$$

先由[条件簇矩与 Wick 界](quenched.md)再取极限得

$$
 \mathbb E V(B,B)^2\le3v(B,B)^2,\qquad
 \operatorname{Cov}(V(B,B),V(H,H))\le2v(B,H)^2.
$$

第二式包含 $B=H$，在两块不同时不要求其极限协方差为零。于是有两条结论。

* 几乎必然所有 $\mu_j$ 都无原子。事实上 $\sup_j\mu_j(B)^4\le V(B,B)^2$，对全部小盒求期望和得 $O_{B_0}(l^3)$。若其中某个测度含质量至少 $a>0$ 的原子，左边的和至少为 $a^4$。令 $l\downarrow0$，再用可数个 $a,B_0$。
* 设 $D_0(B_0)$ 表示 $V$ 在 $B_0$ 内对角线的总质量。由 Cauchy–Schwarz，$v(B,H)\le C_{B_0}l^3$。因而

$$
 \operatorname{Var}\sum_B V(B,B)
 \le2\sum_{B,H}v(B,H)^2\le C'_{B_0}l^3.
$$

嵌套小盒的同盒对集合递减至对角线，故左侧随机和几乎必然趋于 $D_0(B_0)$，均值趋于 $\alpha |B_0|$。于是 $D_0(B_0)=\alpha |B_0|$ 几乎必然。

由于所有单簇测度无原子，$V$ 的对角项完全来自 $D$。取可数决定类得到

$$
 \boxed{\quad V=\sum_j\mu_j\otimes\mu_j+\alpha\,dx\,\delta_x(dy)
         \quad\text{几乎必然}.\quad}                                      \tag{4}
$$

这证明了 (2)。细网格两步本身没有使用曲率，曲率用于排除 (3) 中宏观尾可能留下的非对角余项。

## 对条件特征函数取极限

对每轴合并一个有限的实测试线性组合 $f$，给定无符号记录后特征函数为 $\prod_j\cos\mu_{R,j}(f)$。取 $f$ 紧支光滑。第 $m$ 项以后的绝对最大参数至多为 $\|f/w\|_\infty V_R(w,w)^{1/2}/\sqrt{m+1}$，尾的平方和至多 $\|f/w\|_\infty^2 V_R(w,w)$。因而先对前 $m$ 项保留乘积，对尾用 $\log\cos z=-z^2/2+O(z^4)$，所得误差一致依概率趋于零，遇到大参数时仍用原特征函数绝对值至多一。平方和的尾在固定 $m$ 时是 $V_R(f,f)-\sum_{j\le m}\mu_{R,j}(f)^2$。由 (4)，先送 $R$ 再送 $m$ 后，两轴的联合条件特征函数为

$$
 \prod_{a=1}^2\left[
    \exp\!\left(-\tfrac\alpha2\|f_a\|_2^2\right)
    \prod_j \cos \mu^a_j(f_a)\right].
$$

这里的条件指极限测度族。严谨地说，极限前可在上述收敛式乘任一有界连续的测度记录测试，再取联合期望，即确定这个条件特征函数。于是可在扩大的空间以独立符号与白噪声实现 (1)。

单轴符号和的均方由 (2) 控制，从紧支测试可连续延拓到 Schwartz 空间，因右边的二次型在 $|f|$ 上受 $K$ 的一致 Schwartz 半范数上界控制。取加权 Hermite 基，使用[场紧性](field.md)中的可和权，均方级数也可在一个固定负阶加权 Hilbert 空间中收敛，故存在温和随机分布版本。以下只使用其律。

## 去掉白噪声

特征泛函除以从不为零的白噪声因子唯一确定 $\Psi$。这直接传递相应的空间平移、旋转、内部正交变换及反射不变性。对严格在半空间内的实测试族 $f_i$，以 $\vartheta$ 表示镜像，因 $f_i$ 与 $\vartheta f_j$ 支撑不交，

$$
 \mathbb E e^{\mathrm i\Phi(f_i-\vartheta f_j)}
 =e^{-\alpha\|f_i\|_2^2/2}
  \mathbb E e^{\mathrm i\Psi(f_i-\vartheta f_j)}
  e^{-\alpha\|f_j\|_2^2/2}.
$$

反射 Gram 矩阵的对角可逆缩放保正。再由特征函数的线性组合稠密，得 $\Psi$ 的反射正性。对两个相距充分远的平移测试，白噪声因子同样分解，故聚簇传递。用 (1) 的独立性和 Jensen，任一实测试的绝对 $p$ 阶矩不超过 $\Phi$ 的对应读数，故所需的阶数增长仍成立。所有互相分离的矩和严格有序时间上的矩都与 $\Phi$ 相同，因而按[重构结论](field.md)，两者的 Wightman 函数一致。若 $k=0$ 则 $\Psi=0$。

## 全尺度增幅的簇判据

仍在相同假设下，取 $B=[-1,1]^3$ 和第一轴，令
$M_R=\max_C\mu_{R,C}(B)$。下列三项等价。

* 有 $c,\eta>0$ 使 $X_S/X_R\ge c(S/R)^\eta$ 对所有 $S\ge R\ge1$ 成立。
* 没有纯接触子列 (1)（此处指[纯接触定义](quenched.md)中的式 (1)）。
* 有 $b,p>0$，使充分大的所有 $R$ 上 $\Pr(M_R\ge b)\ge p$。

前两项等价只用单调性。若没有统一增幅，则每个整数 $m\ge2$ 都可选任意大 $r$ 使 $X_{m^2r}/X_r<1+1/m$，否则对固定倍率迭代即得统一正幂。取 $R=mr$ 就给纯接触子列。反向立即成立。

纯接触时 $M_R\to0$ 见[条件簇结论](quenched.md)。若第三项失败，取一列 $M_R\to0$ 依概率，联合抽取上述极限。所有 $\mu_j$ 在 $B$ 上都为零，因而 $K$ 在 $B\times B$ 的非对角部分为零。由[分离解析性](field.md)或轴向谱比较，非对角部分处处为零，于是为纯接触子列。零接触以外的剩余质量不能逃到这个 $B$ 内的分离对看不见的位置。

另有直接的量化版本。令 $A,D\subset B$ 互距至少 $\delta>0$。则以 $b_C=\mu_{R,C}(B)$，由 Hölder 和 (3)，

$$
 \begin{aligned}
 \mathbb E V_R(A,D)
 &\le\mathbb E\sum_{\operatorname{diam} C\ge\delta R} b_C^2\\
 &\le C_{\delta}\left(\mathbb E\sum_C b_C^4\right)^{1/3}
 \le C'_{\delta}(\mathbb E M_R^4)^{1/6}.
 \end{aligned}
$$

最后一步用 $\sum b_C^4\le M_R^2 V_R(B,B)$ 及其二阶矩界。这个下限判据依然需要真实格点上的大簇输入，单有穿过宏观环带的事件概率还不够。
