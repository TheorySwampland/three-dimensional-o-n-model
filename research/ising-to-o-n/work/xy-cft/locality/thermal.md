# 任意维内球报告在有隙板中趋于真空均值

**研究推导，待复核。** 沿用[小球磁矩板](short.md)的三维最近邻自由 XY 伸缩协变磁场，二点纯幂无接触，$1/2<\Delta<3/2$。半长 $D$ 的板中，在中心半径 $r\le D/100$ 球内取任意有限或可数张实窗 $f_i$，记
$$
            X_i=\Phi(f_i),\qquad \sum_i\|f_i\|_{\mathcal H}^2\le A,
             \qquad Y=X+N ,
$$
$N_i$ 是与场独立的标准独立实高斯。则当 $r/D\to0$ 时，每个固定 $A<\infty$ 都有
$$
      \boxed{\quad
       \sup_{f_i,\, |B|\le1}
            \|T_D(E_N B(Y)-E B(Y))\|\longrightarrow 0 .
                  \quad}                                           \tag{1}
$$
$B$ 遍历报告上的一切有界可测函数。这里不要求柱曲率或真磁场的分隔性。特别对时间早于 $-D$ 的读数 $U$ 和晚于 $D$ 的读数 $V$，
$$
         |E[UV(B(Y)-E B(Y))]|
                  \le o_A(1)\|[U]\|_{-D}\|[V]\|_{D},
$$
右侧是各自的反射范数。没有把 $UV$ 换成依赖两侧的任意联合事件。

## 实相位

先取一枚实窗，$\|f\|_{\mathcal H}\le K$。一致地有
$$
         \|T_D(e^{i\Phi(f)}-E e^{i\Phi(f)})\|=o_K(1).               \tag{2}
$$
给 $0<\epsilon<1$，用[逐个取出大系数](greedy.md#先定余窗所需的矩阶)写 $\Phi(f)=W+Z$，两枚窗支于同心 $C_{K,\epsilon} r$ 球内，真二点范数至多 $2K$。存在只依赖 $K,\epsilon$ 的整数 $k,l$，使
$$
              \left\|\frac{|W|^k}{k!}\right\|_4+
              \left\|\frac{|Z|^l}{l!}\right\|_4\le\epsilon .
$$
这里先按高斯量选 $k$ 及分解阈值，再按有界绝对值二点范数选 $l$。若 $P_k$ 为相位到 $k-1$ 次的零点 Taylor 多项式，记 $a=|W|^k/k!, b=|Z|^l/l!$，则
$$
            |e^{i(W+Z)}-P_k(W)P_l(Z)|\le a+b+ab.
$$
由[中心化磁矩板 (1)](short.md)，$\|T_D(a^4)\|$、$\|T_D(b^4)\|$ 都至多 $\epsilon^4+o_{K,\epsilon}(1)$，因 $\|T_D(1)\|=1$。故由[重复链上的绝对值估计](majorant.md#绝对值的重复估计)，余项板范数至多
$2\epsilon+\epsilon^2+o_{K,\epsilon}(1)$。具体地在每胞分别选 $a,b,ab$，整链用 Hölder 后把各胞的非负四次幂板顺次相乘，再将选择求和取根。板内变量可先截断，或直接用磁多项式板与有界板之和作交替重复。其真空均值亦有同一界。多项式本身再次使用中心化磁矩板，先送 $r/D\to0$、再送 $\epsilon\to0$，得 (2)。

## 指数衰减与整表

先取表长 $d<\infty$。对两端单位反射向量 $v,w$，考虑复线性泛函
$$
       \varphi(H)=\langle v,T_D(H(X)-E H(X))w\rangle .
$$
可先在稠密的有界准备读数上证明，此时它是 $X$ 上有限复测度的积分。由有界板的收缩，$|\varphi(H)|\le2\|H\|_\infty$，与准备读数的上确界无关。给定固定 $a\ge a_0$，$a_0$ 如[高斯密度映射 (1)](damping.md#一个固定衰减率)，对 $L=I$ 逐点使用该映射，再按复测度积分，有
$$
 \begin{aligned}
  &|\varphi(x\mapsto e^{-a|x|^2}E_N B(x+N))|\\
  &\hspace{15mm}\le C
    \left(E_{u\sim\gamma_d}
                 |\varphi(x\mapsto e^{i\sqrt{2a}\,u\cdot x})|^2\right)^{1/2}
           =o_{A,a}(1).
 \end{aligned}
$$
末式由 (2)、$|\varphi|\le2$ 在这些相位上以及
$E_u\|\sum_i u_i f_i\|_{\mathcal H}^2\le A$。先排除范数超过大常数的输入，再在其余上用一致收敛。

以[非负分层 (2)](damping.md#以非负权把信号分层)在 $|X|^2$ 上展开一。前 $M$ 项仅有固定有限个上述指数率。余权满足
$$
       0\le \sum_{m>M}w_m(x)\le C e^{-c M}+C x/\sqrt M ,\qquad x\ge0 .
$$
在 $x\le c'\sqrt M$ 用二项式尾，其余直接用一。按[整板二次界](plate.md)，
$\|T_D(\sum X_i^2)\|\le C A$，故再用重复链的绝对值估计，余权乘任意 $E_N B$ 对 $\varphi$ 的贡献至多 $C(e^{-c M}+A/\sqrt M)$。现在先固定 $M$ 送 $r/D\to0$，再送 $M\to\infty$。所得界与 $v,w$ 及 $d$ 无关，即为 (1)。可数表先按联合报告律将 $B$ 条件期望到有限前缀，再在有界准备读数间取极限即可。
