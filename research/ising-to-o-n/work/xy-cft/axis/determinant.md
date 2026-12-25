# 相邻平面磁化差的协方差行列式

**研究推导，待复核。** 固定三维最近邻零场自由 XY 在 $\beta_\chi$ 的状态。用一个平面到下一个平面的磁化增量，构造一条只涉及原格二点函数的标量序列。它的高斯互信息有带绝对常数误差的有限长度公式，低频指数决定其中一项，剩余为非负振幅离差。下文不把高斯互信息当成原自旋的互信息。

## 格点上的量

写 $G(n,z)=\langle s_{(0,0)}\cdot s_{(n,z)}\rangle$，$X_R=\sum_{|x|_\infty\le R} G(x)$。对 $n\in\mathbb Z$ 定义
$$
 h_n=\sum_{z\in\mathbb Z^2}
       [2G(n,z)-G(n+1,z)-G(n-1,z)],\qquad
 H_N=(h_{j-k})_{0\le j,k<N}.
$$
这是平面增量 $\sqrt{2/|D|}\sum_{z\in D}(s^1_{n+1,z}-s^1_{n,z})$ 在横截面正方形 $D$ 趋于全平面时的协方差。由[二阶分离差分](../../ward/flux/chart.md#结论)及[滑动红外界](../../infrared/scale.md#结论与临界点)，被求和项至多 $C(1+|n|+|z|_\infty)^{-3}$，故逐个 $n$ 的绝对收敛及此协方差解释成立。同一上界从高温可和一侧直到 $\beta_\chi$ 一致。确实在两点差分中取最大坐标作转移方向，横向单位差用[联合谱锥](../../ward/flux/cone.md#联合谱的下界)扣去两次能量即可，谱锥证明只需格点反射正性和点值有界。

按[轴向转移谱](../../large-charge/exponent.md#轴向谱的单步降幅)，令 $F(\omega)$ 为高温侧全格 Fourier 和在 $(\omega,0,0)$ 处的极限，$\omega\ne0$，可先取局部一致收敛子列。取
$$
  x(\omega)=2-2\cos\omega,\qquad h(\omega)=x(\omega)F(\omega).
$$
取 $2\pi$ 周期 Fourier 系数的测度为 $d\omega/(2\pi)$。$h_n$ 恰为 $h$ 的系数，因高温侧可直接求和，临界极限在实空间由上段上盖，在频率空间由 $xF\le C$ 给出。因而 $F$ 在非零频率唯一。$F$ 是 $x$ 的非零 Stieltjes 函数，允许常数项和 $1/x$ 项，见[紧化表示](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)。故 $H_N$ 严格正定，$c x\le h\le C$ 且 $\log h$ 可积。记
$$
 \log h(\omega)=b_0-2\sum_{n\ge1}d_n\cos(n\omega),\qquad
 I_N=\log\det H_N-\tfrac12\log\det H_{2N}.
$$
$I_N$ 是具有此协方差的平稳实高斯序列在两个相邻 $N$ 长度区间间的互信息。检验只需两个协方差行列式，无须实际构造高斯序列。

## 结论

存在 $[0,1]$ 值可测函数 $\eta$ 使
$$
 \begin{aligned}
 d_n &= \int_0^\infty e^{-nu}\eta(u)du,\qquad 0\le nd_n\le1,\\
 \log\det H_N &=N b_0+\sum_{n\le N} n d_n^2+O(1),\\
 2I_N &=\sum_{n\le N} n d_n^2+O(1).
 \end{aligned}                                                       \tag{1}
$$
$N\ge2$ 时，写 $a_N=1-\log X_N/(2\log N)$，则
$$
 \boxed{\quad
   2I_N-a_N^2\log N
               =\sum_{n\le N}\frac{(nd_n-a_N)^2}{n}+O(1).
 \quad}                                                              \tag{2}
$$
特别在任意前缀上都有下界 $2I_N\ge a_N^2\log N-O(1)$。若反向达到主项则纯幂二点的选择见[熵离差](variance.md)。本页不假设任何精确幂律或余项。

## 对数系数的正表示

用离散 Stieltjes 测度逼近。在此情形，作为 $x$ 的函数，
$$
                   h=d+c x+\sum_{j=1}^m\frac{a_j x}{x+\lambda_j}
$$
其中 $a_j,\lambda_j>0$ 且 $c,d\ge0$。所有负实单极点之间各有一个单零点，离原点最近的极点与零之间有一零点，允许等于零。若 $c>0$，最左端还有一个零点。由导数为正及次数即得，纯常数情形另取空集。按离原点的距离，每个零点 $-z_j$ 与后面极点 $-\lambda_j$ 配对，余下最远的单零点与 $\lambda_j=\infty$ 配对。令 $U(t)=\operatorname{arcosh}(1+t/2)$。由于
$$
 x(\omega)+t=e^{U(t)}|1-e^{-U(t)+i\omega}|^2,
$$
每一对给出的 $d_n$ 正是 $\int_{U(z_j)}^{U(\lambda_j)}e^{-nu}du$，零点在原点时由可积对数取极限。上述区间互不重叠，故取其并的指示即可。离散逼近时固定 $h(1)$ 的值（自变量为 $x$），则 $\log h$ 有 $C+|\log x|$ 上盖，因 $h$ 不减且 $h/x$ 不增。取弱星极限便得 (1) 首行。

## 有限长度的行列式估计

以下推导适用于任一上述非零 Stieltjes 函数，误差常数可取为绝对常数。记 $D_N(f)$ 为正符号 $f$ 的 $N$ 阶 Toeplitz 行列式。先给出所需的两个代数事实。

设 $A(z)=\exp(\sum_{n\ge1}u_n z^n)=\sum_{k\ge0}A_k z^k$，$u_n$ 实且 $A$ 在圆盘有界，约定 $A_k=0$ 于 $k<0$。对分拆 $\lambda$，令 $S_\lambda=\det(A_{\lambda_i-i+j})_{1\le i,j\le m}$，其中 $m$ 不小于其长度 $l(\lambda)$，补零不改值。则
$$
 \begin{aligned}
 D_N(|A|^2)&=\sum_{l(\lambda)\le N} S_\lambda^2,\\
 \sum_{\lambda} S_\lambda^2 r^{2|\lambda|}
          &=\exp\left(\sum_{n\ge1} n u_n^2 r^{2n}\right),
                  \quad 0<r<1.                                     \tag{3}
 \end{aligned}
$$
首式对 $A,zA,\ldots,z^{N-1}A$ 的系数表作 Gram 行列式展开，倒转所取的行列顺序即可。次式为分拆 Cauchy 恒等式。为说明其代入范围，可先对 $A(z)=\prod_{j=1}^m(1-x_j z)^{-1}$ 用部分分式得 $S_\lambda=\det(x_j^{\lambda_i+m-i})/\det(x_j^{m-i})$，长度大于 $m$ 时为零。对两套变量的乘积求和，行列式展开给 $\det((1-x_i y_j)^{-1})$ 除以两套 Vandermonde，等于 $\prod_{i,j}(1-x_i y_j)^{-1}$。每一有限权次只含有限个幂和，而 $m$ 个变量的前 $m$ 个幂和由 Vandermonde 雅可比可独立变化，故是一般形式恒等式。取两套幂和都为 $n u_n r^n$ 得第二式，非负系数保证在右侧级数收敛时成立。

应用于 $u_n=-d_n$。这时 $|A|^2=e^{-b_0}h$ 于边界几乎处处，因 $2\log|A|$ 为 $\log h-b_0$ 的 Poisson 积分，$A$ 有界。取 $r=e^{-1/N}$，将 (3) 第二式左侧各项归一为分拆的概率，有
$$
              \mathbb E|\lambda|
                     =\sum_{n\ge1} n^2 d_n^2 r^{2n}
                     \le (e^{2/N}-1)^{-1}\le N/2.
$$
故长度不超过 $N$ 的概率至少一半。由 (3) 首式去掉 $r^{2|\lambda|}$ 只会增加，得到
$$
            \log D_N(h)-N b_0
                \ge \sum_{n\le N}n d_n^2-C,
$$
最后用 $d_n\le1/n$ 及 $1-r^{2n}\le2n/N$。

上界使用保留二阶精度的平滑。令 $\epsilon=1/N$，按 Lebesgue 测度卷积，把
$$
 K_\epsilon(t)=\frac{2\epsilon^3}{\pi(\epsilon^2+t^2)^2},
 \qquad P_\epsilon(t)=\frac{\epsilon}{\pi(\epsilon^2+t^2)}
$$
分别作 $2\pi$ 周期化。两核积分一，乘子分别为 $(1+\epsilon |n|)e^{-\epsilon|n|}$ 与 $e^{-\epsilon|n|}$。有逐点上界
$$
 \log h(\omega)\le (K_\epsilon*\log h)(\omega)
                          +C\epsilon P_\epsilon(\omega).             \tag{4}
$$
确实，设 $0<r_0=|\omega|\le\pi$。由 Stieltjes 表示，$0\le xh'(x)\le h(x)$，$|x^2 h''(x)|\le 2h(x)$，故二阶角导数绝对值至多 $C/r_0^2$。若 $r_0\ge\epsilon$，卷积中 $|t|\le r_0/2$ 部分用对称性消去一次项，误差至多 $C\epsilon^2/r_0^2$。余部只需计入 $\operatorname{dist}(\omega-t,2\pi\mathbb Z)<r_0$ 的正差，后者被 $2\log(r_0/\operatorname{dist}(\omega-t,2\pi\mathbb Z))+C$ 控制，在一个周期上积分至多 $C r_0$。此时周期核至多 $C\epsilon^3/r_0^4$。若 $r_0<\epsilon$，用同一正差及核高至多 $C/\epsilon$ 即得常数界。两者均由 (4) 右侧的附加项覆盖。

令 (4) 右侧为 $L$，它的常数项是 $b_0+O(\epsilon)$，第 $n>0$ 个系数为
$$
            L_n=-(1+\epsilon n)e^{-\epsilon n}d_n
                            +O(\epsilon e^{-\epsilon n}).
$$
正符号的逐点比较给协方差矩阵的二次型比较，故 $D_N(h)\le D_N(e^L)$。将 (3) 中长度限制去掉，再令 $r\uparrow1$，得
$$
  \log D_N(h)\le N b_0+O(1)+\sum_{n\ge1} n L_n^2
                \le N b_0+\sum_{n\le N} n d_n^2+C .
$$
最后一步仍用 $d_n\le1/n$。这证得 (1) 第二行，按 $N,2N$ 作差并用 $\sum_{N<n\le 2N} n d_n^2\le1$ 即得第三行。

## 低频端的补偿

由 $d_n$ 递减趋零，对数 Fourier 级数在原点外局部一致收敛。在 $\omega=1/N$，前 $N$ 项以一代替余弦的总误差至多 $C$，尾部由分部求和至多 $C N d_N\le C$。又[轴谱和盒和的比较](../../large-charge/exponent.md#轴向谱的单步降幅)给 $F(1/N)\asymp X_N$。故
$$
            \sum_{n\le N}d_n=-\tfrac12\log h(1/N)+O(1)
                          =a_N\log N+O(1).
$$
代回 (1) 第三行，用 $a_N$ 有界及调和和 $\sum_{n\le N}1/n=\log N+O(1)$，得到 (2)。
