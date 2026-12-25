# 从近对角二点质量到正时间的四点检验

**研究推导，待复核。** 不对高分量增加假设。将[两色热浴的多项式](../../cascade/bath.md#低次多项式不改盒外预测)用于整个磁窗，可把所有快模的质量同时压到二点测度的一条窄带内。在此基础上给出只读**正时间**自相关的判据。它适用于[单层](../response/slice.md)和[稀疏层](../response/sparse.md)，不需检验整个 Gibbs 空间的谱隙，也不要求两时刻联合高斯。尚未证出判据中的严格不等式。

## 热浴时间与欧氏时间分开

模型、$\beta_*,\nu,\mathcal X_R$ 见[前批设定](../response/README.md#模型和判据)。这里的额外时间是对整个三维平衡样本作随机更新的时间。把格点按坐标和的奇偶着色。$P_0,P_1$ 分别是给定其中一色全部自旋的条件期望，
$$
 A=(P_0+P_1)/2,\quad K=I-A,\quad P(t)=\exp(-tK).
$$
$0\le A\le I$ 是正自伴压缩。$P(t)$ 是速率一的 Poisson 时钟，每次选一色保留，按条件律独立重抽另一色。不固定任何分量的振幅。给定一色后的独立性由有限个异色点的 Gibbs 规格给出，再取条件期望即可。不必先在无限格上构造连续路径。

令 $U=\sum_i u_i s_i^1$，$u$ 为有限支实表。对整数 $k\ge1$ 写
$$
 B_k(u)=\sum_{|i-j|_\infty\le k}|u_i u_j|\nu(s_i^1s_j^1).
$$
有绝对常数 $C$ 使
$$
 \boxed{\quad
  \langle U,\mathbf1_{[k^{-2},1]}(K)U\rangle
       +\langle U,(I-P(k^2))U\rangle \le C B_{3k}(u).
 \quad}                                                       \tag{1}
$$
不要求周期上的均匀谱隙或四点 Wick。下面给出证明，它也适用于具有同样局部条件独立性和非负二点的 Ising。

## 有限次数控制整段快谱

令 $T_j(\cos\theta)=\cos(j\theta)$。当 $k\ge2$ 时取
$$
 p_k(a)=\frac{1}{k^2}\left(k+2\sum_{j=1}^{k-1}(k-j)T_j(a)\right)
       =\frac{\sin^2(k\theta/2)}{k^2\sin^2(\theta/2)},\qquad
               0\le a=\cos\theta\le1 .
$$
有 $0\le p_k\le1$、$p_k(1)=1$ 和
$$
 1-p_k(a)\ge c\min(1,k^2(1-a)).
$$
确实 $k\theta\le 2\pi$ 时在 $1-p_k$ 的和中保留 $1\le j\le k/2$，用 $1-\cos(j\theta)\ge c j^2\theta^2$。否则 $\sin(\theta/2)\ge\theta/\pi$，给出 $p_k\le1/4$。故 (1) 左侧至多为 $C\langle U,(I-p_k(A))U\rangle$。$k=1$ 时直接用 $I-A$ 代替 $I-p_k(A)$。

对任意支撑相隔图距离至少 $k+1$ 的两份局部函数 $F,G$，有
$$
                 \langle G,(I-p_k(A))F\rangle=0 .                 \tag{2}
$$
一次 $A$ 令支撑至多扩大一格，且在 $F,G$ 支撑不交时有 $\langle G,AF\rangle=\langle G,F\rangle$，因为给定任一色后两个函数在待抽色上使用不交点集。迭代即得 (2)，同理可用于 $k=1$。将格子分割为边长 $k$ 的整点方块，$U_D$ 为相应部分。一个方块仅与有界多个方块可能配对。用 $0\le I-p_k(A)\le I$、Cauchy 及 $2ab\le a^2+b^2$，
$$
 \langle U,(I-p_k(A))U\rangle
       \le C\sum_D\|U_D\|_2^2\le C B_{3k}(u).
$$
最后一步只用二点非负。这里利用了多项式的空间支撑，不能对连续时间热浴直接断言 (2)。

## 用于三种窗

记 $Y_R=(\sum_i u_i s_i^a)_{a=1}^N$，用单分量标准差再除一次，以下已将其吸入 $u$。取下列任一窗，沿相应的共同收敛子列。窗非负、非零，故该标准差有正底。体积窗用 $X_R/R$ 向上二进纪录，或更一般地用 $X_r/X_R\lesssim (r/R)^\zeta$、$\zeta>0$ 的无接触纪录。令 $k=\lceil R\sqrt t\rceil$，$0<t<1/100$。依次有
$$
 B_{3k}(u)\ \lesssim\
 \begin{cases}
     ((k+1)/R)^\zeta & \text{光滑体积窗},\\
     ((k+1)/R)^\alpha & \text{单层窗，按单层稿 (1)},\\
     \displaystyle\sum_{n\ge m} b_n & \text{稀疏层窗},
 \end{cases}
 \qquad m=\max(0,\lfloor\log_2(R/(3k))\rfloor).
                                                                    \tag{3}
$$
体积情形每点系数为 $O((R^3\mathcal X_R)^{-1/2})$，按位移求和即得，超过 $R$ 的固定倍数用盒比较。单层情形每点系数为 $O((R\mathcal X_R)^{-1/2})$，用[单层稿 (4)](../response/slice.md#时间增量)在面上逐壳求和。稀疏层的 $b_n$ 与估计正是[稀疏层稿 (5)](../response/sparse.md)，$\sum b_n<\infty$。因此三者都有
$$
 \lim_{t\downarrow0}\limsup_R
       \langle Y_R^1,(I-P(tR^2))Y_R^1\rangle=0.                     \tag{4}
$$
同样 (1) 给出 $Y_R^1$ 的 $R^2 K$ 谱测度在 $[0,\infty)$ 紧。无需定速收敛到某个静态协方差。

以平稳时间 $0,tR^2$ 的同一磁窗为 $X,Y$。所有分量的任意固定阶矩一致有界，见[单窗偶矩](../../amplitude/tilt.md#一根外腿的高阶相对估计)。实际还有一致次高斯尾。故 $D=\mathbb E|X-Y|^2$ 充分小时
$$
 \mathbb E\|XX^{\mathsf T}-YY^{\mathsf T}\|_{\rm F}^2
          \le C D\log(e/D).                                        \tag{5}
$$
在 $|X|+|Y|\le A$ 上用 $A^2|X-Y|^2$，其余用四次矩的尾部 $Ce^{-c A^2}$，取 $A^2=C'\log(e/D)$。$D=0$ 时按连续性。由 (4) 和 (5)，每个 $Y_R^aY_R^b$ 的 $R^2 K$ 谱测度也紧，因为在 $[1/t,\infty)$ 上 $1-e^{-t\lambda}\ge1-e^{-1}$。

## 仅用正时间的检验

在上述子列上再取子列，令下列 Laplace 变换收敛，
$$
 \begin{aligned}
 c_R(t)&=N^{-1}\mathbb E(X\cdot Y)\longrightarrow c(t),\\
 h_R(t)&=\mathbb E(X\cdot Y)^2\longrightarrow h(t).
 \end{aligned}
$$
第二行表示内积的平方取期望。两行是 $R^2 K$ 的非负谱测度的 Laplace 变换，第二行用 $N^2$ 个二次读数的谱测度求和。由紧性，收敛包含零点，两个极限在零点右连续。极限或依赖再取的子列。$c(0)=1$，而 $h(0)$ 只由静态极限决定。

取 $G\sim\mathcal N(0,I_N)$，令
$$
      I_N(a)=\mathbb E\frac{|G|^2}{a+|G|^2},\qquad a>0.
$$
对上述窗，以下三项等价。

* 同一静态极限非高斯。
* 同一静态场重构的 $W_4^{\rm tr}\ne0$。
* 存在有限的 $a>0,t>0$ 使
  $$
     \boxed{\qquad h(t)+aN c(2t)< \frac{N^2 c(t)^2}{I_N(a)} .\qquad} \tag{6}
  $$

还可只试正整数 $a$ 和正有理数 $t$。若静态非高斯，可固定一个 $a$ 对所有充分小的正 $t$ 使用，而且可用原静态子列上的一致严格余量。这里不需要两个热浴时刻的联合律由两点决定。

**高斯时不能严格。** 设 $m=\mathbb E[Y\mid\text{零时刻全部自旋}]$，自伴性给出 $\mathbb E|m|^2=N c_R(2t)$。对随机正定矩阵 $L=aI_N+XX^{\mathsf T}$ 用两次 Cauchy 及条件 Jensen，
$$
 \begin{aligned}
 N^2 c_R(t)^2
 &\le\mathbb E(X^{\mathsf T}L^{-1} X)\ \mathbb E(m^{\mathsf T}L m)\\
 &\le \mathbb E\frac{|X|^2}{a+|X|^2}\,
                         (a N c_R(2t)+h_R(t)).
 \end{aligned}                                                      \tag{7}
$$
若静态极限高斯，零时刻向量按所选单位趋于 $G$。单层、稀疏层情形用各自的体积平滑逼近。第一因子有界收敛即排除 (6)。

**严格亏损给出某个正时间。** 单层和稀疏层由各自的[单层判据](../response/slice.md#半径与结论)及[稀疏层判据](../response/sparse.md#构造)，非高斯等价于重构截断四点非零，也等价于单轴四阶矩严格小于三。体积正窗也有此结论。确实若该窗亏损为零，在它严格为正的小球内任取四个光滑测试，用[实锥累积量估计](../response/ising.md#锥内矩阵与复变量)直接得到四腿的联合累积量为零。再按[互异点解析及对角消去](../response/slice.md#内部轴和重构)推至全场。反向及重构同该页。

由球面对称 $\mathbb E (X^1)^4=3\mathbb E|X|^4/[N(N+2)]$。故在非高斯情形
$$
 h(0)<N(N+2)
       =\lim_{a\to\infty}\left(\frac{N^2}{I_N(a)}-aN\right),
$$
末式只需 $I_N(a)=N/a-N(N+2)/a^2+O_N(a^{-3})$。先固定足够大的整数 $a$，再取充分小的正 $t$，即有 (6)。用 (4)–(5) 的一致性及零时刻的矩收敛，严格余量可在再取子列以前选定。

## 如何使用及限制

(7) 还可在原格上读成零时刻模长分布的必要条件。要证 (6)，只需要一个磁自相关下界、一个两倍时刻的磁自相关上界和一个二次读数自相关上界。后三项在正时间可只看 $R^2 K\le L$，因为各自尾部至多 $C_N e^{-tL}$，留出严格余量即可。相比[固定格差的低谱条件](../../cascade/bath.md#低谱与定时自相关)，这里使用磁窗本身，允许任意有限 $N\ge3$，代价是还须比较两种不同读数的低谱质量。

单有 (1) 不能给 (6)。例如取所有模式在极限中都集中在零频率，$c(t)=1$、$h(t)=N(N+2)$，仍满足这些紧性估计和 (7)。目前没有证明真实格点在某个正时间越过 (6) 的界限，也未把热浴时间认作重构场的物理时间。

## 精确的变分式

还有一个定量加强，不需要取热力学或标度极限。对任意有限零场铁磁球面二分图上的非负磁窗，按单分量方差一归一化，记 $d_R=1-\mathbb E(X^1)^4/3$。热浴时钟可乘任意固定正速率。仍取上面的 $c_R,h_R$，有
$$
 \boxed{\qquad
 d_R=\sup_{a>0,\,t>0}\frac{a^2}{N(N+2)}
   \left[\frac{N^2 c_R(t)^2}{h_R(t)+aN c_R(2t)}-I_N(a)\right].
 \qquad}                                                          \tag{8}
$$
也适用于本文的无限体积窗。在选定的静态极限上，右边可直接换成 $c,h$，左边为 $\lim_R d_R$。此处正时间的每一项都给下界，系数不损失。

先证只涉及一时刻的估计
$$
 \left|\mathbb E\frac{|X|^2}{a+|X|^2}-I_N(a)\right|
                       \le \frac{N(N+2)}{a^2}d_R.                   \tag{9}
$$
由[单轴零点乘积 (3)](../../traceaxis/tilt.md)，
$$
 \varphi(r)=\mathbb E e^{\mathrm i r X^1}
   =e^{-\gamma r^2/2}\prod_j(1-\lambda_j r^2/2),\qquad
 \gamma+\sum_j\lambda_j=1,\quad \sum_j\lambda_j^2=d_R ,
$$
参数均非负，末式比对对数四次系数即得。令 $u_j=\lambda_j r^2/2$。当所有 $u_j\le2$ 时，各因子模至多一，且 $|1-u-e^{-u}|\le u^2/2$ 对 $u\ge0$ 成立。逐项替换并取极限得
$$
               |\varphi(r)-e^{-r^2/2}|\le d_R r^4/8 .
$$
若有 $u_j>2$，右侧大于二，仍然成立。此论证也可只在有限图上作再传到固定窗极限。由各向同性，对独立的标准 $N$ 维高斯 $G$ 有
$$
       \mathbb E e^{-s|X|^2}=\mathbb E_G\varphi(\sqrt{2s}|G|).
$$
与高斯参考的差至多 $d_R s^2 N(N+2)/2$。乘 $a e^{-as}$ 后在正半轴积分即得 (9)。

由 (7)、(9)，(8) 右边不超过左边。反向，先对每个固定 $a$ 送 $t\downarrow0$，商变为
$$
 \frac{N^2}{aN+N(N+2)(1-d_R)}
      =\frac N a-\frac{N(N+2)(1-d_R)}{a^2}+O_N(a^{-3}).
$$
再送 $a\to\infty$ 得等号。极限版本先对每个固定 $a,t$ 传下界，商的分母在有限时间严格正，因为 $c(2t)$ 是质量一的紧极限谱的 Laplace 变换。再用 (4)–(5) 及同一展开取反向界，不交换上确界与极限。
