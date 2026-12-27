# 径向变分的逐角频率平滑界

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 的任一磁聚点。沿用[联合密度](density.md)的记号。固定带热隙、平移光滑的局部制备 $\zeta$，取
$$
       p_l(r)=\int e^{il\theta}p_\zeta(r,\theta)\,
                        \frac{d\theta}{2\pi},\qquad l\in\mathbb Z .
$$
[圆心平移的均匀平均](density.md#平移圆心与改变半径)只读 $l=0$。这里保留方向权重，每一固定 $l$ 也有径向上的正幂估计。整个论证中，制备为固定有限张小盒算子的线性组合，若各自的算子范数及平移导数范数有共同上界，盒的位置在固定紧集，支撑半径相对于 $a/8$ 有共同严格余量，物理热隙 $u>0$ 固定，则下文常数和指数对这些向量及全部物理网一致。事实上[开口形式的解析估计 (4)](radial.md#先在带热隙的向量上保留正幂)先用两份有严格余量的实开片，实片上的乘积经共同平移导数界给出[模矩的同一上界 (3)](../armmotion/heat.md#直到实轴)。取紧集内有限个这样的选择后，两常数定理所用的实区间大小、目标位置和上界都在固定范围。

## 结论

对任一紧段 $I\Subset(a,b)$ 有某个 $\delta>0$，使每个固定整数 $l$ 在 $|\epsilon|$ 充分小时都有
$$
  \boxed{\qquad
       \|p_l(\cdot+\epsilon)-p_l\|_{L^1(I)}
                               \le C_l|\epsilon|^\delta .
      \qquad}                                                       \tag{1}
$$
可共同选取 $\delta$。不要求 $C_l$ 随 $l$ 有多项式上界。

## 保留转角权

用 $d\alpha/(2\pi)$ 作圆周概率，略记 $d\bar\alpha$。将[均角平台 (3)](density.md#等角平均的平台)中 $Z_h$ 改成
$$
        Z_h^\psi(r,f)=\int\psi(\alpha)
           [K(O_{r,h}(f(\cdot-\alpha)))-K_r][\zeta]\,d\bar\alpha .
$$
设 $\psi$ 为圆周连续函数，$|\psi|\le1$。对 $0\le f\le4$ 且 Lipschitz 常数至多一，有
$$
 \boxed{\quad
   \left\| Z_h^\psi(r,f)-
     \int\psi(\alpha)
       \int\!\int_r^{r+h f(\theta-\alpha)}
               p_\zeta(s,\theta)\,ds\,d\bar\theta\,d\bar\alpha
   \right\|_{L^1(I)} \le C h^{1+\delta}.
        \quad}                                                       \tag{2}
$$
以下给出格数同时增大时的证明。只须对 $0\le\psi\le1$ 作，最后按实部、虚部的正负部分相加。

取 $n$ 个二进等格，$w=h^{1/1000}$，$nw$ 充分小。记 $b_i^w$ 为原平台，$E_i$ 为对应的整格。取 $0\le t\le4$，令
$$
  P_i(r,h,t)=Z_h^\psi(r,t b_i^w),\qquad
   p_i^\psi(s)=
       \int\psi(\alpha)\int_{E_i+\alpha}
                          p_\zeta(s,\theta)\,d\bar\theta\,d\bar\alpha .
$$
用 $c>0$ 表[热平移后的开口指数](radial.md#先在带热隙的向量上保留正幂)，置 $\tau=\min(1/1000,c)$。沿用[沿径向拼合两半](point.md#沿径向拼合两半)，有
$$
      \left\|P_i(r,h,t)-\int_r^{r+th}p_i^\psi(s)\,ds\right\|_1
                                        \le C n^2 h^{1+\tau} .       \tag{3}
$$
说明此处所有常数。平台分叉合并时，高度至多八，误差 $C n h^{1+c}$。窄缝的读数同号，可用 $|\psi|\le1$ 和[总缝费 (4)](density.md#等角平均的平台)上盖。因此
$$
  \left\|\sum_i P_i(r,h,t)
         -[k(r+th)-k(r)]\int\psi\,d\bar\alpha\right\|_1
                                    \le C n h^{1+\tau},
           \qquad k(r)=K_r[\zeta] .
$$
宽 $w$ 换成 $(2h)^{1/1000}$ 的误差也有这个界，由单调性和两次总和比较。把一格的高度加倍，其余仍为 $t$，合并后不超过常数 $t$ 加该格的 $t$ 倍平台。于是
$$
    P_i(r,2h,t)-P_i(r,h,t)-P_i(r+th,h,t)
$$
的正部积分至多 $C n h^{1+\tau}$，对全部格求和的有号误差也至多此量。故每格的绝对误差积分至多 $C n^2 h^{1+\tau}$。固定 $n,h,t$ 后将步长依次平分，$w$ 相应变小，所用估计一直有效，费用按 $2^{-j\tau}$ 求和。最后的细和在分布下趋于 $\int_r^{r+th}p_i^\psi(s)\,ds$。确实当 $t>0$，每份极限测度由[径向联合测度](radial.md#结论)在高度 $t$ 的固定内外平台夹逼下读出，再按该处同一平移的 Riemann 和即可。$t=0$ 平凡。由总变差下半连续性证得 (3)。这一步的极限可逐个 $t$ 读取，上界与 $t$ 无关。

负平台同样有
$$
     \left\|Z_h^\psi(r,-t b_i^w)
             +\int_{r-th}^r p_i^\psi(s)\,ds\right\|_1
                                        \le C n^2 h^{1+\tau}.
$$
可将 $k(r)$ 换成 $-k(-r)$、形变量换成 $-Z_h^\psi(-r,-f)$，沿反向半径作相同的合并、单调平移及二等分。所需负号开口界已包含在原估计中。

从下用各格下确界乘正平台，从上用常数四减掉各格 $4-f$ 的下确界乘平台，两边都用 (3) 和相应的反向估计。相对于 (2) 的目标积分，改成上下对应的整格高度只付 $C h/n$，由每格的高度差至多 $2\pi/n$，交换径向积分后每个角度只进入一格即可。于是 (2) 左边不超过
$$
                      C h[n^3 h^\tau+n^{-1}].
$$
取 $n\asymp h^{-\tau/4}$，得到 $\delta=\tau/4$。下文必要时减小这枚正指数。

## 平移圆心后的一只实核

先看 $l\ge2$，取 $\psi(\alpha)=e^{il\alpha}$，$f(\theta)=2+\cos\theta$。按[平移圆心 (6)](density.md#平移圆心与改变半径)，把 $Z_h^\psi$ 中的形状换成半径 $r+2h$、中心 $h n_\alpha$ 的盘，费用为 $O_{L^1}(h^2)$。径向函数一致相差 $O(h^2)$，对误差用无权正上盖即可。后者真实平移展开中的常数和一次项同 $\psi$ 正交，故 $\|Z_h^\psi\|_1\le C h^2$。在 (2) 的三重积分中换元 $x=r+2h$，半径 $s=x+ht$，令 $\phi=\theta-\alpha$。当 $-2<t<-1$ 时转角积分为零，$-1<t<1$ 时留下
$$
        w_l(t)=\int_{\cos\phi>t}e^{-il\phi}\,d\bar\phi
                         =\frac{\sin(l\arccos t)}{\pi l}.
$$
所以在任一紧内区间，(2) 给
$$
          \left\|\int_{-1}^1 w_l(t)p_l(x+ht)\,dt\right\|_1
                                      \le C h^\delta.               \tag{4}
$$
$w_l$ 在区间外置零。这里不要求 $w_l$ 的符号固定。

## 按径向频率读取

取 $\chi$ 为在 $I$ 略大的区间上等于一、紧支于 $(a,b)$ 的光滑截断，置 $g=\chi p_l$。$p_l$ 的 $L^1$ 范数由 $dk$ 的总量控制。把 $\chi$ 移入 (4) 的积分只付 $C h$，故对 $W(t)=w_l(-t)$、$W_h(t)=h^{-1}W(t/h)$，有
$$
                 \|W_h*g\|_{L^1(\mathbb R)}\le C h^\delta.
$$
$\widehat W$ 是不恒为零的整函数。取 $d_l>0$ 使 $0<|\lambda|\le4d_l$ 时无零点，取光滑截断 $\beta$ 在 $[-d_l,d_l]$ 等于一，在 $[-2d_l,2d_l]$ 外为零。令 $B$ 为其 Fourier 逆变换。因
$$
          \frac{\beta(\lambda/2)-\beta(\lambda)}
                                      {\widehat W(\lambda)}
$$
可取为紧支光滑函数，其逆变换可积，所以
$$
       \|B_{h/2}*g-B_h*g\|_1\le C_l h^\delta,\qquad
       \|\partial_x(B_{h/2}*g-B_h*g)\|_1\le C_l h^{\delta-1}.
$$
后一式仅需把乘子再乘 $i\lambda/h$。第一式从 $h$ 向小步长相加，因 $B_h*g\to g$，得 $\|g-B_h*g\|_1\le C_l h^\delta$。第二式从固定大步长加到二进 $h$ 得 $\|\partial_x(B_h*g)\|_1\le C_l h^{\delta-1}$。取 $h\asymp|\epsilon|$，比较平滑项及余项，给出 (1)。

$l=0$ 时由[相邻两只核的导数](density.md#相邻两只核的导数)知 $p_0=k'$，且 $\|p_0-\rho_h*p_0\|_1\le C h^\delta$。平移该卷积只付 $C|\epsilon|/h$，取 $h\asymp|\epsilon|^{1/(1+\delta)}$ 即得正幂，必要时共同降低 (1) 的指数。

$l=1$ 时，对坐标方向 $e_j$ 直接沿 $he_j$ 平移半径 $r$ 的盘。由[径向变分 (2)](density.md#结论)及径向误差 $O(h^2)$，
$$
      \int (e_j\cdot n_\theta)p_\zeta(r,\theta)\,d\bar\theta
        =2\operatorname{Re} K_r\bigg(\zeta,
                   \left.\frac d{dh}U(-h e_j)\zeta\right|_{h=0}\bigg)
                      \qquad\text{几乎处处}.
$$
右边为有界变差函数，因可在第一槽及导向量上极化几份单调盘读数，端点模矩一致有界。故 $p_1$ 的平移费用至多 $C|\epsilon|$。负频率由共轭给出。这就完成 (1)。
