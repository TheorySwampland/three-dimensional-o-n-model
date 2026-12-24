# 严格低于有序起点时的自由薄层

在三维最近邻铁磁 XY 取 $S_w=\mathbb Z^2\times\{1,\ldots,w\}$ 的诱导子图，所有横向和竖向边强均为 $s>0$，用自由穷竭定义点积核 $G_{w,s}$。记 $g_s(r)$ 为全格零场自由态相距 $r$ 的轴向点积。把 $x=(u,i),y=(v,j)$ 写成水平坐标与层号。以下为研究推导，待复核。

## 结论

存在不依赖层号 $i$ 的水平逆关联长度
$$
 \mu_w(s)=-\lim_{n\to\infty}\frac1n\log G_{w,s}((0,i),(ne_1,i)),
 \qquad
 G_{w,s}(x,y)\le e^{-\mu_w(s)|u-v|_\infty}.
$$
对 $0<s<\beta_c$ 有
$$
 \boxed{\quad
   \mu_w(s)\ge c(\beta_c-s)^3/w^2,\qquad
   \sum_{k\ge0}\frac{1}{2^k\sqrt{\mu_{2^k}(s)}}<\infty .
 \quad}                                                             \tag{1}
$$
第二式给出固定 $s$ 下 $\mu_w(s)w^2/\log^2(2w)\to\infty$，具体点态推导在末节。若 $s<t<\beta_c$ 且 $g_t(r)\le C(1+r)^{-p}$，$p\ge1$，则还有
$$
                  \mu_w(s)\gtrsim_{s,t,C,p} w^{-2/(2p-1)} .           \tag{2}
$$
这些结果不要求 $s\ge\beta_\chi$。在 $s=\beta_c$ 没有向右的无序温区可供积分，仍须区分原有[端点薄层估计](../../../ising-to-o-n/work/embedding/association/slab.md)。特别地，(1) 不给出关于所有 $w$ 一致的正质量，尚未排除 $\beta_\chi<\beta_c$。

## 任意有限连通截面

