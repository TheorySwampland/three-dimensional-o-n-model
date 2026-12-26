# 大截面的实际输入在半径坐标中的极限

**研究推导，待复核。** 取[整个类时重数](timelike.md)和[终端模共轭](terminal.md)的三维自由 XY、W、$s,j,B=B_\infty$、$\mathcal W_s,\mathcal V,U(\tau),W_L$，$d=\Delta-1/2$。在标准部分的类时质量谱上，$j$ 在 $p,k,m$ 坐标是逐点的一份共轭 $j_s$，$j_s B j_s=-B$。确实 $j$ 保持各平移动量的谱，且与推进、零向旋转、物理伸缩交换，见[反向支撑的坐标](reverse.md#模共轭的坐标及辛补)。右楔的 $J_W$ 在 $p,Y,r$ 坐标为逐点的 $j_0$。这里正半径输出使用 $r^{2d-1}dr$，即从对数坐标撤掉乘子 $r^d$。横向 Fourier 核为 $e^{-ikY}/\sqrt{2\pi}$。

## 结论

写
$$
     A_L=e^{-iL H_0}e^{-iQ_0/L},\qquad
           H_0=(k^2+\mathsf M^2)/(4p),\quad Q_0=p(Y^2+R^2).
$$
在每个 $p>0$ 纤维取 $\mathcal D_t=D^Y_t\otimes S_t$，其中 $S_t$ 为[剩余质量空间的物理伸缩](../atlas/causal.md#三种半径)，$D^Y_t h(Y)=e^{-t/2}h(e^{-t}Y)$。设
$$
                  Z_L=\mathcal D_{-\log(L/p)} A_L^*
$$
按直积分作用。对每个标准部分的类时波包 $\xi(p,k,m)$ 有
$$
  \boxed{\quad
       Z_L\xi =
          2^\Delta e^{i\pi\Delta/2}
                  W_L (2r^2/p)^{-iB}\xi(p,2Y,2r)+o_{\mathcal H}(1).
          \quad}                                                    \tag{1}
$$
右端在实际 $R=0$ 的部分补零，误差在整个 Hilbert 范数趋零。没有把 $W_L$ 换成固定嵌入。并且
$$
         \boxed{\qquad
            \|j_0 W_L v-e^{i\pi\Delta} W_L j_s v\|\to0
                                     \qquad(v\in\mathcal W_s).
                 \qquad}                                            \tag{2}
$$
即大截面的同一份近等距既[交织光面形状和整锥探测器](timelike.md#结论)，又在给定相位下交织两个实结构。这里 $j_0$ 按正半径重数作用。

## 质量空间的计算

令 $a=L/p>0$，记 $H=\mathsf M^2/4$。质量因子是
$$
                     Z_a^m=S_{-\log a} e^{iR^2/a} e^{iaH}.
$$
先证对 $f\in L^2(m^{2d-1}dm;\mathcal W_s)$，
$$
        Z_a^m f= 2^d e^{i\pi d/2}
                      W_a(2r^2)^{-iB} f(2r)+o(1)
                                       \qquad(a\to\infty).          \tag{3}
$$
在施最左两因子前，对输入 $f$ 先乘 $e^{ia m^2/4}$。下面以 $\mathcal H_{2d}$ 表[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)，以 $P_+$ 表实际正半径投影。则在径向范数有
$$
       P_+e^{iaH}f
          =W_a\mathcal H_{2d}
               \big[e^{ia m^2/4}(m^2/2)^{-iB} f(m)\big]+o(1).       \tag{4}
$$
左边用实际的质量与半径换元。取紧支远离 $m=0$ 的光滑标量窗 $h(m)$，令 $f=h v$，其中 $v\in\mathcal W_s$ 在 $B$ 的有界谱带。转入对数半径 Fourier 坐标。两边均有 Hankel 所给的同一模一乘子和频率反号。除去它，在径向频率 $-at$ 处要分别读
$$
 \begin{aligned}
    &U(-at)\int e^{ia(e^{2x}/4-tx)}e^{dx}h(e^x)v\,\frac{dx}{\sqrt{2\pi}},\\
    &W_a\int e^{ia(e^{2x}/4-tx)}
         e^{dx}h(e^x)(e^{2x}/2)^{-iB}v\,\frac{dx}{\sqrt{2\pi}} .
 \end{aligned}
$$
取一正紧段 $[c,C]$，内含 $m^2/2$ 在支撑上的全部值并留正隙。在其外分部积分得两者的 $a\,dt$ 平方范数趋零。在其内唯一驻点为 $e^x=\sqrt{2t}$。按[同一驻点计算](timelike.md#光面形状和无穷远探测器)，两主项相差一个模至多 $C_h a^{-1/2}$ 的公共标量乘
$$
                         U(-at)v-W_a t^{-iB} v .
$$
余项为 $O_{h,v}(a^{-3/2})$，振幅的有限阶导数由 $B$ 谱带控制，向量值估计也可在谱表示逐点作。由[类时重数的极限 (1)](timelike.md#结论)证明 (4)。按稠密性可放开全部限制。

(4) 右端范数趋于 $\|f\|$，因为 $W_a$ 只作用于角槽，可先撤去标量 Hankel 与相位，再用 $\|W_a w\|\to\|w\|$ 及支配收敛。故实际零半径分量趋零。

在一次空间有标量强极限
$$
       a^d e^{iar^2}
       \left(\mathcal H_{2d}\,[e^{ia m^2/4}g(m)]\right)(ar)
                          \ \longrightarrow\ 2^d e^{i\pi d/2}g(2r).
$$
取 $g=e^{-c m^2}$ 直接按高斯公式，左边是
$$
       a^d e^{iar^2}
       (2c-ia/2)^{-d}\exp[-a^2r^2/(4c-ia)] .
$$
主相位抵消，得所写强极限，范数也精确匹配。按全备性及等距延拓到一般输入和角向量值输入。应用于 (4)，取 $g(m)=(m^2/2)^{-iB}f(m)$，就有 (3)。

## 恢复总动量和共轭

横向因子完全相同，在 $k$ 变量用普通 Fourier，极限为 $h(k)\mapsto\sqrt2 e^{i\pi/4}h(2Y)$，由高斯及平移调制高斯验证即可。合 (3)，在固定 $p>0$ 时由[尺度交织](timelike.md#结论) $W_{L/p}w-W_L p^{iB}w\to0$。按简单张量、等距及支配收敛放开 $p,k$，得到 (1)。该式的 $2^\Delta$ 正是 $k=2Y,m=2r$ 的平方根 Jacobian。

由于 $\mathcal D_{-\log(L/p)}$ 与 $J_W$ 交换，有 $J_W Z_L=Z_L J_L$，其中 $J_L=A_L J_W A_L^*$。由[标准部分的强极限](terminal.md#退化部的弱极限)，$\|J_W Z_L\xi-Z_L j\xi\|\to0$。以 (1) 分别展开两项。$j_s$ 反线性，$j_s B j_s=-B$，故它与 $(2r^2/p)^{-iB}$ 的酉作用交换。可取 $\xi$ 使 $(2r^2/p)^{-iB}\xi(p,2Y,2r)$ 为任一实单位标量窗乘指定角向量 $v$。公共相位受 $J_W$ 共轭，因而恰得 (2)。
