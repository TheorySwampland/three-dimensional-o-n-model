# 真整层预测方差之和的锐上界

**研究推导，待复核。** 在三维最近邻零场自由 XY 的 $\beta_\chi$，用[过去一枚平面残差的真实预测方差](plane.md#读数) $P_n$。这里不要求 $n P_n$ 逐项收敛，只比较**无权正和**与由 $X_N$ 确定的一个数。上界和余项的双边估计在原格成立。使之取等的下界尚待证明。

## 结论

取
$$
          a_N=1-\frac{\log X_N}{2\log N},\qquad
          R_N=\frac{\sin(\pi a_N)}{\pi}\log N-2\sum_{n=1}^N P_n .
$$
记 $d_j=b_j/j$ 为[对数系数](determinant.md#结论)，在 $0<\omega<\pi$ 上取
$$
          \vartheta(\omega)=2\sum_{j\ge1} d_j\sin(j\omega).
$$
存在与 $N$ 无关的正常数 $c,C$，使
$$
 \boxed{\quad
 c\int_{1/N}^{1}\big(\vartheta(\omega)-\pi a_N\big)^2\frac{d\omega}{\omega}-C
      \ \le\ R_N\ \le\
 C\int_{1/N}^{1}\big(\vartheta(\omega)-\pi a_N\big)^2\frac{d\omega}{\omega}+C .
 \quad}                                                               \tag{1}
$$
特别 $2\sum_{n\le N} P_n\le\pi^{-1}\sin(\pi a_N)\log N+C$。

* 若 $R_N$ 在某一列 $N\to\infty$ 上有界，则[全格距二点正规变化及无接触纯幂](plane.md#读数)成立。
* 若 $R_N=o(\log N)$ 只沿一列成立，则取该列前缀的对数尺度经验极限，几乎每个样本的二点都是纯幂。可取一份非高斯双向复返场。沿 $a_N\to a$ 的子列，所得二点指数共同为 $1+2a$。若已有全格距二点正规变化及纯幂，则此级别的取等在所有 $N$ 成立。

## 预测是一个相位的 Fourier 系数

写 $A=1/U$ 为[一侧因子](prediction.md#先白化平面增量)，$V(z)=A(z)/(A_0(1-z))$，$W(z)=\sum_{j\ge1}w_j z^j$，则 $V(z)(1-W(z))=1$。定义
$$
      S(e^{i\omega})=\frac{A(e^{i\omega})}{A(e^{-i\omega})}
                    =e^{-i\vartheta(\omega)} .
$$
用[行列式的正表示](determinant.md#对数系数的正表示) $d_j=\int_0^\infty e^{-ju}\eta(u)du$，$0\le\eta\le1$，得
$$
         \vartheta(\omega)=\int_0^\infty
                    \frac{\eta(u)\sin\omega}{\cosh u-\cos\omega}du,
       \qquad 0\le\vartheta(\omega)\le\pi-\omega .                    \tag{2}
$$
最后上界取 $\eta=1$ 后积分，也等于 $2\sum\sin(j\omega)/j$。可先乘收敛因子再取限，因 $d_j$ 递减，非零频率处普通和也收敛。关于 $\omega$ 求导即得 $|\vartheta'(\omega)|\le C/\omega$。

按 $C_n=\langle\epsilon^-_0,\epsilon_n^+\rangle$，有
$$
                      C_n=-\widehat S(n+1),\qquad n\ge0.             \tag{3}
$$
事实上[预测递推 (2)](plane.md#从真层回到一维方程)正是 $V(z)(1-W(z^{-1}))$ 的第 $n$ 个系数，而在圆周此函数为 $-z^{-1}S(z)$。系数运算合法，因为 $w$ 绝对可和，$V$ 边值可积。后一点由 $h(\omega)\le C|\omega|^\epsilon$ 及 Poisson 积分给 $|A(z)|\le C'|1-z|^{\epsilon/2}$，故 $V$ 的径向极限也按 $L^1$ 收敛。

## 正和与相位的平均

利用 $P_n=C_{2n}$、$C_n$ 不增和 $C_n\le C/(1+n)$，
$$
       2\sum_{n=1}^N P_n
          =\sum_{j=0}^{N-1}C_j+O(1)
          =\frac1\pi\int_{1/N}^{1}\sin\vartheta(\omega)
                                   \frac{d\omega}{\omega}+O(1).       \tag{4}
$$
确实按 (3)，中项为
$$
        \frac1\pi\int_0^\pi
              \left[\sin\vartheta\sum_{j=1}^N\sin(j\omega)
                    -\cos\vartheta\sum_{j=1}^N\cos(j\omega)\right]d\omega .
$$
$0<\omega<1/N$ 贡献有界。在其余区间，正弦和的非振荡项为 $\tfrac12\cot(\omega/2)$，余弦和的非振荡项为 $-1/2$。振荡项的频率为 $N+1/2$，其振幅至多 $C/\omega$，一阶导数至多 $C/\omega^2$，分部即给常数。类似地，对 $\sum d_j$ 用正弦 Fourier 公式，
$$
           a_N\log N=\sum_{j\le N}d_j+O(1)
              =\frac1\pi\int_{1/N}^{1}\vartheta(\omega)
                                      \frac{d\omega}{\omega}+O(1).   \tag{5}
$$
第一步见[低频补偿](determinant.md#低频端的补偿)。

由[严格普通磁幂](../../large-charge/magneticpower.md#结论)和[盒和下界](../../non-gaussianity/recurrence/window.md#比较前缀与末纪录)，充分大 $N$ 的 $a_N$ 落在 $(0,1)$ 内一个固定紧段。故 $0\le x\le\pi$ 时
$$
      \sin(\pi a_N)+(x-\pi a_N)\cos(\pi a_N)-\sin x
                                    \asymp |x-\pi a_N|^2 .
$$
在中心用二阶导数，离开中心用严格凹性及紧性。取 $x=\vartheta(\omega)$，按 (4)–(5) 积分即得 (1)。

## 识别相位的平坦极限

置 $f(t)=\eta(e^{-t})$，$K(t)=1/\cosh t$。由 (2) 小角处把 $\sin\omega/(\cosh u-\cos\omega)$ 换为 $2\omega/(u^2+\omega^2)$，得到
$$
             \vartheta(e^{-s})=(K*f)(s)+O(e^{-s})\qquad(s\ge0).
$$
在 $0<u<1$ 两核的差至多 $C\omega$，在 $u>1$ 两项的积分均至多 $C\omega$。另一方面[连续的对数系数](variance.md#线性窗内的标度)为
$$
       b(e^s)= (J*f)(s),\qquad J(t)=e^t\exp(-e^t).
$$
$J$ 和 $K$ 都是光滑快速下降函数。若 $s_j\to\infty$ 且所有正紧频段上 $\vartheta(e^{-s_j}\omega)\to\pi a$，则
$$
                   b(e^{s_j}u)\to a
                     \quad\text{在正紧段上一致}.                    \tag{6}
$$
事实上将 $f(s_j+\cdot)$ 在有界函数的弱星拓扑取任一极限 $f_*$。有 $K*f_*=\pi a$，而 $\widehat K(\xi)=\pi/\cosh(\pi\xi/2)>0$，可用 $v=e^{2t}$ 后 Euler 积分直接计算。对每个紧频段可在温和分布上除去该乘子，故 $f_*=a$。用 $J$ 卷积并由平移连续性得 (6)。

若 $R_N$ 沿一列有界，取其中 $a_N\to a$。由 (1) 和 Fatou，
$$
                    \int_0^\infty|\vartheta(e^{-s})-\pi a|^2ds<\infty.
$$
该函数的对数坐标导数有界，故 $\vartheta(e^{-s})\to\pi a$。由 (6) 及[余弦差换元](variance.md#线性窗内的标度)得全列结论。

若只有 $R_N=o(\log N)$，仍先取 $a_N\to a$。将两条有界等度连续曲线 $t\mapsto \vartheta(e^{-t}/2^j)$ 和 $t\mapsto b(2^j e^t)$ 作为额外坐标加入[对数前缀的平移表](single.md#全格距与对数取根)。第一条在负参数越过原定义域时可先作常值延拓。由 (1)，第一条在每个固定紧段同 $\pi a$ 的均方距离的平均趋零。故几乎每个样本的第一条曲线恒等于 $\pi a$，由 (6) 第二条恒等于 $a$。仍按上述换元得到相应场的纯幂二点。[每个前缀的非高斯频率](../../non-gaussianity/recurrence/window.md)保证能取一份非高斯复返场。反向若全列已是纯幂二点，按[预测常数 (1)](plane.md#读数)即有 $R_N=o(\log N)$。

式 (4) 使待证的下界完全落在真整层预测上。只用整层中的线性读数代替真实条件期望会使左侧变小，因此仍可作充分条件，但不能从一般下界直接认定已经达到 (4) 的锐常数。