固定截面 $D\subset\mathbb Z^2$ 有限连通，在 $\mathbb Z\times D$ 上沿第一轴转移，用[柱体传递谱](../../../ising-to-o-n/work/lee/spectrum.md#传递算子)的单层核 $K$。截面形状未用入该构造。中性及一荷扇区的首值分别为 $\lambda_0,\lambda_1$，取 Fourier 系数为正的单位首向量 $\psi_0,\psi_1$。每个扇区内 $K$ 的 Fourier 矩阵元严格正，源于 $D$ 连通，故首值简单。置
$$
 E_D=\log(\lambda_0/\lambda_1),\qquad
 a_z=\langle\psi_1,z_z\psi_0\rangle,\qquad
 A_D=\sum_{z\in D}a_z^2,
$$
$z_z$ 表示在该点乘 $e^{\mathrm i\theta_z}$。各量依赖 $s$。任一同列二点沿时间的指数质量为 $E_D$，由传递谱及 $a_z>0$ 即得。只留一根轴向直线得 $E_D\le\log(I_0(s)/I_1(s))$，$I_n$ 为第一类修正 Bessel 函数。因此 $s\cosh E_D\le C$ 在 $0<s\le\beta_c$ 一致。

使用有限柱可直接得到
$$
 E_D(s)-E_D(t)\ge\int_s^t
        \frac{d\log u}{(u\cosh E_D(u)\,A_D(u))^2}
        \qquad (0<s<t).                                             \tag{3}
$$
具体地，取时间 $0,\ldots,n$，两个端层内边各取一半耦合，首尾同一截面点 $o$ 放两端 $a,b$，记该图的点积为 $G$。令 $\mathcal C_l$ 是从时间 $l$ 到 $l+1$ 的边。由[单位割上的两矩和定向平方界](../../../ising-to-o-n/work/infrared/inverse.md#有限割)，
$$
 \partial_{\log u}\log G(a,b)\ge\sum_{l=0}^{n-1} W_l^{-2},\qquad
 W_l=\frac{u}{2G(a,b)}
    \sum_{ij\in\mathcal C_l}\big(G(a,i)G(b,j)+G(a,j)G(b,i)\big).
$$
该处只用每道割净流为一、各割无公共边和其余导数非负，故适用于这里的矩形柱与半边权。固定 $D,u$ 后，$\min(l,n-l)\to\infty$ 时
$$
 G(a,b)\sim a_*^2 e^{-n E_D},\qquad
 G(a,(l,z))\sim a_*a_z e^{-l E_D},
 \qquad a_*=\frac{\langle\psi_1,z_o\rangle}{\langle\psi_0,1\rangle}>0 .
$$
这是把 $K^l,K^{n-l}$ 在对应扇区上归一后取算子范数极限。另一端对称，故 $W_l\to u\cosh E_D\,A_D$。先积分再除以 $n$，用非负性、内部各割的平均极限和 Fatou 即得 (3)。

对每个整数 $n\ge0$，以 $G_{D,s}$ 表示无限长柱的自由点积核，有
$$
 A_D(s)\le e^{n E_D(s)}
            \max_{z\in D}\sum_{z'\in D}
                    G_{D,s}((0,z),(n,z')).                            \tag{4}
$$
事实上该矩阵是 $z_z\psi_0$ 经正算子 $(K/\lambda_0)^n$ 形成的 Gram 矩阵。只保留 $\psi_1$ 投影就给出 $e^{-n E_D}aa^{\mathsf T}$，用最大行和控制算子范数。这里要保留可调的时间 $n$。

## 把另一条水平轴放开

取 $D_L=\{-L,\ldots,L\}\times\{1,\ldots,w\}$。由 Ginibre 和同列质量公式，$E_{D_L}$ 随 $L$ 不增。记极限为 $\mu_w$。任意两点的水平第一坐标差为 $r$ 时，用单荷转移算子范数得点积不超过 $e^{-r E_{D_L}}$。送 $L\to\infty$ 后交换两条水平轴即得开头的指数上界。反向对同列二点只需保留一根固定 $D_L$ 柱，再送 $L\to\infty$，故每列确有同一指数质量。

取 $Q_u=1+2\sum_{j\ge1}g_u(j)$。由[温度内壳和](../../../ising-to-o-n/work/os/temperature.md#结论)及轴向单调性，
$$
 Q_u\le C/(\beta_c-u) \qquad (0<u<\beta_c).
$$
在 (4) 取 $n=0$。用全格核放大后，另一水平轴相差 $j$ 时的各层点积至多 $g_u(|j|)$，故 $A_{D_L}\le w Q_u$。代入 (3) 并令 $L\to\infty$，再令 $t\uparrow\beta_c$，舍去右端质量即得 (1) 第一式。

## 在实际质量尺度投影

对 $0<u<\beta_c$，写 $m=\mu_w(u)>0$。若两水平轴坐标分别相距 $n,j\ge0$，有
$$
 G_{w,u}(x,y)\le
   e^{-m\max(n,j)/2}\,g_u(\lfloor\max(n,j)/4\rfloor).                 \tag{5}
$$
确实以 $d=\max(n,j)$ 对应的较长轴为时间。先在该方向的无限长柱用转移，左右各留 $\lfloor d/4\rfloor$ 步，剩余至少 $d/2$ 步的算子范数至多 $e^{-md/2}$。两端向量的平方范数都是同列点积，增边到全格后至多 $g_u(2\lfloor d/4\rfloor)$。送截面长度到无穷即得 (5)。

取 $n=\lceil1/m\rceil$。在 (4) 先将点积放大为薄层点积，使用 (5) 对另一水平位移 $j$ 求和，得
$$
 \limsup_L A_{D_L}(u)
 \le C w (1+m^{-1})\,g_u(\lfloor 1/(4m)\rfloor).
$$
这里 $u\in[s,t]\subset(0,\beta_c)$，常数可依赖 $s$，因为 $e^{nE_{D_L}}\to e^{nm}\le e^{1+m}$ 且 $m$ 有上界。于是 (3) 经 Fatou 给出
$$
 \boxed{\quad
 \mu_w(s)-\mu_w(t)\ge \frac{c_s}{w^2}\int_s^t
   \frac{\mu_w(u)^2}{g_u(\lfloor 1/(4\mu_w(u))\rfloor)^2}\,du .
 \quad}                                                              \tag{6}
$$
在 (2) 的幂次假设下，被积函数至少为 $c\mu_w(s)^{2-2p}$，即得 (2)。

最后固定 $s<t<\beta_c$，令 $d_k=2^{-2k}\sum_{Q_{2^k}}G_t(0,x)$，这里 $Q_{2^k}$ 表示全格立方体。由[内壳和与滑动界](../../../ising-to-o-n/work/os/temperature.md#结论)，$\sum d_k<\infty$，且 $k d_k\to0$。写 $w=2^k$。若 $\mu_w(s)\le 1/(8w)$，则在 $[s,t]$ 上由单调性与上述滑动界
$$
   g_u(\lfloor 1/(4\mu_w(u))\rfloor)
             \le C \mu_w(u)\, d_k.
$$
代回 (6)，得到 $1/(w\sqrt{\mu_w(s)})\le C_{s,t}d_k$。另一情形该比值至多 $\sqrt{8/w}$。两项都可和且都是 $o(1/k)$，得 (1) 第二式与二进半径上的点态极限。再由增厚只会降低 $\mu_w$ 补齐所有整数厚度。
