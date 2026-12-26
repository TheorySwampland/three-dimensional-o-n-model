# 不随真实二点变化的截锥测试

**研究推导，待复核。** 取[横移一枚正欧氏时间点](lateral.md)的三维自由 XY 样本及记号。只需质量累计在两端同为 $M^{\alpha+o(1)}$，$0<\alpha<1$，并且没有接触项。给定 $\alpha$ 后，以下测试不再依赖任何未知二点值。所需上界在原格仍待证明。

## 一个固定向量

记 $b=\alpha/2$，$F=\{0<u<1,v<-y^2/(1-u)\}$，$\xi=e^{-H}\phi^1(0,0,1)\Omega$，时间和两个空间坐标依次排列。一次空间用[质量谱记号](bessel.md#共同谱)，$\mathscr R$ 为[实半轴等距](real.md)。以等距后的坐标 $s,y,m$ 定义 $\zeta_\alpha$。在 $s\le y^2$ 置零，在 $r=s-y^2>0$ 时令
$$
 \begin{aligned}
    z_r(y)&=1+(y-1)^2-i(r+y^2),\\
    j_b(x)&=\sum_{n\ge0}\frac{(-x^2/4)^n}{n!(b)_n},\qquad
                            (b)_n=\Gamma(b+n)/\Gamma(b),\\
    (\mathscr R\zeta_\alpha)(s,y,m)
       &=\sqrt{2/\pi}\Re\left[e^{-i\pi/4} b\int_0^r
             \frac{v^{b-1}j_b(m\sqrt v)}{(z_r(y)+v)^{1+b}}\,dv\right].
                                                                         \tag{1}
 \end{aligned}
$$
幂在右半平面取实轴正支。取 $\eta_\alpha=\xi-\zeta_\alpha$。则 $\zeta_\alpha$ 属于一次截锥实空间 $E_1(F)$。下述任意条件都推出二点为纯幂且全部磁矩共形。

* 仅有一个实数比较，
$$
            \|p_F\xi\|^2
              \le 2\Re\langle\xi,\zeta_\alpha\rangle
                                           -\|\zeta_\alpha\|^2 .       \tag{2}
$$
* 对 $F$ 内每个固定自伴局域磁词 $P$ 有
$$
                    \Re\langle P\Omega,\eta_\alpha\rangle=0 .         \tag{3}
$$
  只需测单项词的自伴部与反自伴部除以 $i$。内部荷可投到 $\pm1$，因为其它荷与 $\eta_\alpha$ 复正交。

右边 (2) 是二点的线性积分，(3) 对每个词也是磁矩的线性检验，见[正欧氏时间的有限读数](reading.md)。两式等价，因为 (2) 右边等于 $\|p_F\xi\|^2-\|p_F\xi-\zeta_\alpha\|^2$，只须证明支撑和取等后果。

## 换成固定复幂

在[高斯窗曲线 (2)](outer.md#一条可调整的曲线)中改用 $A(z)=z^{-b}$。写
$$
    f_\beta(a)=(1+ia)^{-b} \exp[-\beta m^2/(1+ia)],\qquad
    \widehat h_\beta(a)=\frac{g_\beta-f_\beta(a)}{ia},\qquad
                      g_\beta(m)=e^{-\beta m^2} .
$$
用 Fourier 核 $e^{-iar}$。与[原曲线的支撑 (1)](trajectory.md#保留整条边界)一样，对几乎每个 $r>0$，
$$
           g_\beta-h_\beta(r)\in\ker(1-M([0,4\beta r])) .
$$
该支撑证明只用 $A$ 的有界全纯性、边界光滑与 $A(1)=1$。分别取**全词**及**一次**的压缩测度均成立，因为[内点的 Fresnel 计算](bessel.md#一枚内点的半轴变换)只用了真实的一次内窗。

在每个固定质量上，Laplace 变换给
$$
           g_\beta(m)-h_\beta(r,m)
               =\frac1{\Gamma(b)}
                    \int_0^r e^{-v}v^{b-1}j_b(2m\sqrt{\beta v})\,dv . \tag{4}
$$
可先逐项积分幂级数，指数权保证绝对收敛。右边导数的 Fourier 变换正是 $f_\beta(a)$，且当 $r\to\infty$ 时右边趋 $g_\beta(m)$。在 $r<0$ 将 $h_\beta$ 延零，则其导数的变换为 $g_\beta-f_\beta(a)$，故 (4) 给出所用的逆变换。

有一个对所有质量的逐点界
$$
      \int_0^\infty |h_\beta(r,m)|^2dr
                   \le C_\alpha (1+\beta m^2)^{-b-1/2}.               \tag{5}
$$
确实用 Plancherel，写 $x=\beta m^2$。在 $|a|\le1$ 用导数，上界为 $C(1+x)^2e^{-x}$；其余只须估计
$\int_1^\infty a^{-2-2b}e^{-x/a^2}da$，换元即可。由 (5) 和质量累积，$h_\beta$ 确实在 $L^2(dr;\mathcal K)$ 中，且与向量 Fourier 公式相合。

## 回到横移点

用上述 $h_\beta$ 定义[横移点式 (1)](lateral.md#只用二点定义基准)中的 $Y$，$X$ 仍为 $\mathscr R\xi$ 在 $s>y^2$ 的限制。由 (4)，$X-Y$ 正是 (1)。具体地，$\beta=1/(4p)$，把 (4) 积到 $rp$，将积分变量换为 $pv$，再用
$$
           \int_0^\infty p^b e^{-(z_r(y)+v)p}dp
                         =\Gamma(1+b)(z_r(y)+v)^{-1-b}.
$$
固定 $r,y,m$ 时在有限 $v$ 段上有绝对收敛。对每个 $m$ 还有
$$
       \|Y(\cdot,\cdot,m)\|_{L^2(dr\,dy)}
          \le C\int_0^\infty e^{-p}p^{-3/4}
                         (1+m^2/(4p))^{-b/2-1/4}\,dp
          \le C'(1+m)^{-b-1/2} .                                      \tag{6}
$$
第一步先按 $r$ 和 $y$ 取范数，用 (5)。第二步将 $1+m^2/(4p)$ 由下用 $(1+m)^2/(C(1+p))$ 控制。该向量对 $m>0$ 连续，在 (5) 的 Fourier 积分及 (6) 中用支配收敛即可。用 (5) 对真实质量积分也给[抛物线唯一性](lateral.md#为什么选横向位置一)中所需的关于 $p$ 的指数可积性。

由 (4) 之前的**一次**支撑，$X-Y$ 在 $r>0$ 时处于一次谱窗 $Z_1\le r$。用[实半轴投影](real.md#压缩实投影)的一次版本，这恰说明 $\|p_F^1\zeta_\alpha\|=\|\zeta_\alpha\|$。于是 (2) 与 (3) 等价，且
$$
        \|p_F\xi-\zeta_\alpha\|^2=
             \int_{\mathbb R}dy\int_0^\infty
                 \langle Y(r,y),M([0,r])Y(r,y)\rangle\,dr .           \tag{7}
$$
公式只是全词实投影作用在 $\xi-\zeta_\alpha$ 上。对 (7) 用[横向位移的抛物线论证](lateral.md#为什么选横向位置一)和[余量的 Fourier 计算 (3)](trajectory.md#精确余量)，若取等，则对几乎每个 $\beta$，
$$
                  I f_\beta(a)=e^{-iaZ/(4\beta)}I g_\beta
                                     \quad(a\in\mathbb R).
$$
其中 $I$ 只表示用固定归一因子将质量空间等距嵌入全空间。幺正性给
$$
                w(\beta)=(1+a^2)^{-b}
                                 w\!\left(\frac{\beta}{1+a^2}\right),
                  \qquad w(\beta)=\|g_\beta\|^2 .
$$
连续性去掉 $\beta$ 的例外集，故 $\beta^b w(\beta)$ 为常数。Laplace 唯一性给精确纯幂二点。此时同一 $f_\beta$ 就是一次 $Z_1$ 的幺正轨道，可由[质量微分](collar.md#表示两个正量)直接求导。因此由[稠密轨道的恢复](trajectory.md#为什么一枚高斯取等就足够)得到全场共形。
