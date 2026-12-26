# 互补荷源根与实场跨面响应的同一张矩阵

研究推导，待复核。先取任意零场有限铁磁球面图，$N\ge2$。取两组不交场腿，非负权为 $u,v$，记 $f=u+v,\ w=u-v$，$s_i=(X_i,Y_i,\ldots)$，$X_f=\sum_i f_i X_i$，其余同理。实场 $h X_f$ 的横核写 $T_h(i,j)$。记
$$
   D(h)=\log\left\langle e^{h X_f+\mathrm i h Y_w}\right\rangle_0,
           \qquad B(h)=h^2 u^{\mathsf T}T_h v .
$$
在[半盒](surface.md)上 $D=D_L$，$B/A\to 2J(h)$，$A=L^2$，$J(h)=\frac{h^2}2\sum |x_1|T_h(x)$。$\tau_a$ 为 $e^{D(h)}$ 的正虚根模长，$r_k$ 为 $\langle e^{h X_f}\rangle_0$ 的正虚根模长，重复列出。

## 一张矩阵的两次压缩

可以使用一列实对称可逆矩阵 $D_0$ 和实对称对合 $S$，令
$$
        Z=\tfrac12(D_0 S+S D_0),\qquad
        E_h=(I+h^2D_0^2)^{-1/2},\qquad K_h=h E_h Z E_h .
$$
则
$$
       \boxed{\begin{aligned}
          D(h)&=\lim\tfrac14\operatorname{Tr}\log(I+4h^2 Z^2),\\
          B(h)&=\lim\tfrac12\operatorname{Tr} K_h^2 ,\\
          \log\left\langle e^{h X_f}\right\rangle_0
             &=\lim\tfrac12\operatorname{Tr}\log(I+h^2D_0^2).
       \end{aligned}}                                                 \tag{1}
$$
$Z$ 在 $S$ 的两个特征空间上分别等于 $D_0$ 的对角压缩及其相反数。离开零时，$|D_0|$ 的本征值趋向 $1/r_k$ 各两次，$|Z|$ 的趋向 $1/(2\tau_a)$ 各四次。两份平方和也收敛到相应级数，不留零端余量。这里的有限矩阵是逼近工具，不要求不同切面共用同一对 $D_0,S$。

证明取[三元对称矩阵束](../../../ising-to-o-n/work/dimer-hit/cubic/pencil-cumulant.md#三元矩阵束)，$f$ 为时间方向，$w$ 在第二轴。对
$H(x,y)=\langle e^{-\mathrm i x X_f+yY_w}\rangle_0$
的逼近可写作 $\det(C+xI+yS)/\det C$。$f_i=0$ 的点先用小正权补入其中一组，再取极限。由 $|w_i|=f_i$，最高齐次部分给 $S^2=I$。取各向同性的逼近，关于 $x,y$ 分别为偶，见[两窗响应](../../../ising-to-o-n/work/dimer-hit/cubic/pencil-angle.md#横向响应的矩阵式)。取 $D_0=C^{-1}$，则
$$
  H(x,y)^2
      =\lim\det\left[I-(x^2-y^2)D_0^2+2 y Z\right].                 \tag{2}
$$
事实上在每个逼近中，将 $C+xI+yS$ 和 $C-xI+yS$ 相乘，再左右各乘 $D_0$ 即得。取 $x=y=\mathrm i h$，得到 (1) 首行，换 $y$ 反号再乘即知实对数系数。只取 $x=\mathrm i h,\ y=0$ 得末行。非零谱的断言直接沿实轴看 $x=y$ 或 $y=0$ 的根。二次系数的收敛与两种极限偶整函数的单变量乘积给出平方和收敛。

取 $x=\mathrm i h\cos(\theta/2),\ y=h\sin(\theta/2)$，即两组实场的相对转角为 $\theta$。用 (2) 除去 $\theta=0$ 的值后，逼近行列式变为
$\det[I+2\sin(\theta/2)K_h]$。在零点取负对数的二阶导数，一面是 $B(h)$，一面是 (1) 中间一行。此式也可直接从所引两窗响应的式 (3) 读出。

## 虚场角根的交错

在等权半盒上，固定 $0<r\le r_1$，用[角根位置](tail.md#三个区间) $v_a$，令
$$
                 t_a=r\sqrt{v_a^2-1}.
$$
对全部 $a\ge1$ 及 $0\le k<a$，
$$
      \boxed{\quad
          (1-r^2/r_{k+1}^2)\tau_{a-k}\le t_a\le\tau_a .
          \quad}                                                     \tag{3}
$$
特别地即使取齐次场首根，也可略去一枚角根再作反向比较。

取 $r<r_1$，逼近中 $I-r^2D_0^2$ 正定。由 (2) 在 $x=r\sqrt{1+s^2},y=rs$ 的值，$\pm1/(2t_a)$ 是
$$
             (I-r^2 D_0^2)^{-1/2} Z (I-r^2 D_0^2)^{-1/2}
$$
的非零本征值极限，每种符号各两次。确实该处 $H(x,y)=F_r(1+2s^2)$，$s=\pm\sqrt{v_a^2-1}$。上界用左右逆乘子的范数均不超过一。下界在变换后的正特征值中，用 Rayleigh 商
$x^{\mathsf T}Z x/[x^{\mathsf T}(I-r^2D_0^2)x]$。限制 $x$ 垂直于 $|D_0|$ 最大的 $2k$ 个本征向量后，分母至少为 $(1-r^2/r_{k+1}^2-o(1))|x|^2$，正特征值排序至多损失 $2k$ 位。取逼近极限即得 (3)。最后 $r\uparrow r_1$ 用[单个角根的连续性](inertia.md#一条实线的穿越数)。上述正特征值计数用的是**一个符号**的重数二。

## 实场两侧

置 $f_0(x)=x/(1+x^2)$ 对 $0\le x\le1$，在 $x\ge1$ 恒为 $1/2$。则
$$
  \boxed{\quad
     \frac{2}{(1+h^2/r_{k+1}^2)^2}
                  \sum_{a>k}\frac{h^2}{4\tau_a^2}
       \le B(h)\le
                  2\sum_a f_0(h/(2\tau_a))^2 .
         \quad}                                                      \tag{4}
$$
下界对任意整数 $k\ge0$，由 $I+h^2D_0^2$ 的 Rayleigh 商，仍只去掉 $2k$ 个最大的 $|D_0|$，正负谱各至多损失 $2k$ 位。上界对任意单位向量 $x$ 置 $a=h x^{\mathsf T} Z x$。由 $|a|\le h|D_0 x|$ 得
$$
       \frac{a}{1+h^2|D_0 x|^2}\le f_0(a_+).
$$
逐个正本征值用极小极大原理，负的改用 $-Z$。取迹时以 $h^2\operatorname{Tr}Z^2$ 控制尾部即可。半盒上固定 $h>0$，由[实场指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)和[面积极限谱](area.md#两组根)有
$$
       J(h)\le\int f_0(h/(2t))^2\,d\Gamma_\beta(t)
               \le\tfrac12 (h/2)\Sigma_\beta'(h/2).
$$
右端可与[实角增压的比较](../response/release.md#真正的两半盒)联用。下界没有将一般图上的秩损失直接传到体极限，因 $r_k$ 用的是体积根数，$\tau_a$ 用的是面积根数。
