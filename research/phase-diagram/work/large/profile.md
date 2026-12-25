# 周期过渡曲线和磁化平方的涨落

研究推导，待复核。三维最近邻零场的单位球面模型，$L$ 为偶数，$L,N\to\infty$，取
$$
   L\le N^{1+10^{-6}},\qquad
 b_N=N G_0-\sigma,\quad
        w=\frac L N(\beta-b_N).
$$
$G_0=U(0)$ 是全格单位正 Laplace 的格林核原点值，$\sigma>0$ 是[体临界平移](shift.md#结论)中的常数。用[立方体的核](../thermal/casimir.md#立方体的核)记
$$
 \begin{aligned}
   H(t)&= \sum_{k\in\mathbb Z^3\setminus\{0\}}
             \frac{e^{-|k|\sqrt t}}{4\pi |k|}
                -\frac{\sqrt t}{4\pi},\\
   \Psi(t)&=-H'(t)=\sum_{k\in\mathbb Z^3}
                                (4\pi^2 |k|^2+t)^{-2}.
 \end{aligned}
$$
本页用欧氏范数。$H$ 在 $t>0$ 严格递减，值域为实线。置
$$
      t_w=H^{-1}(w),\qquad X(w)=\frac1{G_0t_w},\qquad
             \rho(w)=\frac1{t_w^2\Psi(t_w)}\in(0,1).
$$

## 结论

在 $w$ 的任意紧区间上一致有
$$
 \boxed{\qquad
      \frac{\chi_L(\beta)}{L^2}=X(w)+o(1),\qquad
      \frac{N}{L^3}\chi'_L(\beta)=X'(w)+o(1)
                               =\frac{\rho(w)}{G_0}+o(1).
          \qquad}                                                   \tag{1}
$$
当 $w\to w_0\in\mathbb R$，
$$
   \boxed{\qquad
      \frac{\sqrt N}{L^2}\left(\frac1{L^3}\left|\sum_i s_i\right|^2
                            -\chi_L(\beta)\right)
        \ \Longrightarrow\
        \mathcal N\big(0,2X(w_0)^2(1-\rho(w_0))\big).
            \qquad}                                                 \tag{2}
$$
包括所有固定阶矩收敛。中心取真实有限盒期望。特别在[体阈值的窗口](beyond.md)内，无论取 $\beta_*,\beta_c$ 或有序集的任意边界点，均有 $w=o(1)$，所以给出同一个 $X(0)$、同一个极限斜率和同一个方差。该精度尚不能分辨这些温度。

## 一份周期格林核

对处在任意正紧区间的 $t$，记 $\lambda(k)=4\sum_j\sin^2(\pi k_j/L)$，$k$ 取模 $L$。有
$$
 \begin{aligned}
  \frac1{L^3}\sum_k\frac1{\lambda(k)+t/L^2}
                  &=G_0+L^{-1}H(t)+O(L^{-2}),\\
  \frac1{L^4}\sum_k\frac1{(\lambda(k)+t/L^2)^2}
                  &=\Psi(t)+O(L^{-1}).                               \tag{3}
 \end{aligned}
$$
第二式在最近代表上用 $\lambda(k)=4\pi^2|k|^2/L^2+O(|k|^4/L^4)$ 及两者可比，误差至多 $C L^{-2}\sum_{|k|\lesssim L}(1+|k|)^{-2}$，盒外尾和也至多 $C/L$。

对第一式取 $s=t/L^2$，把全格 $(W+sI)^{-1}$ 按周期平移相加。原点项是 $G_0-\sqrt s/(4\pi)+O(s)$，将去质量的差在原点附近与连续符号的差比较即可。用弧度动量 $p$，连续差 $s/(|p|^2(|p|^2+s))$ 的积分按 $(2\pi)^{-3}$ 归一为 $\sqrt s/(4\pi)$，在小球内的替换误差至多 $C s/|p|^2$，球外两项均有 $O(s)$ 积分。

说明对非零平移的精度。在 $x\ne0$ 处全格核与 $e^{-\sqrt s|x|}/(4\pi|x|)$ 的差为
$$
                O_m\left(|x|^{-3}(1+\sqrt s |x|)^{-m}\right).
$$
连续核由热核积分得出。对两个倒数符号之差在原点附近取同一光滑截断，由两分母之差为四次小量，在半径 $v\ge\sqrt s$ 的二进环带上第 $j$ 阶导数至多 $C_j v^{-j}$，最低球亦成立。取 $m+5$ 次分部，每层给 $C_m v^3(1+v|x|)^{-m-5}$。截断外的格点符号光滑，连续倒数符号的二阶起各阶导数在无穷远可积，故 $x\ne0$ 时分部可取任意高次。按层求和给所报上界。在 $x=Lk,\ k\ne0$ 求和，误差至多 $C/L^3$，主项给 $H(t)$ 的级数部分，得到 (3)。

## 水平与温度的双向识别

先取 $r=\chi_L/L^2$ 在任一正紧区间内，仍取 $b=\beta/N$，$t=(1-1/N)/(b r)$。由[校准式 (1)](calibrate.md#周期盒二点的第一项修正与两位置的差)及[超线性范围 (4)](over.md#附加探针与压回原点)，
$$
  b=\frac1{L^3}\sum_k\frac1{\lambda(k)+t/L^2}
           -\frac{\sigma}N+
   \begin{cases}
      O_*((NL)^{-1}+L/N^2),&L<N^{99/100},\\
      O_*(N^{-1+10^{-6}-1/50000}),& L\ge N^{99/100}.
   \end{cases}                                                       \tag{4}
$$
这是取 $g(0)=1$。两种误差乘 $L$ 都趋零。由[初始界](torus.md#选取质量的恒等式)有 $b\asymp1$，所以 (3) 适用，给 $b\to G_0$、$w=H(t)+o(1)$。

反过来，先给定 $w$ 的紧区间。选两个固定正水平 $r_-<r_+$ 使 $H(1/(G_0 r_-))$、$H(1/(G_0 r_+))$ 严格夹住这一区间。由[逐水平穿越](over.md#结论)，对充分大 $L,N$，两水平各仅命中一次。由刚证的关系，这两个温度严格夹住所需温度。故在其中 $\chi/L^2$ 被两个固定水平夹住。再次用 (4) 得第一式 (1)。此步不预设附加耦合下的单调性或原图上的全温度单调性。

## 斜率与方差

按[逐键公式 (2)](over.md#结论)，$\rho_*=\rho(w)+o(1)$，因为 $B(0)=L(\Psi(t)+O(L^{-1}))/b^2$。又
$$
       B(0)-B(e_1)=\frac1{6 b^2L^3}
                 \sum_k\frac{\lambda(k)}{(\lambda(k)+t/L^2)^2}
                      \longrightarrow \frac1{6G_0} .
$$
每条格边只计一次，全盒有 $3L^3$ 条，得到第二式 (1)。

加[常数模参数](torus.md) $h$，令 $q(h)=h+(1-1/N)/\chi(h)$。由[探针微分](over.md#微分)和[线性范围的同一等式](linear.md#真正的逐键导数)，$q'(0)=\rho_*+o(1)$。而显式求导给
$$
       1-q'(0)=\frac{1-1/N}{\chi^2}\frac N2
                         \operatorname{Var}(F_0),\qquad
                F_0=L^{-3}\left|\sum_i s_i\right|^2 .
$$
这给出 (2) 中的方差。对 $k\ge3$，[全阶点积界](cumulant.md#结论)给 $|\kappa_k(F_0)|\le C_k N^{1-k}\chi^k$，按 (2) 归一后至多 $C'_k N^{1-k/2}\to0$。正态分布由矩确定，故 (2) 成立。
