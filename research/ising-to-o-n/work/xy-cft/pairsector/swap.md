# 用局部交换两份场控制分裂真空

**研究推导，待复核。** 取固定共形磁聚点的完整物理空间 $\mathcal K$ 和内部单态 $\mathcal L=\mathcal K^{\mathcal I}$，记 $p$ 为相应投影。两只闭包正离的水平盘代数为 $R_1,R_2$，$\pi:R_1\bar\otimes R_2\to R_1\vee R_2$ 为[正距分裂](../pulserow/annular.md#两个严格分开的边界)。对角内部群不动元在 $\mathcal L$ 上的限制忠实。$D$ 为径向能量，$o=\Omega\otimes\Omega$。这里说明从单个固定比例的闭图取得分裂真空矩的方法，允许[指数加权的界](exponential.md#允许指数增长的形式)。

## 假设与结论

$X$ 是从属于 $(R_1\vee R_2)^\mathcal I|_{\mathcal L}$ 的闭稠定算子，或有限列的闭稠定算子。按忠实正规同构及 $\pi^{-1}$ 在图投影上逐块搬运，写 $\widehat X$ 为分裂表示中的算子。设
$$
                 0<2\alpha<\gamma<1,
$$
且 $X,X^*$ 在 $\mathcal G_\gamma\cap\mathcal L$ 上作用，满足[指数损失 (5)](exponential.md#允许指数增长的形式)，列的情形采用相应的有限直和。则存在 $c,C>0$ 使
$$
 \boxed{\qquad
     \|\mathbf1_{\{|\widehat X|>N\}}o\|^2
        \le C\exp\{-c(\log N)^{\gamma/(2\alpha)}\}
                          \quad(N\ge2).
        \qquad}                                                     \tag{1}
$$
特别 $o$ 在 $|\widehat X|$ 的每个有限次幂的域中。对有共同上盖的 $X$，(1) 也有共同常数。没有假定 $X$ 在完整物理荷上已经有同样的指数图估计。

## 一枚平滑的局部交换算子

在 $\mathcal K\otimes\mathcal K$ 中，取略大于第二盘的两只同心盘 $D_- \Subset D_+$，同第一盘仍有正距。存在有界算子 $V_0$ 使
$$
      V_0(A\otimes1)=(1\otimes A)V_0\quad(A\in R(D_-)),\qquad
     V_0\in R(D_+)\bar\otimes R(D_+),\qquad
                             \langle o,V_0 o\rangle\ne0 .
$$
确实先取中间一型因子，由[内外分裂](../pulserow/annular.md#两个严格分开的边界)和[盘对偶](../fixed/lift.md)即可，亦可照[两只小盘间取一型因子](unitary.md#第一色小盘中的等距)在物理空间直接取出。将两个相同的一型因子按张量表示交换，其余乘法槽不动，得到局部交换酉。若其真空系数为零，在左侧乘以两份盘间小开盒上的有界算子，使该系数非零。小开盒可与 $D_-$ 严格类空，其双份真空循环性足够。

记 $D_\otimes=D\otimes1+1\otimes D$。对 $V_0$ 取紧支小 $D_\otimes$ 时间平均 $V$，平均核取 Gevrey 指数 $\beta\in(\gamma,1)$。可取 $\|V\|\le1$ 且真空系数非零，同时
$$
      V_t=e^{itD_\otimes}Ve^{-itD_\otimes},\qquad
      V_t(\pi(Z)\otimes1)=Z V_t
           \quad(Z\in R_1\bar\otimes R_2,\ |t|<t_*).
                                                                    \tag{2}
$$
这是因为缩小余量后第二槽仍落在交换区，第一槽则在其类空外部。$V^*o$ 在 $e^{a(1+D_\otimes)^\gamma}$ 的域中，由 Gevrey 核的 Fourier 衰减，且同一界对所有 $V_t^*o$ 成立。置
$$
             Y=V(p\otimes1)V^*,\qquad
             y=\langle o,Yo\rangle\ge|\langle o,V o\rangle|^2>0 .
$$
这里只向第一份场投单态。因 $p$ 与 $D$ 及单态代数交换，(2) 可用于 $Y$ 的时间平移及每一枚对角不动投影。

## 小区间的谱尾

置 $P_N=\mathbf1_{\{|\widehat X|>N\}}$，它属于两槽代数并对角不动。对 $|t|<t_*$，有
$$
 \begin{aligned}
   F_N(t)&=\langle o,P_N e^{itD_\otimes}Yo\rangle\\
       &=\big\|(\mathbf1_{\{|X|>N\}}p\otimes1)V_t^*o\big\|^2 .
 \end{aligned}
$$
右端使用 $X$ 原来在 $\mathcal L$ 上的谱投影，因 $\pi(P_N)$ 的单态限制就是它。对任意整数 $k\ge1$，由[乘积的指数界 (6)](exponential.md#允许指数增长的形式)，右端至多
$$
               N^{-4k}\exp\{C(1+k)^{\gamma/(\gamma-\alpha)}\}.
$$
具体把 $(X^*X)^k$ 作用于第一槽，用 $p\otimes1$ 压缩后的 $V_t^*o$ 仍有第一槽的指数能量界。单槽的图界张量恒等后保持，可在第二槽取正交基逐项求平方。取 $k$ 为 $(\log N)^{(\gamma-\alpha)/\alpha}$ 的适当小倍数，得
$$
          |F_N(t)|\le C\exp\{-c(\log N)^{\gamma/\alpha}\}
                                      \qquad (|t|<t_*).           \tag{3}
$$

## 正能延拓

$F_N$ 在上半平面全纯且绝对值至多一，边界连续。对 $\log |F_N|$ 用调和测度，区间 $(-t_*,t_*)$ 在 $iT$ 的权至少为 $c'/T$，$T\ge1$。故
$$
         |F_N(iT)|\le C\exp\{-c'(\log N)^{\gamma/\alpha}/T\}.
$$
另一方面[物理首层](../screening/low.md#结论)给 $D_\otimes$ 的真空以上有严格正隙 $d_0$，所以
$$
       \big|F_N(iT)- y\langle o,P_N o\rangle\big|\le e^{-d_0T}.
$$
令 $T=(\log N)^{\gamma/(2\alpha)}$ 即得 (1)。时间延拓损失了一半指数，这正是本页需要 $2\alpha<\gamma$ 的位置。
