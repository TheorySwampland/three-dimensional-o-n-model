# 共同记录可在一条通路上有任意多个邻点

保留[无分支通路](chain.md)中的一个 $x$，将它通往共同记录的边改为任意多条
$$
\sum_j c_j\cos(x-m_j),\qquad c_j\ge0,\qquad \sum_j c_j\le1.
$$
通往 $z$ 的通路长度 $L\ge2$，每条边的耦合不超过 $1/2$。在其他因子组成的双角背景仍然半正定时，平方根比较依旧成立。特别地，这允许一个这样的 $x$ 与[任意多个单邻点通路](chain.md)并存。通路长度一可用[单点定理](bernstein.md)直接处理。

这里的总耦合范围可容纳四条强度分别不超过 $1/4$ 的平面边。不要求原图只有一个共同记录变量。它还未覆盖两条以上多邻点通路在同一背景中的迭代。

## Fourier 系数比较

写 $u=\sum_j c_j e^{im_j}=r e^{i\gamma}$。在 (1) 至 (4) 中，$m$ 是全部共同记录，$z$ 为通路末端的一个角。沿用通路核 $T$、$a,b,\kappa_n,D_n$。记
$$
V_z(m)=\int e^{r\cos(x-\gamma)}T(x-z)\,dx,\qquad
P_z(m)=\int e^{2r\cos(x-\gamma)}T(x-z)^2\,dx.
$$
取 $R_z=P_z-CV_z^2$，$C=7/4$。$R_0$ 的所有非常数 Fourier 系数非负。事实上，对多指标 $\nu$ 记 $N=\sum_j\nu_j$，则
$$
\widehat P_0(\nu)=D_N\prod_j I_{\nu_j}(2c_j).
$$
若此乘积的 Bessel 因子非零，令 $Y_j$ 独立，取整值，概率
$$
\Pr(Y_j=k)=\frac{I_k(c_j)I_{\nu_j-k}(c_j)}{I_{\nu_j}(2c_j)} .
$$
直接卷积给出
$$
\widehat{V_0^2}(\nu)=
\Big(\prod_j I_{\nu_j}(2c_j)\Big)
\sum_{l\in\mathbb Z}\Pr(\textstyle\sum_j Y_j=l)\kappa_l\kappa_{N-l}.
$$
$\nu\ne0$ 时，至少一个 $Y_j$ 的所有单点概率均不超过 $1/2$，见[通路证明](chain.md)对中央项的估计。独立卷积保持此界，因而 $\widehat{V_0^2}(\nu)\le\widehat P_0(\nu)/2$。零耦合可直接删去。

## 比值和角斜率

令 $t=\cos(\gamma-z)$。为避免混淆先固定 $r\le1$，把 $P_z,V_z$ 写为单变量 $P(t),V(t)$，它们的余弦系数（双边约定）分别为 $I_n(2r)D_n,I_n(r)\kappa_n$。有
$$
P(t)\le1.2 I_0(2r),\qquad
\frac{d\sqrt{P(t)}}{dt}\ge\sqrt C\,\left|\frac{dV(t)}{dt}\right|. \tag{1}
$$

具体地，$a\le b\le1/16$，$\kappa_n\le ab^{n-1}/(n!)^2$ 对 $n\ge1$ 成立。于是
$$
 D_0\le1.008,\quad 2a\le D_1\le2.01a,\quad
 D_2\le 1.61a^2,\qquad
 D_n/D_{n-1}\le1/(2n)\quad(n\ge1).
$$
第三项用 $\kappa_2\le0.3a^2$，第四项用 $nD_n=2\sum_j j\kappa_j\kappa_{n-j}$，详见[通路证明](chain.md)。故 $D_2/D_1\le0.051$，$\sum_{n\ge1}D_n\le1.062 D_1$。由 $I_n(2r)/I_0(2r)\le I_1(2)/I_0(2)<0.7$（$n\ge1$），得 (1) 的第一项。这里 $I_1(v)/I_0(v)$ 随 $v$ 递增，因为其导数是单旋子的余弦方差。数值界由 Bessel 级数即得。

