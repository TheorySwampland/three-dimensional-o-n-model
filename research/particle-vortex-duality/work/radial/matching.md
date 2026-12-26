# 只比较温度响应差也限制规范侧的隙

**条件推导，待复核。** 取 XY 临界及升温后两份[完整净流二点](../bound/heating.md)，下标 $c,h$。本文只比较
$$
                               K_c-K_h .
$$
主结论只需
$$
     \inf\operatorname{supp}\rho_c=0,\qquad
       \operatorname{supp}\rho_h\subset[m,\infty),\quad m>0.          \tag{1}
$$
例如[临界复返](../bound/selection.md)给前一项，$\mu=\liminf_R Rm(\beta_R)>0$ 给后一项，可取任意有限 $m\le2\mu$。此处 $m$ 只是一个严格正的可用下界。无须预设流谱底取等。第二节的加强会用[两侧短距估计](thermal.md)。

取两列规范侧单位磁通流，分别标作临界候选 $c$ 和升温候选 $h$，这两个名字只指定匹配中正负号。各自按[比较单位](../match/scale.md#比较的两个极限)取电荷 $e_{a,l}$、长度 $L_{a,l}$，记
$$
             B_{a,l}=\frac{e_{a,l}^2 L_{a,l}}{4\pi^2},
                \qquad s_{a,l}=L_{a,l} M_{a,l},\quad a=c,h .
$$
$M_{a,l}$ 是相应的单流反射隙下界，可取[实际单流谱底](../diagonal/spectrum.md#谱测度)。每列有[方差上界](../gauge/source.md#极限和全阶界) $B_{a,l}\|f\|_2^2$。只假定两份规范流协方差的差在每对互离紧支光滑窗上趋向 $K_c-K_h$。不要求两份规范极限分别存在，允许两份中另加任意局部接触项。也允许电荷、长度和其余参数两边分开选择。

## 一枚远镜像

在 (1) 下必有
$$
          \boxed{\quad
               \liminf_l B_{c,l}>0,\qquad
               s_{c,l}=o\big(\log(2+B_{c,l})\big),\qquad
               e_{c,l}^2/M_{c,l}\longrightarrow\infty .
          \quad}                                                    \tag{2}
$$
只需坐标时间的线性反射正性及临界候选的隙。尤其[固定深 Higgs 窗](../match/scale.md#固定窗口与红外问题)内的两份理论即便只配对分离温差仍不可能。未从 (2) 单独推出 $B_{c,l}\to\infty$。

**证明。** 取实非负非零的时间窗支在 $(1,2)$，乘一枚非零实光滑紧支空间窗，记为 $f$，只测法向磁通。将窗沿时间正向平移 $t$，与时间零镜像配对，写两份 XY 读数之差为 $H(t)$。由[法向谱的正时间公式](spectrum.md#用一枚横向动量读出正性)，每一份都是以 $2t$ 为变量的有限正 Laplace 积分。横动量权含 $|q|^2$，但非零紧支窗的 Fourier 变换不能在零附近恒为零，故临界的一份每个 $[0,\delta)$ 都有正质量。升温的一份支在 $[m,\infty)$。于是取任意 $0<\delta<m$，
$$
                 H(t)\ge c_\delta e^{-2t\delta}-C e^{-2tm}
$$
且对充分大的 $t$ 严格为正。

规范侧的法向分量在时间反射下为偶。升温候选镜像非负，临界候选镜像至多 $B_{c,l}\|f\|_2^2e^{-2ts_{c,l}}$，因为增加了 $2t$ 的空带。故每个固定且足够大的 $t$ 都有
$$
            0<H(t)\le\liminf_l B_{c,l}\|f\|_2^2e^{-2t s_{c,l}} .
 \tag{3}
$$
这里用的是原始方差上界；附加局部项不影响镜像。固定一枚 $t$ 即得第一项。在 $B_{c,l}$ 有界的任一子列，若有 $s_{c,l}\ge\delta_0>0$，取 $\delta<\min(m,\delta_0)$ 再送 $t\to\infty$ 即矛盾。在 $B_{c,l}\to\infty$ 的任一子列，把 (3) 取对数得 $\limsup_l s_{c,l}/\log B_{c,l}\le1/(2t)$，再令 $t\to\infty$。合并即得第二项。第三项由 $e_{c,l}^2/M_{c,l}=4\pi^2 B_{c,l}/s_{c,l}$ 给出。

## 两列都要保留的总谱重

现在另取[两侧局部温差的假设](thermal.md)，使 $\Delta\rho=\rho_c-\rho_h$ 满足[Abel 零总差 (8)](thermal.md#总谱重的-abel-补偿)。对每个有限质量区间取 Jordan 分解，记 $\Delta\rho_+,\Delta\rho_-$ 为相容的两份正 Radon 测度。它们的总质量相同，允许同为无穷，记为 $V$。确实若其中一份有限，则由 Abel 差趋零和单调收敛，另一份也有限且等重。由 (1)，
$$
                      V\ \ge\ \rho_c([0,m))>0 .
$$
若临界有[整条质量轴下界](spectrum.md)，则 $V\ge\pi C m$；若 $C=C_J$，则 $V\ge m/(16\pi B_J)$。

假设两列均有[全动量质量表示](../diagonal/spectrum.md#谱测度)，以 $\nu_{a,l}$ 记已经按 $L_{a,l}$ 换算的测度，故 $\|\nu_{a,l}\|\le B_{a,l}$。则
$$
      \boxed{\qquad
        \liminf_l\|\nu_{c,l}\|\ \ge V,\qquad
        \liminf_l\|\nu_{h,l}\|\ \ge V .
                   \qquad}                                         \tag{4}
$$
如果 $V=\infty$，两列都有 $e_{a,l}^2 L_{a,l}\to\infty$，此处没有证明 $V=\infty$。

只须考察其中一列总质量有界的子列。该列每个法向镜像有界，另一列由差的收敛也有界。照[互离窗的谱紧性证明](spectrum.md#分离匹配迫使规范侧每个质量区间留下谱重)，每列都有对任意 $b>0$ 一致的 $\int e^{-bM}\,d\nu_{a,l}$ 上界。共同模糊聚点 $\nu_c,\nu_h$ 因而保留每份正时间镜像。由差在每个横动量上的 Fourier–Laplace 唯一性，
$$
                        \nu_c-\nu_h=\Delta\rho .
$$
于是 $\nu_c=\Delta\rho_++\omega$，$\nu_h=\Delta\rho_-+\omega$，$\omega$ 为共同非负测度。对原有界的那一列用模糊下半连续性，得 (4)。两聚点若有一份有限，必等重且有限；原序列仍允许质量在无穷远逃逸。没有由差识别共同部分 $\omega$。

## 在有限质量区间内看到补偿

同样的 Abel 估计还能给一个有限区间。设 $0<m\le1$ 且临界有下界 $\pi C\,dM$。按[高频误差 (5)](thermal.md#强于一次的误差消去接触差)取 $1<p<2$。存在只依赖该估计与临界谱上下界的常数 $A>1$，使
$$
         \Delta\rho_-\big([m,\ A m^{-1/(p-1)}\log(2/m)]\big)
                                                   \ge \pi C m/2 .  \tag{5}
$$
确实取 $r=c m^{1/(p-1)}$，固定 $c>0$ 充分小。[Abel 误差](thermal.md#总谱重的-abel-补偿)给 $|E(r)|\le\pi C m/8$，而 $[0,m)$ 上带 $e^{-rM}$ 的正部质量至少 $7\pi C m/8$。由 $\rho_h([0,b])\le C_0 b$，$B$ 以上带权负部至多 $C'_0 r^{-1}e^{-rB/2}$。取 $B=A m^{-1/(p-1)}\log(2/m)$，$A$ 足够大，这一项至多 $\pi C m/4$。负部在 $[0,m)$ 为零，故得 (5)。它只说明在更高质量中存在超出临界的部分，未声称整个区间的**有号和**为负。
