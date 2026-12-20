# 从单频响应扩大纪录可控制的正场范围

三维最近邻 XY 取 $\beta=\beta_\chi$。以 $T=\mathcal T_R=\max_{j\le R}\mathcal T_j$ 表示纪录，原柱横截面 $[-4R,4R]^2\cap\mathbb Z^2$，长 $2R+2$，两端角固定为 $0,\varphi$，侧面自由。另在全格齐次纵场 $h>0$ 下先取自由穷竭极限，写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\qquad M=\langle\cos\theta_0\rangle_h,
 \qquad \chi=\sum_x K_h(x)=M/h,
$$
$$
 A=hM,\qquad L=A^{-1/3},\qquad r=R/L,\qquad
 \xi^2=\frac1{2\chi}\sum_x x_1^2 K_h(x),\qquad
 V_h(t)=h^2\sum_x K_h(x)(1-\cos(t x_1)).
$$
此处 $L$ 是由场确定的长度。

## 同一个场上的下界

对充分大的纪录半径、充分小的正场以及任意整数 $n\ge1$，有
$$
 \boxed{\quad K_h(ne_1)\ge \frac c{R^2}\min\!\left\{
   e^{-C n/R},\quad
   \left(\frac{RT^3}{r^{12}}\right)^{1/2}
             \exp\!\left[-C\sqrt{r/T}\;n/L\right]\right\}.\quad}       \tag{1}
$$
常数只依赖模型。若 $r\le T^{1/3}$，可只取第一项。特别地，固定 $B>0$ 和 $0<\nu<1/9$，有 $c_0=c_0(B,\nu)>0$ 使
$$
 \begin{split}
   r\le\min(c_0 T,R^\nu),\qquad 1\le n\le \lceil B L\log(2L)\rceil
   \quad\Longrightarrow\quad
   K_h(ne_1)\ge c R^{-2}e^{-C n/R}.                                   \tag{2}
 \end{split}
$$
当 $T\le R^\nu$ 且纪录增长时，(2) 将[强带估计](guard.md)中单靠场值可保证的 $R/L\lesssim T^{1/3}$ 扩大到 $R/L\le c_0T$，即 $hM$ 的范围增大了常数乘 $T^2$ 倍。代价是只在给定的距离范围使用 (2)。较短的长度也可应用它，不要求同时给出其他场上的核上界。

## 证明

由[强带估计 (1)–(2)](guard.md)，若 $A\le T/R^3$ 或 $V_h(1/R)\le\epsilon T/R^3$，均有第一项下界。以下只处理
$$
                   r>T^{1/3},\qquad V_h(1/R)>\epsilon T/R^3.            \tag{3}
$$
正场的二阶矩长度可用更小的原题自由截面控制。令 $j=\lfloor LT^{1/3}\rfloor\le R$，由[全尺度临界下界](../lee/series.md)，取 $h$ 充分小时 $j\ge16$。记 $P(h)$ 为相对于零场的单位体积增压，$g$ 为零场化学势压强。由[相对熵比较 (1)](entropy.md)与[主文 (7)](proof.md)，
$$
 \frac{2}{27}\frac{A\xi^2}{j^2}
    \le g(1/j)+A-P(h)
    \le C\mathcal T_j/j^3+A\le C A .
$$
因此
$$
             \xi\le C LT^{1/3}.                                       \tag{4}
$$
另由临界点自由磁化率发散及[横向核削弱 (2)](../lee/transverse.md)，$M\ge c h^{1/3}$。故 $M^4\ge cA$，给出
$$
                       \chi=M^2/A\ge c L^{3/2}.                       \tag{5}
$$
这里明确用了临界输入。比较式 (4) 只控制二阶矩，不控制谱底。

现在按[平面谱表示](../lee/goldstone.md)取概率 $\pi_h$ 使
$$
 \chi^{-1}\sum_{x_1=k}K_h(x)=
 \int \frac{1-e^{-E}}{1+e^{-E}}e^{-E|k|}\,d\pi_h(E).
$$
每个几何分布的半二阶矩为 $e^{-E}/(1-e^{-E})^2\le E^{-2}$，$E=\infty$ 时取零。故 $E>u$ 的部分对 $V_h(1/R)/A$ 的贡献至多 $(Ru)^{-2}$。选
$$
                      u=\sqrt{2/\epsilon}\,L^{-1}\sqrt{r/T}.
$$
则 $(Ru)^{-2}=\epsilon T/(2r^3)$，为 (3) 中下界除以 $A$ 的一半。由于 $1-\cos\le2$，另一部分必有
$$
 \pi_h\{E\le u\}\ge\frac{\epsilon T}{4r^3},\qquad
 S_n:=\sum_{x_1\ge n}K_h(x)
   =\chi\int\frac{e^{-En}}{1+e^{-E}}\,d\pi_h(E)
   \ge c\chi \frac{T}{r^3}e^{-un}.                                    \tag{6}
$$
这一选择同时保留了谱质量和衰减速度。

由[单点比较 (4)](site.md)，$K_h(ne_1)\ge c S_n^{5/2}/(\chi\xi^2)^{3/2}$。这是因为 $x_1\ge n$ 时核不超过轴上读数，而由立方对称和二阶矩，半径 $C(\chi\xi^2/S_n)^{1/2}$ 的球至少保留 $S_n/2$。合并 (4)–(6)，
$$
 R^2K_h(ne_1)
  \ge c\frac{R^2\chi}{L^3 T}\left(\frac{T}{r^3}\right)^{5/2}e^{-5un/2}
  \ge c\left(\frac{R T^3}{r^{12}}\right)^{1/2}e^{-5un/2}.
$$
这就得到 (1)。证明 (2) 时只需看 (3)，其中 $r\ge c>0$，故 $L\le CR$。取 $c_0\le1$，则 $RT^3/r^{12}\ge R/r^9\ge R^{1-9\nu}$。再将 $c_0$ 取得足够小，使 $C\sqrt{r/T}\,n/L\le (1-9\nu)\log R/4$，(1) 第二项至少为 $1$。以上阈值与常数均可在指定 $B,\nu$ 后统一选取。

## 对刚度的定量推论

若对某个 $B,c_1>0$、$0<\alpha\le1$ 及所有充分小的正场有
$$
       L^2 K_h(\lceil BL\log(2L)\rceil e_1)
                    \le C\exp[-c_1(\log(2L))^\alpha],
$$
则
$$
      \boxed{\quad\mathcal T_R\le C'(\log(2R))^{1-\alpha}.\quad}        \tag{7}
$$
在[强带估计 (11) 后的推论](guard.md)中相同输入给出指数 $3(1-\alpha)$。

事实上固定 $\nu=1/20$，在每个大纪录取 $r=\min(c_0T,\log(2R))$，由 $hM=(r/R)^3$ 选场。正场磁化连续非减，这样选出的场随 $R\to\infty$ 趋零。由 (2)，
$$
 c_1(\log(2L))^\alpha\le C+2\log r+C_B\log(2L)/r .
$$
由于 $c\le r\le\log(2R)$，有 $\log(2L)\sim\log R$，且 $\log r=o((\log R)^\alpha)$。故 $r\le C(\log(2R))^{1-\alpha}$，充分大时只能是 $r=c_0 T$。对历次纪录取最大值得 (7)。按[主文 (7)](proof.md)，相应地 $g(\mu)\lesssim |\mu|^3(\log(2/|\mu|))^{1-\alpha}$。

$\alpha=1$ 将给出目标上界。本页没有证明所需的单点上界。有序相的长程慢谱并不与 (1) 矛盾。
