# 一枚几何加权的平面磁窗

**研究推导，待复核。** 三维最近邻零场自由 XY 固定在 $\beta_\chi$。以下使用[真层预测](plane.md)和[角流](current.md)两种读数，所有量先在同一原格上定义。将[预测的对数前缀比较](trace.md)换成单个几何窗的公式。未知的是使其取等的反向估计。

## 三个有界量

令 $r=\tanh(s/2)$，$s>0$。$\epsilon_i^\pm$ 表示从第 $i$ 层向正或负时间的一侧白化残差，均用[磁化本层减去其它层](current.md#平面的白化与两个正列)的号。记
$$
 \begin{aligned}
 X_s&=\sqrt{1-r^2}\sum_{j\ge0}r^j\epsilon^-_{-j},\qquad
 Y_s=\sqrt{1-r^2}\sum_{j\ge0}r^j\epsilon^+_{j},\\
 L_s&=\sqrt{1-r^2}\sum_{j\ge0}r^j\epsilon^-_{j+1},\qquad
 R_s=\sqrt{1-r^2}\sum_{j\ge0}r^j\epsilon^+_{-j-1}.
 \end{aligned}
$$
四个量的平方范数均为一。按[真层预测的次序](plane.md#读数)对每个有限和及配对先送截面和残差截断，再扩大几何和。因此不需要在无限横截面的原概率空间内有平面磁化随机变量。取平面 $\mathcal F_0$ 上的真条件期望，
$$
 \begin{aligned}
       P(s)&=\|\mathbb E[X_s\mid\mathcal F_0]\|^2
                =\langle X_s,Y_s\rangle ,\\
       D(s)&=-\langle L_s,R_s\rangle,\qquad
       T(s)=-\langle L_s,Y_s\rangle .
 \end{aligned}                                                       \tag{1}
$$
第一行由原格整面 Markov 性及反射。第二行只用普通磁配对。定义角值
$$
        m(s)=\frac{\pi(1+r)}2(1-r)\sum_{n\ge1} b_n r^{n-1},
$$
其中 $b_n$ 可取[一减去总角流响应](current.md#每一道割上的角流)，也可由[对数系数](single.md#一个协方差)读取。

## 两种比较

在每个 $s$ 上有
$$
 \boxed{
 \begin{aligned}
       0\le P(s),D(s)\le1,\qquad &T'(s)=\frac{D(s)-P(s)}2,\\
    B(s):=\frac{2}{\pi}\sin m(s)-\frac{P(s)+D(s)}2&\ge0,\\
        \frac2\pi\sin m(s)-P(s)&=B(s)+T'(s).
 \end{aligned}}                                                       \tag{2}
$$
因而可用两种范围不同的输入。

1. 取任一 $s_j\to\infty$，$R_j$ 为 $\sinh s_j$ 取整。若 $B(s_j)\to0$，则沿这批 $R_j$ 的每一份盒归一极限，其二点是纯幂，允许纯接触端点。反之，若极限二点是纯幂且沿该列唯一，则 $B(s_j)\to0$。特别地，可以只在[已有非高斯严格指数列](../../non-gaussianity/recurrence/strict.md)上用这条比较。又若同列 $T'(s_j)\le o(1)$，由 (2) 可只要求 $P(s_j)\ge(2/\pi)\sin m(s_j)-o(1)$ 就得上述正向结论。
2. 若沿某列 $S\to\infty$ 有
$$
                  \int_0^S\left[\frac2\pi\sin m(s)-P(s)\right]ds
                              \le C ,                               \tag{3}
$$
则每份二点聚点都是纯幂。再要求下文 (6)，则得全格距同一指数的无接触纯幂。若仅有该积分至多 $o(S)$，则有一份非高斯双向复返场的二点纯幂。两种推论中都不要求提前给出任何指数。第二种时，不同样本的指数可以不同。

## 按频率求和

写 $S_0(e^{i\omega})=A(e^{i\omega})/A(e^{-i\omega})=e^{-i\vartheta(\omega)}$，见[相位公式 (2)](trace.md#预测是一个相位的-fourier-系数)。在白化空间中的全时间平移谱表示下，对所有整数 $i,j$，
$$
             \langle\epsilon_i^-,\epsilon_j^+\rangle
                             =-\widehat S_0(j-i+1).                  \tag{4}
$$
为见此，直接用相邻增量 $D_l=M_{l+1}-M_l$ 的谱 $|A|^2$。两残差的系数分别为 $z^{i-1}U(z^{-1})$ 和 $-z^j U(z)$。相乘时按第一槽复共轭，约去增量谱，得 $-z^{j-i+1}\overline{S_0}$ 的圆周平均，因 Fourier 系数实即得 (4)。正时间部分也就是 $C_{j-i}$。

负向系数 $\widehat S_0(-n)$ 在 $n\ge1$ 时非负。实际上 $S_0=A(z)U(z^{-1})$，而 $u_l$ 是 $[0,1]$ 正测度 $d\tau(t)$ 的矩，故该系数为 $\int t^n A(t)d\tau(t)$。因此 $D(s)\ge0$。取
$$
       D_r(\omega)=1-2r\cos\omega+r^2,\qquad
       d\lambda_r(\omega)=
       \frac{(1-r^2)^2\sin\omega}{2D_r(\omega)^2}d\omega
                \quad(0<\omega<\pi).
$$
这是概率测度。按 (4) 展开几何和，
$$
 \begin{aligned}
   T(s)&=\frac1\pi\int_0^\pi
             \frac{1-r^2}{D_r(\omega)}\cos\vartheta(\omega)d\omega,\\
   \frac{P(s)+D(s)}2&=\frac2\pi\int\sin\vartheta\,d\lambda_r,\qquad
             m(s)=\int\vartheta\,d\lambda_r .
 \end{aligned}                                                       \tag{5}
$$
后两式都用 $\sum_{n\ge1}nr^{n-1}\sin(n\omega)=(1-r^2)\sin\omega/D_r(\omega)^2$。又 $dr/ds=(1-r^2)/2$，对 $T$ 求导逐项就是 (2) 第一行。由 $0\le\vartheta\le\pi$ 及正弦严格凹性得第二行。这个积分公式不需要先通过长窗极限。

## 从单尺度到极限

令 $y=\tan(\omega/2)=e^{u-s}$，则 $d\lambda_r=\tfrac12(\cosh u)^{-2}du$，而 $T(s)$ 中的 Poisson 测度为 $(\pi\cosh u)^{-1}du$。因此 (5) 给出了同一有界曲线
$$
                \Theta(t)=\vartheta(2\arctan e^{-t})
$$
的三个固定卷积。$\Theta$ 有界且导数有界，见[相位公式](trace.md#预测是一个相位的-fourier-系数)，在 $\omega=\pi$ 端直接按该积分估计即可。若 $B(s_j)\to0$，则 $\Theta(s_j+\cdot)$ 在紧段一致拓扑的每个极限都必须是常数，因 $\lambda_r$ 在 $u$ 坐标下处处有正密度，(5) 的极限有严格凹等号。取任一极限常数 $\pi a$，由 $R_j\sim e^{s_j}/2$ 及[平坦相位的恢复](trace.md#识别相位的平坦极限)，沿相应的子列得 $h(v/R_j)/h(1/R_j)\to v^{2a}$。按[径向谱表示](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)得二点密度为 $C|x|^{-1-2a}$，$a=1$ 时解释为白噪声二点。若已知该列为非高斯严格指数列，常数由其指数唯一确定。

反向，若沿给定列有上述频率比值，则[正表示](determinant.md#对数系数的正表示)中的 $\eta(u)$ 满足
$$
        -\partial_t\log h(e^{-t})
          =\int_\mathbb R\frac{\eta(e^{-(t-v)})}{\cosh^2 v}\,dv+o(1)
                                             \qquad(t\to\infty).
$$
为核对，写 $\log h=\ell_0-2\int\eta(u)\sum_{n\ge1}e^{-nu}\cos(n\omega)du$。以 $-\partial_t=\omega\partial_\omega$ 微分，核为 $\omega\sin\omega\,\sinh u/(\cosh u-\cos\omega)^2$。以 $4\omega^2 u/(u^2+\omega^2)^2$ 代替时，在 $0<u<1$ 的误差积分至多 $C\omega^2\log(2/\omega)$，在 $u>1$ 上两者积分都为 $O(\omega^2)$。两端求导后的核有同样的可积控制，或先在 $t$ 上分布求导即可。取平移后的 $\eta$ 的弱星极限，得与 $\operatorname{sech}^2$ 卷积为常数 $2a$。该核的 Fourier 变换 $\pi\xi/\sinh(\pi\xi/2)$ 处处正，故极限只能为 $a$。再用[相位卷积公式](trace.md#识别相位的平坦极限)及 (5)，$B(s_j)\to0$。

## 全列和对数平均

若 (3) 成立，$T$ 有界给 $\int_0^\infty B(s)ds<\infty$。$B$ 一致 Lipschitz，故 $B(s)\to0$。这个条件本身只保证每个极限都是纯幂，指数可能慢漂移。为得到全格距同一指数，可以把 (3) 加强为
$$
           \int_0^\infty
             \left[\frac2\pi\sin m(s)-P(s)\right]_+ds<\infty .       \tag{6}
$$
则由 (2)，$(T')_+$ 可积，$T$ 有界迫使 $T(s)$ 有极限。每个极限的相位常数 $\pi a$ 在 (5) 中给同一个 $\cos(\pi a)$，故 $a$ 唯一，全列结论由[余弦差换元](variance.md#线性窗内的标度)给出。若 (3) 的左侧仅沿一列是 $o(S)$，按[前缀平移表](single.md#全格距与对数取根)把 $B$ 加入有界连续坐标。$B$ 的非负性给出几乎每份样本上它恒零，故二点为纯幂，再由[正下密度选择](../../non-gaussianity/recurrence/window.md)得非高斯严格指数样本。

以上长程判据的推导只使用 (2) 中的导数项和 $B$ 的非负性。即使在个别尺度上 $D(s)$ 很小，也不能从中单独删除 $T'$ 的两端差。
