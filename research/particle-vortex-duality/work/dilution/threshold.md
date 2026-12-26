# 正平台的近阈能量与横向动量

**条件定理，研究推导待复核。** 采用[连续点单极正谱](spectral.md#谱读数)，$h>0$。令 $D=T\sqrt k$ 为物理距离，先固定 $T>0$ 送 $k\to\infty$，再送 $T\to\infty$。下文的 $H(T)=M(T)-h T$ 采用第一重变分坐标的距离 $T$。在[任意快速稀释](motion.md)的首阶谱率中，谱边为 $E/k=h$。这里增大分辨率，同时放大横向动量。

## 一般读法

假设 $H(T)\sim K\,d_T$，$K>0$，且 $d_T\to\infty$ 有正则变化指数 $0\le\gamma<1$，即 $d_{rT}/d_T\to r^\gamma$ 对每个 $r>0$。这里 $d_T$ 专用于次项，$d_T/T\to0$ 也由[距离斜率](smooth.md#结论)得到。令
$$
 \begin{aligned}
         s&=k^{3/2}d_T,\qquad
         X=\frac{D(m-kh)}s,\qquad Y=\frac{D(E-kh)}s,\\
         Q&=\sqrt{T/d_T}\ P/k .
 \end{aligned}
$$
则 $X,Y$ 各有速度 $s$ 的好大偏差，在 $x\ge0$ 的率为
$$
  \boxed{\quad
     I(x)=x+\sup_{r>0}\{K(r^\gamma-1)-rx\}
       =
       \begin{cases}
        x-K+(1-\gamma)K(\gamma K/x)^{\gamma/(1-\gamma)},&\gamma>0,\\
        x,&\gamma=0.
       \end{cases}
  \quad}                                                           \tag{1}
$$
在 $x=0$ 取右极限，负轴取无穷。联合 $(Y,Q)$ 的好率为
$$
  \boxed{\qquad
          I(y-|q|^2/(2h))+|q|^2/(2h).
  \qquad}                                                          \tag{2}
$$
单独的 $Q$ 因而具有二次率 $|q|^2/(2h)$。在这个速度上时间谱的曲线下边界为抛物线。没有假设任何固定荷存在粒子极点。

**证明。** 由 $h>0$、[正谱分解](spectral.md#只用分离点的正谱)及[平台下界](motion.md#证明)，没有原点原子，$m\ge kh$。固定 $T$，按[质量带公式 (1)](spectral.md#谱读数)，$X,Y$ 的好率同为
$$
    I_T^*(x)=x+\sup_{r>0}\left\{
                  \frac{H(rT)-H(T)}{d_T}-rx\right\} .
$$
大括号内首项随 $r$ 凹、非降，逐点趋于 $K(r^\gamma-1)$。如[所有曲线聚点](power.md#所有曲线聚点)的证明，逐个 $r$ 测给下极限，$r=1/2,2$ 给共同紧性。每个 $x>0$ 下，尾部先取斜率小于 $x$ 的固定弦截住，近零处用非降性，得 $I_T^*(x)\to I(x)$。在零点用右侧逼近，故先后取限的好率为 (1)。

取独立于 $X$ 的参数 $s$ 的指数变量 $Z$ 和均匀方向 $\omega$。由[动量公式](spectral.md#从质量到动量)恰有
$$
     (Y,Q)\ \overset{\rm law}=\
          \left(X+Z,\sqrt{Z(2h+(d_T/T)(2X+Z))}\,\omega\right).
$$
乘积好率为 $I(x)+z$。右侧映射在每个紧集上一致趋于 $(x+z,\sqrt{2hz}\,\omega)$。故闭集上界先用指数紧性限到紧集，取任意小闭膨胀再缩回，开集下界只用一份逆像邻域，得到 (2)。

## 两种真实点费用的条件推论

* 若 $F(s)=A(se_1)-hs\sim a s^p$，$1<p<2$，由[极小截面](shape.md#唯一流)，取 $K=K_p$、$\gamma=2/p-1$、$d_T=T^\gamma$，$X,Y$ 均集中于 $\gamma K_p$。
* 若 $F$ 满足[二次正则变化与边缘发散](logarithm.md)，按[极小圆盘](disk.md#距离与谱边)，取 $K=K_2$、$\gamma=0$、$d_T=\Lambda(T)$。此时 $X,Y$ 均集中于零，正值偏离的费用为其本身。这个读数给出了上偏离，尚未定位典型超额的更细尺度。

这两项只从距离费用推到同一个点向量的时间谱中。它们未把磁通的欧氏正测度和反射空间的能量动量测量联合为一份概率。
