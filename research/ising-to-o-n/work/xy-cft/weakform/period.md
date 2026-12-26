# 半周期的误差不能只在低频

**研究推导，待复核。** 在[正振子谱格](lattice.md)的三维零场自由 XY、$\beta_\chi$ 和 W 下，记 $K=\mathsf M^2/4+R^2,\ d=\Delta-1/2$。取磁点 $\gamma$ 和它的谱测度 $\nu$，仍除以 $c=\langle\gamma,e^{-\mathsf M^2/4}\gamma\rangle$。记
$$
            \sigma(\lambda)=\sin\frac{\pi(\lambda-d)}2,\qquad
                    D=e^{i\pi(K-d)}-1 .
$$
所以 $|D|^2=4\sigma(K)^2$。以下不预设 $\gamma$ 或 $D\gamma$ 是 Hilbert 向量。

## 结论

若全阶磁矩不共形，则对任意 $m>1+d/2$ 有
$$
 \boxed{\quad
       \liminf_{T\to\infty}
          T^{-d}\|K(1+K/T)^{-m}D\gamma\|^2>0 .
       \quad}                                                       \tag{1}
$$
因此只要沿一列 $T\to\infty$ 左式中的范数平方为 $o(T^d)$，就得共形。特别是下列任一项成立时足够。

* $D\gamma$ 属于 $\operatorname{Dom}K^{1-d/2}$，即使尚未说明它为零。
* $\int_{[T,2T]}\sigma(\lambda)^2\,d\nu(\lambda)=o(T^{d-2})$。
* 在全部充分高的 $K$ 谱中，磁点的谱支撑到 $d+2\mathbb N$ 的距离是 $o(1/\lambda)$。

第三项的距离条件只涉及支撑。第二项允许离格较远但权小的谱。大频率下 $\nu([0,T])$ 的上界为 $O(T^d)$，所以 (1) 比一阶求导的一般平方范数上界 $O(T^{d+2})$ 小两个幂。没有从 W 得到所需的回返估计。

## 对称时间段内的消失

在 $(-\pi/2,\pi/2)$ 的分布意义有
$$
          \int_0^\infty \sigma(\lambda)\cos(\lambda t)
                                                \,d\nu(\lambda)=0 . \tag{2}
$$
用[实边相位](strip.md#结论)，将 $\pi/2+t$ 与 $\pi/2-t$ 的正弦配对相加即可。具体先加谱因子 $e^{-\epsilon\lambda}$，其 Abel 极限在每个紧子区间一致为零，再以光滑紧支测试的快速 Fourier 下降撤去该因子。令
$$
       M(x)=\int_{-\pi/2}^{\pi/2}(\cos t)^d\cos(xt)\,dt,\qquad
                         L(x)=(x^2-d^2)M(x).
$$
按[区间积分 (3)](lattice.md#用一个时间区间)，
$$
     \sigma(\lambda)L(\lambda)
        =\frac{\Gamma(1+d)}{2^d}(\lambda^2-d^2)W_d(\lambda)\ge0
                                      \quad(\lambda\ge0),           \tag{3}
$$
除 $d+2\mathbb N_0$ 外严格为正。作为 Fourier 乘子，$L$ 对应一份支于闭段 $[-\pi/2,\pi/2]$ 的分布。两端不能直接放进 (2)。还有
$$
               |L'(x)|\le C(1+x)^{1-d}\quad(x\ge0).
$$
确实在 $x\ge2$ 时，由反射公式 $M(x)$ 是常数乘
$\sin(\pi(x-d)/2)\Gamma((x-d)/2)/\Gamma(1+(x+d)/2)$。Gamma 商在半径 $1/4$ 的复圆上为 $O(x^{-1-d})$，故同阶导数界由 Cauchy 得到，余下紧段用整性。

## 留一份支撑余量

取实偶非负 Schwartz 函数 $\phi$，$\phi(0)=1$，其 Fourier 变换光滑且支在 $(-\pi/4,\pi/4)$，由更小支撑测试的逆变换取平方即可。对任意 $T\ge2$，取
$$
               \lambda\longmapsto
                 L((1-1/T)\lambda)\phi(\lambda/T)
$$
作 (2) 的 Fourier 侧测试。其逆变换是光滑紧支函数，支在开区间内。于是
$$
 \begin{aligned}
    0\le E_T
     &:=\int_0^\infty\sigma(\lambda)L(\lambda)\phi(\lambda/T)\,d\nu(\lambda)\\
     &=\int_0^\infty\sigma(\lambda)
            \big(L(\lambda)-L((1-1/T)\lambda)\big)\phi(\lambda/T)\,d\nu(\lambda)\\
     &\le\frac{C}{T}\int_0^\infty
            \lambda(1+\lambda)^{1-d}|\sigma(\lambda)|\phi(\lambda/T)
                                                       \,d\nu(\lambda).
 \end{aligned}                                                       \tag{4}
$$
在最后一行用 Cauchy，第二个平方所需的界为
$$
       \int_0^\infty (1+\lambda)^{2-2d}
           (1+\lambda/T)^{2m}\phi(\lambda/T)^2\,d\nu(\lambda)
                                      \le C_m T^{2-d}.
$$
这由 $\nu([0,S])\lesssim 1+S^d$ 及快速下降，先在 $[0,T]$ 再在后续二进段求和即得。所以
$$
       E_T\le C'_m\left(T^{-d}
          \int_0^\infty\lambda^2(1+\lambda/T)^{-2m}
                       \sigma(\lambda)^2\,d\nu(\lambda)\right)^{1/2}.
$$
不共形时，按[谱格结论](lattice.md#结论)有 $\nu([0,d))>0$，故 (3) 与 Fatou 给 $\liminf E_T>0$。这就证明 (1)。

## 三个充分条件

第一项成立时 $\lambda^{2-d}\sigma(\lambda)^2$ 对 $\nu$ 可积。将 (1) 展成积分后，余因子为 $(\lambda/T)^d(1+\lambda/T)^{-2m}$，有界且逐点趋零。第二项成立时，在 $\lambda\in[S,2S]$ 的贡献至多为
$$
          o(1)\,(S/T)^d(1+S/T)^{-2m}\qquad(S\to\infty).
$$
对二进 $S$ 的系数和有一致上界，固定有界谱的贡献趋零，故仍与 (1) 矛盾。第三项由 $\nu([0,T])\lesssim 1+T^d$ 给第二项。
