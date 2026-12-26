# 从周期压强的对数平均选取全阶流的尺度

**条件定理，研究推导待复核。** 三维零场最近邻铁磁余弦 XY。先固定 $0<\beta_*<\infty$，主要取 $\beta_*=\beta_\chi$。周期立方体只是提供估计，自旋场仍在全格自由态上取极限。本页将[对径折叠](../insertion/period.md)的统一前提换成一项平均条件。关键在于把偶尔很大的热迹放在对数损失中，同时让正常尺度向下压小历史代价。

## 两个尺度量

在边长 $n=2^j$、$j\ge2$ 的周期立方体上取 $\beta_*$。记 $p_n$ 为单位体积对数配分，$p_\infty$ 为其极限。$I$ 为真空 Fourier 净流。设
$$
 \begin{aligned}
 F_j&=2^{3j}(p_{2^j}-p_\infty)\ge0,\qquad P_j=1+F_j,\\
 J_n&=n^{-1}\sum_{t,x,y} I_0(t,x,y)
             \sin\frac{2\pi(x+1/2)}n\sin\frac{2\pi(y+1/2)}n,\\
 L_j(s)&=\log\mathbb E_n e^{sJ_n},\qquad
 D_j=\min\{D\ge1:L_j(1/D)\le1\}.
 \end{aligned}
$$
这些量有限。唯一的周期输入为，对某个 $\epsilon>0$，
$$
  \boxed{\quad
    \liminf_{N\to\infty}\frac1N\sum_{i=2}^N
                     [\log(2+F_i)]^{1+\epsilon}<\infty .\quad}      \tag{A}
$$
尚未在临界 XY 证明 (A)。下文沿实现该平均上界的前缀工作。

**选择定理。** 给定任意 $\sigma,\delta>0$，存在 $C<\infty$，使每个足够大的所选前缀中除去至多 $\sigma N$ 个指标 $j$ 后，同时有
$$
       \boxed{\qquad P_i+D_i\le C 2^{\delta|i-j|}
                                      \qquad(2\le i\le N).\qquad}   \tag{1}
$$
这包括 $j$ 之前的全部细尺度，及 $j$ 之后直至该前缀末端的粗尺度。下面还给出其对无限自由态的稀疏指数矩后果。

