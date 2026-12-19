# 一个远点的横向关联已经能检验刚度纪录

三维最近邻 XY 取 $\beta=\beta_\chi$，令 $T=\mathcal T_R=\max_{1\le j\le R}\mathcal T_j$。在齐次纵场 $h>0$ 下先取全格自由极限。写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 M(h)=\langle\cos\theta_0\rangle_h,\quad
 \chi_h=M(h)/h,\quad
 I_h=\tfrac12\sum_x x_1^2 K_h(x)=\chi_h \xi_h^2,\qquad
 L=(hM(h))^{-1/3}.
$$
此处 $L$ 是场确定的长度，原自由柱的长度仍为 $2R+2$。

## 单点判据

固定任意 $B>0$，置 $n(h)=\lceil B L\log(2L)\rceil$。若有任意固定 $\epsilon>0$ 和 $C<\infty$ 使对所有充分小的 $h$ 成立
$$
                 \boxed{\quad K_h(n(h)e_1)\le C L^{-2-\epsilon},\quad}     \tag{A}
$$
则 $\sup_R\mathcal T_R<\infty$。因此若刚度无界，对**每个**固定 $B>0$ 都有
$$
                  \limsup_{h\downarrow0}
                     \frac{\log K_h(n(h)e_1)}{\log L}\ge-2 .
$$
这里只假设每个场一个格点的读数，并容许核在更近的距离较大。关键是同时把两条带的虚角平移到关于零对称的位置。这样轴向位移远超带距的项只受一半的角差放大。还要用正场单调性在不同的场之间传递单点界。下文没有假设带场二阶矩体积有界，也不要求谱底原子。**(A) 尚未证明。**

## 纪录强迫的点态下界

对每个充分大的纪录，取 $hM(h)=T/R^3$，即 $L=R/T^{1/3}$。存在只依赖模型的 $c,C>0$，对**每个整数** $n\ge1$ 同时有
$$
 \boxed{\quad
 I_h^{3/2} K_h(ne_1)
 \ \ge\ c R^{5/2}
 \exp\!\left[-C\left(\frac nR+\sqrt{\frac{n\log(2R)}R}\right)\right].
 \quad}                                                               \tag{1}
$$
在这里 $I_h\le C R^4$。因而可直接用 $cR^{-7/2}$ 替换 (1) 右侧的 $cR^{5/2}$，同时去掉左侧的 $I_h^{3/2}$。这给单个指定格点的下界，未要求横向平面谱下缘有原子，也没有假设正场二阶矩体积有界。

仅用 (1) 而不改变虚角轮廓，下面任一上界对所有充分小的 $h$ 成立也能推出 $\sup_R\mathcal T_R<\infty$，其中 $\epsilon>0$ 任意固定，
$$
 \begin{split}
 I_h^{3/2}K_h(n(h)e_1)&\le C L^{5/2-\epsilon},\\
 K_h(n(h)e_1)&\le C L^{-21/4-\epsilon}.
 \end{split}                                                          \tag{2}
$$
若第一项只达到端点 $\epsilon=0$，仍给出
$$
 \boxed{\qquad
 \mathcal T_R\le C
 \left(\frac{\log(2R)}{\log(2+\log(2R))}\right)^6 .
 \qquad}                                                             \tag{3}
$$
(A) 将 (2) 第二项所需的 $21/4$ 降到了 $2$。第一项另用二阶矩，尚未由临界性证明其端点。

## 平面谱到指定格点

有如下适用于任意固定正场的比较。令 $S=\sum_{x_1\ge n}K_h(x)$，则
$$
                   K_h(ne_1)\ge c S^{5/2}/I_h^{3/2}.                  \tag{4}
$$
确实，$K_h(j,z)\le K_h(j,0)$ 对 $z\in\mathbb Z^2,j\ge0$ 成立，且 $K_h(j,0)$ 随 $j$ 不增。在有限自由截面上先取无限时间，用原转移核在两边各乘上半层纵场。除以最大本征值后得到正半定收缩 $P_h$，平稳首向量为 $\psi_h$。这时两点为 $\langle Y_0\psi_h,P_h^jY_z\psi_h\rangle$，其中 $Y_z=\sin\omega_z$。正半定性给两同点读数的几何平均上界及同点读数的单调性。截面穷竭后由平移不变性即得所需比较。此迭代极限为自由极限，因为横向核是点积和纵向二点之差，两者可分别由增边增场夹逼。

由立方对称有 $\sum_x|x|_2^2 K_h(x)=6 I_h$。若 $S>0$，取 $D=\lceil\sqrt{12 I_h/S}\rceil$，在 $x_1\ge n$ 的区域内，$[-D,D]^3$ 至少保留 $S/2$。因 $n\ge1$ 有 $S\le2I_h$，故格点数至多为 $C(I_h/S)^{3/2}$。每个格点的读数至多 $K_h(ne_1)$，这就证明了 (4)。

