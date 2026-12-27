# 对数积分与最短实时间窗

**正测度引理，研究推导待复核。** 令 $\sigma$ 为 $[0,\infty)$ 上有限正测度，$K\ge1$，写
$$
    S(K)=\int_K^\infty \log(2+\sigma([0,u]))\,\frac{du}{u^2}.
$$
对实偶非负光滑紧支概率密度 $v$，记 $a(v)$ 为支撑半宽，置
$$
    T(v)=\int|\widehat v(E)|^2d\sigma(E),\qquad
       \bar T(v)=\int_1^2\!\!\int|\widehat v(t E)|^2d\sigma(E)\,dt .
$$
在下式第二个下确界中只取 $\widehat v\ge0$ 且在 $[0,\infty)$ 不增的窗。则有绝对常数的比较
$$
  \boxed{\quad
     S(K)\ \asymp\
         \inf_v\left(a(v)+\frac{\log(2+\bar T(v))}{K}\right)
           \ \asymp\
         \inf_{v:\,\widehat v\downarrow0}
                   \left(a(v)+\frac{\log(2+T(v))}{K}\right).
       \quad}                                                              \tag{1}
$$
因此对[原格法向能谱](front.md) $\sigma_R$，
$$
                  \lim_{K\to\infty}\limsup_R S_R(K)=0                       \tag{2}
$$
等价于[每个短窗的检验 (1)](visibility.md)可由上述单调 Fourier 窗完成。也等价于在该检验中允许一般实偶概率窗而用 $\bar T$ 替换 $T$。在 (2) 中每一处固定能量段的上界自动成立，因为 $S_R(K)$ 在某个固定 $K$ 有界便控制任意固定段。这里没有要求不同格距使用同一份窗。

## 时间半宽的下界

令 $a=a(v)$。先允许 $v$ 是实偶概率测度。对 $L(x)=-\log|\widehat v(x)|\ge0$ 有
$$
                     \int_0^\infty\frac{L(x)}{x^2}\,dx\le \pi a/2 .          \tag{3}
$$
确实 $e^{iaz}\widehat v(z)$ 在上半平面模至多一，而在 $iy$ 的模至少为 $e^{-ay}$，因 $\widehat v(iy)\ge1$。把半平面映到单位盘，$iy$ 送到零，对对数模用圆均值不等式，令圆半径趋一，对负对数用 Fatou 得 $\int L(x)y\,dx/(\pi(x^2+y^2))\le ay$，积分此时在全实轴。除以 $y$ 并令 $y\downarrow0$ 即得 (3)。

对 $0<E\le u$，由几何平均
$$
       -\log\int_1^2|\widehat v(tE)|^2dt
          \le\frac2E\int_E^{2E}L(x)\,dx
          \le4\int_0^{2u}\frac{L(x)}x\,dx .
$$
$E=0$ 也满足末项上盖。于是
$$
       \log(2+\sigma([0,u]))
          \le\log(2+\bar T(v))+4\int_0^{2u}\frac{L(x)}x\,dx.
$$
乘 $u^{-2}$ 在 $u\ge K$ 上积分，末项至多为 $8\int_0^\infty L(x)x^{-2}dx$。这给第一个下确界的下盖。单调窗满足 $\bar T(v)\le T(v)$，第二个下确界同样有下盖。

## 单调的紧支卷积

先制一枚紧支概率密度 $w$，使其 Fourier 变换正且在正半轴严格递减。令 $\phi$ 为四份 $[-1,1]$ 上均匀概率的卷积，偶、二阶连续可微且在正半轴不增，最后一项可由中心区间指标卷积归纳。故 $-\phi'(x)/x$ 在零点按连续值补齐后非负非零，归一为 $w$。其 Fourier 变换在 $t>0$ 的导数为
$$
                     -c\,t\,\operatorname{sinc}^4(t),
$$
由 $x w(x)=-c\phi'(x)$ 分部积分即得。故从一严格降至零，零极限用可积性。写 $b=-\log\widehat w(1)>0$。

令 $u_j=2^j K$，$W(u)=\log(2+\sigma([0,u]))$，取
$$
        n_j=\left\lceil (W(2u_j)+(j+1)^2)/b\right\rceil,\qquad
             \widehat v(E)=\prod_{j\ge0}\widehat w(E/u_j)^{n_j}.
$$
支撑半宽至多 $4\sum n_j/u_j\le C S(K)$，由 $W$ 单调及 $S(K)\ge(\log2)/K$。因此无穷卷积定义一份紧支概率，Fourier 变换单调非负。在每个 $[u_j,2u_j]$，只用第 $j$ 项即可给
$$
              \widehat v(E)\le e^{-W(2u_j)-(j+1)^2}.
$$
故该概率有光滑密度，且 $T(v)\le\sigma([0,K])+C$。$\log(2+T(v))/K\le C S(K)$，证明 (1)。

对 (2) 的应用，先给定时间半宽，再取充分大而固定的 $K$，上段构造即有共同上界。反向在 (1) 中先固定半宽上界取格距及 $K$ 的上极限，再令半宽上界趋零。对第一种下确界即使只给实偶概率测度，反向论证也不变。