**从标准柱得到 (A)。** 若只知[标准柱曲率的前缀下极限](../bound/selection.md#只测标准柱的充分条件)有限，仍可用 (A)。按[双盖的逐步支付 (3)–(5)](../../../ising-to-o-n/work/xy-cft/charge/mean.md#逐次支付横向加倍的代价)，
$$
 F_i\le C(1+\mathcal T_{2^{i-5}})+8^{-1} F_{i+1}
$$
对所有充分大 $i$ 成立。对一个好前缀到 $n$，只取 $i\le N=\lfloor n/2\rfloor$，迭代至 $n$。末端为 $O(8^{i-n}2^{2n})$，因切盒的表面代价给 $p_{2^n}-p_\infty\le C2^{-n}$。求和得 $\sum_{i\le N}F_i=O(N)$。这是下极限版，未假定未来各前缀也好。

## 指数矩的两种递推

写 $V_j=\operatorname{Var}J_{2^j}$。设 $m=2^i$，大环面边长为 $n$，每个时间层可各取一个横向次数至多 $k$、上确界至多 $S$ 的实波形 $B$，不要求沿时间的光滑性。用[半波贴片和尺度比较 (5)–(6)](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#尺度比较)，得到
$$
  \log\mathbb E_n \exp(n^{-1}B\cdot I_0)
     \le (n/m)^3 P_i ,\qquad
   n/m\ge128(1+k),\qquad 16S m/n\le D_i^{-1}.                        \tag{2}
$$
具体地，无偏移的压强差乘 $n^3$ 至多 $(n/m)^3 F_i$，带偏移的部分只用 $L_i(1/D_i)\le1$。故 (2) 不要求 $F_i$ 或 $D_i$ 有共同上界。

取 $n=2^j$、$i=j-8$ 及 $k=1$，有 $L_j(16/D_i)\le256^3 P_i$。由凸性，任一步均有
$$
                       D_j\le C P_{j-8}D_{j-8}.                       \tag{3}
$$
若 $P_{j-8}\le K$，则有改进
$$
           D_j\le\max\{1,\ D_{j-8}/4,\ C_K\sqrt{V_j}\}.               \tag{4}
$$
事实上对 $t\le4/D_{j-8}$，由正半轴 Cauchy–Schwarz，
$$
 \mathbb E_n e^{tJ_n}-1\le t\sqrt{V_j}\exp(L_j(2t)/2).
$$
取 $t$ 为 (4) 右端的倒数，$C_K$ 只须依赖 $K$。式 (3) 在坏步只增加 $O(1+\log P_{j-8})$ 的对数代价，这是保留两套递推的原因。

## 基本模改用更早的一个尺度

对固定整数 $h\ge1$，令 $k=2^h$，$i=j-h-8\ge2$。若 $P_{j-h-5}\le K$，则
$$
       \boxed{\quad V_j\le C_{h,K}
                    + C 2^{-h} P_i D_i^2 .\quad}                     \tag{5}
$$
末项的 $C$ 与 $h,K$ 无关。以下用 $n=2^j$，$p=2\pi/n$，$\omega=kp$，$K_{ab}^{[n]}$ 为[周期净流乘子](../../../ising-to-o-n/work/infrared/current.md#结论)，省略上标。

先把 $J_n$ 的两个横向波数改为 $k$。在 (2) 用 $S=16k/D_i$，$n/m=256k$。对数矩母函数有[二次下界 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)，且该波形以单位振幅读取时方差为 $n K_{00}(0,kp,kp)/4$。故
$$
 n K_{00}(0,kp,kp)\le C k P_iD_i^2,\qquad
 n K_{00}(\omega,p,p)\le C k^{-1}P_iD_i^2 .                         \tag{6}
$$
第二式用格点守恒先付 $4\sin^2(p/2)/\sin^2(kp/2)\le C k^{-2}$，再用自身频率降到零、两横频提升至 $kp$ 的单调性。

记 $L=2^{j-h-5}=n/(32k)$。在横截面 $B=(\mathbb Z/n)^2$ 上，正转移除去顶值为 $P$。由[幂迹比较 (4)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)，
$$
      H_B(L)=\log\operatorname{Tr}P^L\le (n/L)^2 F_{j-h-5}\le C_{h,K}.
$$
这就给 $\operatorname{Var}W_{2L;B}\le C_{h,K}$。为明确所需的单个长度，按所引文献 (5)–(6)，扇区能量满足 $E_{2q}\le4 E_q$ 和 $E_q\ge |q| E_1$。若 $LE_1$ 任意小，取任意多固定的二幂荷扇区，各自首值对 $\operatorname{Tr}P^L$ 的贡献都趋于一，矛盾。故 $LE_1\ge c_{h,K}>0$。将 $q^2$ 吸收入另一个 $P^L$，即得方差界。

对 $K_{00}$ 沿自身波数反变换所得 $c_t^{[n]}(p,p)$ 各项非负。对 $L\le t\le n-L$，在[两道对径折叠 (2)–(3)](../insertion/period.md#全部横频的宏观时间隙)的迹式中，将两个正转移幂都放大为 $P^{L-1}$，得
$$
    c_t^{[n]}(p,p)\le 2 n^{-2} e^{H_B(2L)}\operatorname{Var}W_{2L;B}
                \le C_{h,K}n^{-2}.
$$
于是
$$
 K_{00}(0,p,p)-K_{00}(\omega,p,p)
  =\sum_t(1-\cos(\omega t))c_t^{[n]}(p,p)
  \le\tfrac14 K_{00}(0,p,p)+ C_{h,K}/n .
$$
间隙外 $1-\cos(\omega t)\le1-\cos(2\pi/32)<1/4$。用 $4V_j=n K_{00}(0,p,p)$ 及 (6) 即得 (5)。选择 $L$ 而不逐个 $t$ 比较，使这一估计只检验一个额外压强。

## 好步压缩和坏步的总费用

固定 $0<\gamma<1/8$，对数暂取底二，令 $d_j=\log_2 D_j$。先取大数 $K$，再取固定的 $h$ 充分大，使 $C_K \sqrt{C K}\,2^{-h/2}\le 2^{-\gamma(h+8)}$，常数取自 (4)–(5)。称 $j$ 为好步，若
$$
                 \max(P_{j-8},P_{j-h-8},P_{j-h-5})\le K .
$$
由 (4)–(5)，吸收加法常数后，好步有
$$
 d_j\le\max\{C_*, d_{j-8}-8\gamma,
                       d_{j-h-8}-(h+8)\gamma\}.
$$
这里可在选 $h$ 时给末项再留因子二，以便将和放成最大值。由 (3)，全部步的同一递推只须在最大值之外加
$$
             b_j=\mathbf1_{\{j\text{ 坏}\}}
                             (C'+\log_2 P_{j-8}) .                  \tag{7}
$$
$C'$ 为绝对常数，$C_*$ 允许依赖 $K,h,\beta_*$，且覆盖所有 $j<h+10$ 的初始值，初段记 $b_j=0$。于所选前缀，坏步比例至多 $C(\log K)^{-1-\epsilon}$。**只测三项**，故此界不随随后选的 $h$ 增长。由 Hölder，
$$
           N^{-1}\sum_{j\le N}b_j\le C(\log K)^{-\epsilon}.
$$

取 $0<\eta<\min(\delta,\gamma)$。在 $[2,N]$ 中，除去 $\le\sigma N/2$ 个指标，可要求每个含 $j$ 的区间 $I$ 都满足 $\sum_I b_i\le\eta |I|$。这是离散极大不等式，按长度从大到小取互不交的违例区间，三倍区间覆盖所有违例点；先使 $K$ 充分大即可。同理除去另 $\sigma N/2$ 个指标，每个含 $j$ 的区间上 $[\log(2+F_i)]^{1+\epsilon}$ 的平均至多某个固定 $C_\sigma$。

对余下的 $j$，任取 $2\le i\le N$，沿递推从 $i$ 回溯到某步 $l\le i$，每次线性扣去 $\gamma$ 乘步长。所加的全部 $b$ 至多为 $[l,i]$ 之和，合并进含 $j$ 的最短区间便得
$$
 d_i\le C_*+\max_{l\le i}
               \{\eta(i-l+|i-j|+1)-\gamma(i-l)\}
       \le C_*+\eta(1+|i-j|).
$$
同理 $\log P_i\le C_\sigma'(1+|i-j|)^{1/(1+\epsilon)}$。这就证明 (1)。实际只须在一列前缀的均匀指标上，$\log(2+F_i)$ 一致可积。此时 (7) 的均值仍可任意小，对 $\log P_i$ 本身也可先切掉一个固定常数，再用相同极大不等式。

## 任意法向层上的稀疏窗

取 $R=2^j$，选定 $0<\delta<\alpha-1/2$，$1/2<\alpha<1$。在 (1) 里先把损失指数缩至 $0<\eta<\delta/2$。在自由图上取任意 $0\le\beta_e\le\beta_*$。对 $1\le r\le2^N$ 和一批距离至少 $c_0 r$ 的中心，令
$$
       X_l=r^{-1}\sum_e u_{l,e} I_e,\qquad
       B_r=\max(R/r,r/R).
$$
窗支撑于各自半径 $r$ 的立方体。每个方向的分量在每个本方向层上，作为另两坐标除以 $r$ 的函数，有统一 $C^{0,\alpha}$ 界，零延拓包括在内。**不同法向层的横向窗可以任意变化**。则存在 $C,c>0$，与窗数、$j,N$ 及边强度无关，使
$$
 \boxed{\quad \log\mathbb E\exp\left(\sum_l t_l X_l\right)
       \le C B_r^{2\delta}\sum_l t_l^2,\qquad
                        \sup_l|t_l|\le c B_r^{-\delta}.\quad}       \tag{8}
$$
此外单窗 $B_r^{-\delta}X_l$ 的每个固定指数矩一致有界。结论可取全格自由极限。

**证明。** 按[稀疏镜像铺满](../insertion/slab.md#稀疏放置的体积窗)的上半段，先将有限图增边到充分大的 $\beta_*$ 环面，再分固定种网格、三个方向，取胞边长 $l_0\asymp r$ 且有固定正比例零带。每胞只有有界个窗，Hölder 只损失固定倍数。设大环面边长 $n=b l_0$，$b$ 偶，每一非空胞的单独铺满对数矩最后乘 $b^{-3}$。将该胞系数的欧氏范数记为 $s$。只需证明单胞铺满的估计为 $C b^3 B_r^{2\delta}s^2$。

同[横向分频](../insertion/torus.md#再分横向频率)，将该胞除掉 $s$ 后的横向窗在周期 $2l_0$ 上作逐层 Fejér 分解。第 $q\ge0$ 段频率次数 $k_q\le C b 2^q$，幅度 $\le C 2^{-\alpha q}$。取凸权 $w_q=c_\zeta 2^{-\zeta q}$，$0<\zeta<\alpha-1/2-\delta$，归一至和一，按凸性只须估计除以 $w_q$ 的各段。在 (2) 的单位下，
$$
      S_q\le C b |s| 2^{-(\alpha-\zeta)q}.
$$
取 $m$ 为不超过 $c_1r 2^{-q}$ 的最大二幂，$c_1$ 足够小。若 $m\ge4$，则 $i=\log_2 m\le N$ 且
$$
   P_i+D_i\le C_{c_1}B_r^\eta 2^{\eta q},\qquad
   16 S_q m D_i/n\le C_{c_1}|s| B_r^\eta 2^{-(1+\alpha-\zeta-\eta)q}\le1 .
$$
这里 $c_1$ 使频率条件满足，之后再取 $c$ 小。将本段幅度放大至阈值 $S_*=n/(16m D_i)$。由[二次比较](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量) $4P(s)\le P(2s)$（此处 $P(s)$ 指任一实偏移的对数矩），从阈值回到原幅度只付 $4(S_q/S_*)^2$。所以 (2) 给
$$
 C(n/m) P_i D_i^2 S_q^2
  \le C b^3 s^2 B_r^{3\eta}
          2^{(1+3\eta-2\alpha+2\zeta)q}\le C b^3 s^2 B_r^{2\delta}.
$$
若 $m<4$，用实角配分取模，代价至多 $\beta_* n^3(\cosh(S_q/n)-1)\le C b^3 s^2 r 2^{-2(\alpha-\zeta)q}$，仍有同一界。对有限分解保留多余权于零测试，再用 Fatou。对任意预定 $|s|\le C' B_r^{-\delta}$，可先把 $c_1$ 缩小，因为 $D_i$ 增幅只有 $c_1^{-\eta}$ 而幅度条件还有 $c_1$，$m<4$ 的界只改常数。即得全部固定指数矩。

因此在 (A) 下，任意预定小损失的[带源估计 (7)](../insertion/fold.md#两个推论)可在所选格距族上使用，且 $C_p=o(p)$。取单窗指数矩的 Taylor 上界再令固定指数任意大即可。$\alpha$ 只须选定一个，若需整族损失趋于零，可分别给第 $k$ 项密度费用 $2^{-k}\sigma$ 并在同一批前缀上相交。