按[长平板的必要条件 (1)](tail.md)，同一个 $h$ 对所有 $a\ge1$ 均满足
$$
 \chi_h\pi_h\{E\le b\}\ge c R e^{-Ca},\qquad
 b=\frac C R\left(1+\frac{\log(2R)}a\right).
$$
给定平面谱质量 $E$，右半线 $j\ge n$ 的概率是 $e^{-nE}/(1+e^{-E})$，故
$$
 S\ge c R \exp[-C(a+n/R+n\log(2R)/(aR))].
$$
取 $a=1+\sqrt{n\log(2R)/R}$，代入 (4) 得 (1)。各次比较只在选定的固定场进行，改变 $a$ 不改变场值。

## 临界二阶矩与直接推论

令 $g$ 为原自由截面的化学势压强。由[相对熵下界 (1)](entropy.md)与[主文 (7)](proof.md)，
$$
 \frac{2h^2 I_h}{27R^2}
 \le g(1/R)+hM(h)-P(h)
 \le C T/R^3 ,
$$
其中 $P(h)\ge0$ 为加场增压。故在所选的 $h$ 有
$$
 I_h\le C R^2\chi_h,\qquad \chi_h\le C R^2,\qquad \chi_h\ge cR.          \tag{5}
$$
第二式用第一式及立方对称，半数以上的质量位于半径 $C'R$ 的盒中，按[正场削弱 (1)](../lee/transverse.md)和[自由态红外界 (1)](../infrared/scale.md)，有 $2K_h(x)\le G(x)\le C/(1+|x|_\infty)$。末式用上述长平板结果取 $a=1$。临界性还通过长平板的场强比较用到 $M(h)\ge c h^{1/3}$，其依据是临界磁化率发散。一般有序相没有这里的零场点态上界。

由角差均摊 $T\le CR$。若有无界纪录，沿之有 $h\to0$、$L\to\infty$，且 $L\le R\le C L^{3/2}$。取 $n=n(h)$，则
$$
 n/R+\sqrt{n\log(2R)/R}
 \le C_B[1+T^{-1/6}\log(2R)].
$$
因此 (1) 的右侧至少为 $R^{5/2-o(1)}$，由 (5) 有 $K_h(ne_1)\ge R^{-7/2-o(1)}\ge L^{-21/4-o(1)}$，这就验证了 (2) 的两个充分条件。第一项取端点时 (1) 给
$$
 T^{5/6}\le C \exp(C_B T^{-1/6}\log(2R)).
$$
设 $z=T^{1/6}$，则 $z\log(2+z)\le C\log(2R)$。单调反解后，对任意尺度取其之前含自身的最大纪录，得到 (3)。

## 改变两个软带的共同虚角