对第二项用 $|\frac d{dt}\cos(n\arccos t)|\le n^2$ 及相邻 Bessel 比，

$$
\begin{aligned}
P'(t)&\ge 2I_1(2r)D_1
\left[1-0.102\sum_{n\ge2}\frac{n^2 2^{2-n}}{(n!)^2}\right]
\ge0.88\cdot4 I_1(2r)a,\\
|V'(t)|&\le 2I_1(r)a\sum_{n\ge1}\frac{n^2 32^{1-n}}{(n!)^3}
\le1.02\cdot2I_1(r)a.
\end{aligned}
$$

第一行的 $0.102$ 来自 $D_n/D_1\le0.102\cdot 2^{2-n}/n!$（$n\ge2$）。取 $s=r^2$，对 $r>0$，

$$
\frac{I_1(2r)}{I_1(r)\sqrt{I_0(2r)}}
\ge\frac{2(1+s/2)(1-s/8)}{\sqrt{1+1.28s}}
\ge\frac{2(1+5s/16)}{\sqrt{1+1.28s}}
\ge\frac{21/8}{\sqrt{2.28}}.
$$

第一步用 $I_1(r)\le(r/2)e^{s/8}$ 及 $I_0(2r)\le1+(I_0(2)-1)s<1+1.28s$，末个有理根式在 $[0,1]$ 上递减。因此 $0.88(21/8)/(1.02\sqrt{1.2\cdot2.28})>\sqrt{7/4}$ 给出 (1)。$r=0$ 或某边耦合为零可由连续性处理。

## 一步归一化

由 (1)，
$$
\sqrt{P_zP_{z'}}\le C V_z V_{z'}+\tfrac12(R_z+R_{z'}).\tag{2}
$$
确实，两边相减只需比较 $(\sqrt{P_z}-\sqrt{P_{z'}})^2$ 与 $C(V_z-V_{z'})^2$。记其他因子的归一化背景为 $\nu$，相应对齐背景为 $\nu_0$。由双角正性及上述 Fourier 比较，
$$
\nu(R_z),\nu(R_{z'})\le\nu_0(R_0),\qquad
\nu(V_zV_{z'})\le\nu_0(V_0^2).\tag{3}
$$
第一组用 $R_z(m)=R_0(m-z\mathbf1)$。第二组用 $V_0$ 的非负 Fourier 系数及三角不等式。这里还需 $\nu_0(R_0)\le0$。将 $V_0(m)$ 按通路末端谐波展开，其零次项为 $I_0(r)$，余项都是 $m$ 的 Fourier 系数非负的函数。这直接来自 $e^{\sum c_j\cos(x-m_j)}$ 的逐边展开。因此 $\nu_0(V_0^2)\ge\nu_0(I_0(r)^2)$。另一方面，$I_0(2r)/I_0(r)^2$ 递增，同样由 $I_1/I_0$ 的单调性可见。故
$$
\nu_0(P_0)\le1.2\,\nu_0(I_0(2r))
\le\frac{1.2\cdot 2.28}{(1+1/4+1/64)^2}\nu_0(I_0(r)^2)
\le C\nu_0(V_0^2).
$$
由 (2)、(3) 即得
$$
\frac{\nu(\sqrt{P_zP_{z'}})}{\nu(V_z V_{z'})}
\le C+\frac{\nu_0(R_0)}{\nu_0(V_0^2)}
=\frac{\nu_0(P_0)}{\nu_0(V_0^2)}.\tag{4}
$$
在有多个单邻点通路时，可先对它们用[已证正核上界](chain.md)，保持全对齐等式。再用本页的 (4) 清除这一个多邻点通路，最后逐条还原其余单邻点通路即可。
