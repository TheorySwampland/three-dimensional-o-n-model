# 真实自由柱的一荷能量误差至多为反宽度平方

**研究定理，推导待复核。** 三维零场最近邻余弦 XY，取[有限横宽比较](../thermal/strip.md)的唯一额外假设，$\beta_\chi$ 的标准柱曲率一致有界。格距取一，$\beta_\chi/2\le b<\beta_\chi$，$m=m_{\rm ax}(b)>0$ 是全格自由态轴向自旋质量。$E(r)$ 为自由横截面 $[-4r,4r]^2$、时间无限柱的真一荷能量。则有共同 $C$，使 $r\ge1$ 时
$$
       \boxed{\qquad
           m\le E(r)\le m+\frac{C}{r(1+mr)} .
       \qquad}                                                       \tag{1}
$$
特别 $mr\ge1$ 时误差至多 $C/(m r^2)$。这是每个格距、每个宽度的估计。无须先有磁场尺度极限、单点谱权的统一下界或一荷壳与更高谱的分离。

## 格点方片和侧壁

取 $R=\lceil1/m\rceil$，$1\le m R\le C_0$。按[局部原角片 (4)–(5)](../mass/patch.md#把平面命中读成一个强极限)，有荷一的时间零函数 $V$，支在 $\{0,\ldots,R-1\}^2$，满足
$$
         \|V\|_2=1,\qquad
         \|V\|_\infty\le C,\qquad
             \|P J V\|^2\ge R^2 .                                 \tag{2}
$$
这里 $J$ 映到[原格零横动量空间](../mass/patch.md#真实零横动量空间)，$P$ 是一步转移 $T$ 的 $e^{-m}$ 谱投影。第三项来自该页 $\|J^*w\|\ge R$ 及单位向量 $w=Pw$，只用格点部分。第二项用同处末段及 $mR\le C_0$，所需固定比例环带由标准柱界给出。$2$ 范数和本节期望均取全格自由态。

以 $\mathsf T$ 表全格不取零横动量的正时间转移，$\tau_z$ 是二维横移。在荷一空间 $0\le\mathsf T\le e^{-m}$，见[转移谱下界 (2)](../mass/threshold.md#谱的下限)。因此
$$
     C(j,z)=\langle V,\mathsf T^{jR}\tau_z V\rangle,\qquad
            |C(j,z)|\le e^{-m(|z|_\infty-R)_+}\qquad (j\ge0).
                                                                    \tag{3}
$$
这是沿最大横向坐标轴读带荷转移，两端范数至多原来的普通二阶范数，任意时间平移不影响横向间隔。由 (3)，在 $z$ 上的绝对和至多 $C R^2$。

另用[侧壁删边 (4)](../thermal/strip.md#远处侧壁的误差)的密度比较。对任一支在边长至多 $r/8$ 的中心立方内的有界读数，在自由方柱与全格的期望差绝对值至多
$$
                           C e^{-c m r}\|f\|_\infty .              \tag{4}
$$
确实在大自由盒先删方柱侧壁边。由[回到删边](../../../ising-to-o-n/work/xy-cft/stress/hole.md#回到删边)，内区全角边缘的单向对数密度比上界为内区至切口全端点的曲率平方。将内区扩大至半径 $s=\lfloor r/2\rfloor$ 的整盒，外部扩大至半径 $4s$ 以外，补边并用[标准柱的指数界 (2)](../thermal/strip.md#较远标准柱)及 $E(s)\ge m$，得上界 $C e^{-c m r}$。用总变差并送自由体积极限即得。小 $r$ 可调常数覆盖。时间中心可任意平移。

## 零横动量处选取能带

在两种全格空间都用归一的正转移，分别记
$$
             X=e^{mR}\mathsf T^R,\qquad X_0=e^{mR}T^R .
$$
谱在 $[0,1]$。取正整数 $n$，$T_n^{\rm Ch}$ 为第一类 Chebyshev 多项式，置
$$
       P_n(x)=\frac{1-T_n^{\rm Ch}(2x-1)}{2n^2(1-x)} .
$$
这是 $n-1$ 次多项式。令 $2x-1=\cos\theta$，它就是 $(\sin(n\theta/2)/(n\sin(\theta/2)))^2$，所以
$$
       P_n(1)=1,\quad 0\le P_n(x)\le1,\qquad
                    (1-x)P_n(x)^2\le n^{-2}\quad(0\le x\le1).
                                                                    \tag{5}
$$
$P_n^2$ 和 $(1-x)P_n^2$ 的系数绝对和都不超过 $e^{C n}$。例如先用三项递推控制 $T_n^{\rm Ch}(2x-1)$，再除以 $1-x$ 只须求累积和。

设
$$
        K_n(z)=\langle V,P_n(X)^2\tau_z V\rangle,\qquad
                f_n(p)=\sum_z e^{i p\cdot z} K_n(z)
$$
在横向动量环面上。由 (3) 和系数界，
$$
             |K_n(z)|\le e^{C_1 n-m(|z|_\infty-R)_+}.
                                                                    \tag{6}
$$
故 Fourier 级数绝对收敛。更重要的是有
$$
                0\le f_n(p)\le C R^2,\qquad f_n(0)\ge R^2.
                                                                    \tag{7}
$$
上界因为 $P_n(X)^2$ 为与横移交换的正收缩，$K_n$ 及 $C(0,\cdot)-K_n$ 都正定，而 $\sum |C(0,z)|\le C R^2$。下界由
$$
               f_n(0)=[JV,P_n(X_0)^2 JV]\ge\|P J V\|^2
$$
和 (2) 得出。有限次多项式可逐项取横向和。

## 有限方片保留能带

存在共同 $\eta>0$ 使
$$
                 f_n(p)\ge R^2/2
                 \quad \text{于 }\ |p|_\infty\le\eta/(nR).
                                                                    \tag{8}
$$
确实，在横向和中截到 $|z|_\infty\le B nR$，$B$ 固定充分大，由 (6) 及 $1\le mR\le C_0$，尾部一致至多 $R^2/10$。截断得到的三角多项式上确界由 (7) 仍至多 $C R^2$，故每个方向的导数至多 $C B nR\cdot R^2$。这个导数界可对一维次数 $d$ 的 Laurent 多项式乘 $z^d$ 后用 Cauchy 估计，在单位圆周点取半径 $1/d$，圆内外的上界至多是原上确界的 $(1+1/d)^{2d}$ 倍，外部用反转多项式。选 $\eta$ 足够小再加回尾部即得。这里不能直接把 (6) 的系数绝对和带到导数中。

取时间零的荷一方片
$$
                W=\frac{1}{n R^2}\sum_{|z|_\infty\le nR}\tau_z V .
$$
由 (3) 有 $\|W\|_2^2\le C$，由 (2) 有 $\|W\|_\infty\le C n$。又
$$
      \langle W,P_n(X)^2 W\rangle
        =\int_{\mathbb T^2}\left|
                \frac{\sum_{|z|_\infty\le nR}e^{ip\cdot z}}{n R^2}
                             \right|^2 f_n(p)\,\frac{d^2p}{(2\pi)^2}
                             \ge c_1>0 .                          \tag{9}
$$
在 (8) 的小方块内取 $\eta<1/4$，模内各项的实部至少为 $1/2$。该块上被积函数至少为 $c n^2R^2$，面积为 $4\eta^2/(nR)^2$，故得最后一步。另由 (5) 有
$$
          \langle W,(1-X)P_n(X)^2 W\rangle\le C/n^2.               \tag{10}
$$

## 传给自由侧壁

在同一温度的自由方柱上取 $X_r=e^{mR}\mathsf T_r^R$，$\mathsf T_r$ 是柱的归一正转移。取 $r\ge A nR$，$A$ 固定充分大。把相同局部函数 $W$ 放在柱心，保留其全格定义和常数。式 (9)–(10) 的左边改用柱期望和 $X_r$，每式误差至多
$$
                         C n^2\exp(C_2 n-c m r).
$$
确实每个单项式只读相距至多 $2nR$ 的两个时间零片的普通相关，合并支撑在 (4) 允许的中心盒中。归一权 $e^{j mR}$ 和多项式的系数绝对和合计至多 $e^{C_2 n}$。用 (4) 及 $\|W\|_\infty\le Cn$ 即得。$m r\ge A n$，故取 $A$ 充分大使两式误差同时不超过 $\min(c_1/2,n^{-2})$。

柱的荷一空间上 $0\le X_r\le e^{-R(E(r)-m)}$，所以用 (10) 的柱版本除以 (9) 的柱版本，得
$$
                   1-e^{-R(E(r)-m)}\le C/n^2 .
$$
当 $r/R$ 充分大时取 $n=\lfloor r/(A R)\rfloor$，即有
$$
                E(r)-m\le C/(R n^2)
                              \le C'R/r^2\le C''/(m r^2).
$$
在余下的 $mr$ 有界段，由[原横宽比较 (1)](../thermal/strip.md)即得 (1)。这一步只用了固定位宽比例时的旧估计。
