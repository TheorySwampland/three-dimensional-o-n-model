# 真球与远半空间的反向相对熵

**条件定理，研究推导待复核。** 三维最近邻临界自由 XY，假设标准柱曲率一致有界。取任一磁场子列极限，$A$ 为半径 $r$ 开球记录，$X$ 为距球心 $R\ge 40r$ 的完整开半空间记录。记联合律 $\mu$、真实边缘乘积 $\lambda$、$k=d\mu/d\lambda$，并沿用[真层镜像估计](collision.md)的
$$
                       b=1+2\epsilon>1,\qquad \delta=(r/R)^b .
$$
则除了正向互信息 $D(\mu\Vert\lambda)\le C\delta$，还有
$$
       \boxed{\qquad
           D(\lambda\Vert\mu)\le C\delta,\qquad
          \int_{\{k<1/2\}}|\log k|^p\,d\lambda
                               \le C_p\delta\quad (0<p<b).
        \qquad}                                                     \tag{1}
$$
更精确地，对 $T\ge1$，
$$
               \lambda\{k\le e^{-T}\}
                     \le C\delta\left(\frac{\log(2+T)}{T}\right)^b . \tag{2}
$$
这是负对数矩，未得到 $1/k$ 的正幂矩。下文先对原格作一个关于事件的估计，最后利用格点在实区间中变密，因此 (1) 只声称对极限真磁场成立。原格尺度一致的正向估计见[平方散度 (1)](collision.md#远半空间对真球内全部记录的平方散度严格幂)。

## 原格上的小事件比较

暂以原格单位计 $R,r$，在无穷自由态计算，取 $R\ge 36r$。设 $0\le F\le1$ 可依赖一整半空间和一个球，记相同读数在真实边缘独立时的平均为 $p$，在原联合律下的平均为 $w$。假设 $w\le e^{-T}p$，$T\ge1$。由[真实边缘的三角判别式 (2)](collision.md#远半空间对真球内全部记录的平方散度严格幂)及 Cauchy，
$$
                (p-w)^2\le C\delta(p+w),\qquad p\le C'\delta .
$$

在中间整层分隔，令 $R_0=\lfloor R/2\rfloor$、$m=R-R_0$，忽略不超过一格的整数调整。以 $\pi$ 为整层边缘，$q$ 为球端在半径 $\lfloor R_0/4\rfloor$ 同心自由盒下的边缘，$\rho=\pi\otimes q$。令 $D$ 为球端真角和距其中心 $R_0$ 的整层联合密度，相对于 $\rho$。$v$ 为给定原半空间的边界整层后、将 $F$ 的球端实参固定不动的半空间条件均值。注意这里 $v$ 不使用给定球端的半空间条件律。由[真层镜像](collision.md)和对球端投影，
$$
     \|D-1\|_{L^2(\rho)}\le C\sqrt\delta,\qquad
       \int v\,d\rho\le C\delta,\qquad \|v\|_{L^2(\rho)}\le C\sqrt\delta .
$$
确实 $p$ 与 $\int v$ 之差至多为 $C\sqrt{\delta\int v}$。

以 $P$ 为正整层转移，只作用在第一槽。置
$$
          H(z)=\langle D,P^{m z} v\rangle_{L^2(\rho)}
                              \qquad (\operatorname{Re}z>0).
$$
沿整数格 $j=m z$，此式为间距 $R_0+j$ 时同一读数的真实均值；特别 $H(1)=w$。由 $P1=1$ 和上式，
$$
                 |H(z)|\le\int v+C\sqrt\delta\|v\|_2
                                \le C'\delta .                      \tag{3}
$$
$H$ 是半轴右侧的有界全纯函数，零谱按零处理。下述短距估计在小量之外保留同一 $\delta$ 因子。

## 保留距离幂的短步

令 $m/3\le j\le m$ 为整数，$f=P^j v$，$g=f\mathbf1_{\{P^m v\le \eta\}}$，$0<\eta\le1$。沿用[向短隙传递](product.md#向短隙传递)的正谱论证，
$$
  \|g\|_2^4
       =|\langle P^j g,v\rangle|^2
       \le C\delta\langle g,P^{2j}g\rangle
       \le C\delta\langle g,P^{m-j}f\rangle
       \le C\delta\eta\int g\le C'\delta^2\eta .
$$
其中 $2j\ge m-j$，只在整数步使用保序性。还须处理常函数方向。由 $P^{m-j}g\le P^m v$，在 $D\ge1/2$ 及补集分开，得
$$
        \int g=\int P^{m-j}g\le 2w+C\sqrt\delta\|g\|_2
                              \le 2w+C'\delta\eta^{1/4}.
$$
这里 $\rho\{D<1/2\}\le C\delta$。于是
$$
       \langle D,g\rangle\le 2w+C\delta\eta^{1/4},
       \qquad
       \langle D,f-g\rangle\le w/\eta .
$$
取 $\eta=e^{-4T/5}$，便有
$$
                0\le H(j/m)\le C\delta e^{-T/5}
                                  \qquad (m/3\le j\le m).           \tag{4}
$$
另一方面对任何整数 $j\ge m$，在新间距 $R_0+j$ 使用[真边缘比较](collision.md)，真实边缘乘积仍相同，得
$$
                    p\le 2H(j/m)+C\delta(j/m)^{-b}.                 \tag{5}
$$
确实若 $p>2H(j/m)$，直接用本页第一个 Cauchy 界。

## 右半平面上的尺度回传

回到指定磁场极限。固定 $T\ge2$，取 $F=\mathbf1_{\{k\le e^{-T}\}}$，若 $p=\lambda F>0$。用两端固定磁窗的有界连续柱函数在 $\lambda+\mu$ 的一阶范数逼近，取值仍限于 $[0,1]$。对足够好的逼近及其在充分细格点上的实现，有 $w\le e^{-T/2}p$，这里两均值取各自对应的律。可直接取一条对角列使独立均值趋于所要的 $p$。球和半空间在原格上留有上述余量，用[欧氏对称](../../os/field.md)可先令半空间法向为格轴。

由 (3) 抽收敛的局部全纯子列，仍记极限为 $H$。格点在正实区间变密，故 (4) 在整个 $[1/3,1]$ 上以 $T/2$ 代 $T$ 成立，(5) 在所有实 $s\ge1$ 成立。由此
$$
                     |H(s)|\le C\delta e^{-cT/s}\qquad(s\ge1).
                                                                     \tag{6}
$$
具体在右半平面去掉缝 $I=[1/2,3/4]$，取调和函数
$$
                   V(z)=\int_I\log\left|
                                      \frac{z+x}{z-x}\right|\,dx .
$$
它非负有界，在虚轴及无穷处为零，在实 $s\ge1$ 上至少为 $c'/s$。取 (3)、(4) 的较大常数，在 $\log(|H|/(C\delta))+c_1 T V$ 上用次调和最大值原理，$c_1$ 充分小，由实缝边界值即得 (6)。

取 $s=\max(1,c_2 T/\log(2+T))$，$c_2$ 足够小，由 (5)、(6) 得 (2)。有界 $T$ 直接用[较低密度区](collision.md#较低密度区)。由于 $b>1$，对 $T$ 积分得 (1) 的负对数矩。最后
$$
        D(\lambda\Vert\mu)=\int (k-1-\log k)\,d\lambda .
$$
$k\ge1/2$ 处的被积项至多为 $C(k-1)^2/(1+k)$，其余处用一阶负对数矩即证。反向相对熵的估计同样允许任意两端观测缩小，由数据处理不等式即可。