下面证明 (A) 的充分性。反设有无界纪录，仍用 (5) 对应的 $h$。为简记写 $\chi=\chi_h$，$n=n(h)$。不妨 $0<\epsilon<1/2$。取 $p=2+\epsilon$，固定 $2<p'<p$。对任意 $x$ 满足 $r=|x|_\infty\ge n$，有
$$
                         K_h(x)\le C (1+r)^{-p'}.                    \tag{6}
$$
实际上，令 $B L'\log(2L')=r$，则 $L'\ge L$，解 $h'M(h')=(L')^{-3}$ 得 $h'\le h$。由立方对称、(4) 证明中的轴向比较、横向核随纵场下降及 (A)，
$$
                  K_h(x)\le K_h(re_1)\le K_{h'}(re_1)
                    \le C(L')^{-p}\le C' r^{-p'} .
$$
此处对每个 $r$ 选不同的 $h'$，没有用到谱测度随场的单调性。

具体采用[长平板 (4)–(9)](tail.md)的场带。为明确参数依赖，先取一个大的固定 $D$，对应 $b=b(D),K=K(D)$，再取
$$
 a=\eta\log(2R),\quad N=\lceil32aR\rceil,\quad
 H=e^{K a}\sqrt T/R^2,\quad z=Nb/R,\quad y=z+2\operatorname{arcosh}(H/h).
$$
$\eta>0$ 将取充分小并固定，沿纪录只取 $a\ge1$。由 $\chi\ge cR$ 可增大 $K$ 保证 $H\ge h$。记 $A=T/R^3=h^2\chi$，有
$$
 y\le C_D(a+\log(2R)),\qquad
 h^2e^y\le C e^{C_D a} A/R,\qquad
 h^2e^{y/2}\le C e^{C_D a} A/\sqrt{R\chi}.                              \tag{7}
$$
最后一式是第二式和 $h^2=A/\chi$ 的几何平均。

轴向两个带 $I=[2R,4R]$ 和 $I'=[N-4R,N-2R]$ 分别设角参数 $y/2,-y/2$。两组场都只有强度 $h$ 时，共同平移角参数保持配分函数不变，由 Fourier 展开的总荷守恒即得。按[虚角放大 (2)](amplify.md)及长平板 (9)，这两带的对数增量除以横向面积后下极限至少为 $cDNA$，$c>0$ 为绝对常数。此时才把场补成齐次场。置
$$
 f(t)=\tfrac12(1-8\operatorname{dist}(t,I)/N)_+
      -\tfrac12(1-8\operatorname{dist}(t,I')/N)_+ .
$$
以 $yf(t)$ 为补场角参数。它支撑在长至多 $2N$ 的区间，振幅不超过 $y/2$，Lipschitz 常数至多 $u=8y/N$。令 $c_j=\sum_{x_1=j}K_h(x)$。由[纯虚偏移单调性](../lee/potential.md)及[开路上界 (1)](../lee/screen.md)，
$$
 DA\le C_0 h^2\left[
 \sum_{|j|\le 2N} c_j\{\cosh(\min(u|j|,y))-1\}
 +e^{y/2}\sum_{|j|>2N}c_j\right].                                    \tag{8}
$$
这里 $C_0$ 与 $D,\eta$ 无关。确实，先把轮廓横向截到辅助平板截面内，固定截面送补场外盒到全格，再送截面到无穷。每个位移的起点数除以横向面积至多 $4N$，固定横向位移的边缘项趋零，由 $\chi<\infty$ 可支配收敛，最后除以 $N$。若 $|j|>2N$，至多一个时间在支撑内，故此时只有半角。原纪录截面的边一直是自由侧壁，辅助平板只用来读压强。

## 三段估计

先看 $|j|>2N$。沿反设的纪录，$n/N\to0$，所以 (6) 可用。以 $d=(\chi R^2)^{1/(5-p')}$ 分开 $|x|_\infty\le d$ 及其余项，内侧按 (6) 求和，外侧用 (5) 的二阶矩，得到
$$
 \sum_{|j|>2N}c_j\le C(d^{3-p'}+\chi R^2/d^2)
     \le C(\chi R^2)^\gamma,\qquad
 \gamma=\frac{3-p'}{5-p'}<\frac13 .
$$
即使 $d<2N$，内侧为空，也可如此估计。按 (7) 且 $\chi\ge cR$，这一项在 (8) 右侧除以 $A$ 后至多为
$$
      C e^{C_D a} R^{2\gamma-1/2}\chi^{\gamma-1/2}
      \le C e^{C_D a} R^{3\gamma-1}.                                 \tag{9}
$$

其次，对 $n\le j\le 2N$，在横向二维平面按 (6) 求和得 $c_j\le C j^{2-p'}$，因为 $p'>2$。这段连同负半轴给 (8) 右侧除以 $A$ 后的贡献至多为
$$
              C e^{C_D a}R^{-1} N^{3-p'}.                             \tag{10}
$$

最后对 $|j|<n$，不能使用 (6)。在平面谱中区分 $E\ge 2u$ 和 $E<2u$。前者将第一和延至全轴，并用 $\cosh(u j)-1$，按[几何级数计算](tail.md)每个几何分量的均值至多为绝对常数，因固定 $\eta$ 后 $u=O_{D,\eta}(1/R)$。故右侧贡献至多为 $C_1 A$，$C_1$ 与 $D,\eta$ 无关。对后者，写 $c_j^{<}$ 为仅保留 $E<2u$ 的行和。逐个比较几何分量有
$$
 \sum_{|j|<n} c_j^{<}
 \le 2 e^{2un}\sum_{j=n}^{2n}c_j
 \le C e^{2un} n^{3-p'} .
$$
这里将非负半轴的每个 $j$ 移到 $j+n$。因 $un\le C_{D,\eta,B}\log(2R)/T^{1/3}+O_{D,\eta}(1/R)$，有 $e^{2un}=R^{o(1)}$。按 (7)，这部分除以 $A$ 后至多为
$$
              C e^{C_D a}R^{-1+o(1)} N^{3-p'}.                        \tag{11}
$$

先固定 $D>2C_1$，再定 $\eta$ 使 $C_D\eta<\frac12\min(1-3\gamma,p'-2)$。因 $N=O(R\log R)$，(9)–(11) 同时趋零，与 (8) 矛盾。这证明了 (A) 的充分性，允许纪录以任意慢的速度发散。

由[化学势等价定理](../lee/potential.md)，若能证明 (A)，则 $g_{\beta_\chi}(\mu)\le C|\mu|^3$ 于零附近。在 $E_q(R)\ge\mu q-|B_R|g_{\beta_\chi}(\mu)$ 取 $\mu$ 与 $q$ 同号且大小为充分小的常数乘 $\sqrt{|q|/|B_R|}$，即得 $E_q(R)\ge c |q|^{3/2}/\sqrt{|B_R|}$ 对 $1\le|q|\le|B_R|$ 成立。先固定 $q>0$ 取 $R\to\infty$ 的下极限，再送 $q\to\infty$ 就有题设增益。上述推导未从 $\beta_\chi$ 确定该格点的真实衰减率，因而尚不能无条件作此结论。
