# 刚度纪录迫使整段齐次场的低质量谱权增长

取三维最近邻 XY，$\beta=\beta_\chi$。题设自由侧壁、两全固定端的曲率为 $\mathcal T_R$，令 $T=\mathcal T_R=\max_{j\le R}\mathcal T_j$。下文正场量均取齐次场 $h>0$ 沿第一自旋分量、自由盒穷竭的全格极限。采用[自然场值的慢谱](tail.md)的记号
$$
 A=hM(h)=h^2\chi,\qquad \chi=\sum_x K_h(x)=M(h)/h,\qquad
 K_h(x)=\langle Y_0 Y_x\rangle_h,
$$
$$
 \sum_{x_1=j}K_h(x)=\chi\int\frac{1-e^{-E}}{1+e^{-E}}e^{-E|j|}\,d\pi_h(E),
 \qquad \mathcal S_h(v)=\chi\pi_h\{E\le v\}.
$$
$\pi_h$ 是概率测度，$E=\infty$ 时取集中于 $j=0$ 的分量。用 $m$ 表示 $E$ 的本性下确界，$\xi^2=\sum_x x_1^2 K_h(x)/(2\chi)$，并写
$$
 r=R A^{1/3},\qquad h_*=\sqrt{T}/R^2 .
$$
$r$ 在这里是可连续改变的无量纲参数。原来的单个场值为 $r=T^{1/3}$。

## 整段场

对每个固定 $0<\eta<1/2$，所有充分大的纪录 $T$ 和下列区间中的**每一个**齐次场，
$$
 T^\eta\le r\le T^{1-\eta},
$$
有同一组绝对模型常数 $c,C>0$ 给出
$$
 \boxed{\quad
 \mathcal S_h\big(C T^{-\eta/4} A^{1/3}\big)\ge
 \begin{cases}
 c R\exp[-C(\log R)/T^{\eta/4}], & h\le h_*,\\[2mm]
 \displaystyle c\,\frac{R}{r}\frac{\sqrt{T/r}}{\log(2R)}, & h>h_* .
 \end{cases}\quad}                                                     \tag{1}
$$
仅要求纪录的起始阈值可依赖 $\eta$。特别地，若有无界纪录，则对每个固定 $\epsilon>0$，沿所有充分大的此类纪录同时有
$$
 \mathcal S_h\big(C T^{-\eta/4} A^{1/3}\big)
 \ge A^{-(1-\epsilon)/3}
 \qquad(T^\eta\le R A^{1/3}\le T^{1-\eta}).                            \tag{2}
$$
这不预设 $Q=hM\xi^3$ 有界，也没有使用零场二点函数的额外幂律。在大场支，(1) 给出的量除以 $A^{-1/3}$ 还趋于无穷。

下面的两步有不同用途。在小场下利用可变长度平板，依据**实际场值**调整快慢谱的分割位置。在大场下，一次单频率读数只能直接迫使位移二阶矩较大。为从二阶矩得到低质量谱权，还要防止极少的谱堆在远小于 $1/\xi$ 的质量处。这里保留带场整层行和中的 $\chi$，从而得到不含零场衰减指数的界。

## 小场下移动质量窗

先取任意 $0<h\le h_*$ 和 $a\ge1$。记 $L=1+\log(h_*/h)$，则
$$
 \boxed{\quad
 \mathcal S_h\left(\frac C R(1+L/a)\sqrt{1+r^3/T}\right)
 \ge cR e^{-Ca}.
 \quad}                                                               \tag{3}
$$
为核对场强的量词，采用[长平板的证明 (4)–(10)](tail.md)。其中 (4)–(9) 只涉及真实转移算子、压强及软带强度 $H=e^{Ka}h_*$，完全不涉及待测的场。固定其中的压强倍数 $D\ge1$ 及相应的 $b,K$，取 $N=\lceil32aR\rceil$ 和 $z=Nb/R$。在 (9) 以后改取当前任意 $h\le h_*$，令 $y=z+2\operatorname{arcosh}(H/h)$。由于 $H\ge h$，同一[虚角放大 (2)](amplify.md)和全格补场给出
$$
 \frac{cT}{R^3}\le
 h^2\sum_x K_h(x)[\cosh(y\min(1,4|x_1|/N))-1],
 \qquad h^2e^y\le C e^{Ca} T/R^4 .
$$
每次均先固定 $R,a,h$，对辅助平板送横向宽度至无穷，补场时对固定截断先取全格极限，顺序同所引证明。置 $u=4y/N\le C(1+L/a)/R$。对 $E\ge2u$，双侧几何级数给出
$$
 \mathbb E_E[\cosh(u j)-1]\le C u^2/E^2.
$$
$u\le1$ 时见[快谱的几何求和](tail.md)。$u>1$ 时同一求和式的分母 $(1-e^{-E+u})(1-e^{-E-u})$ 有正常数下界，分子至多 $C e^{-E/2}\le C'/E^2$，结论仍成立。

取 $v=C_0 u\sqrt{1+r^3/T}$。质量大于 $v$ 的贡献至多
$$
 C h^2\chi u^2/v^2\le C C_0^{-2} T/R^3 .
$$
取固定大 $C_0$ 吸收，剩下的至多 $h^2e^y\mathcal S_h(v)$，即得 (3)。在 (1) 的场区间内 $h\ge A\ge R^{-3}$，且 $T\le CR$ 由虚角均摊得到，因而 $L\le C\log(2R)$。选择
$$
 a=\max\{1,(\log R)/T^{\eta/4}\}.
$$
由 $\sqrt{1+r^3/T}/r\le 1/r+\sqrt{r/T}\le 2T^{-\eta/2}$，(3) 给出 (1) 首支。

## 大场下保留整层行和

记 $\lambda(E)=e^{-E}/(1-e^{-E})^2$，$\lambda(\infty)=0$。它是对应双侧几何律的半二阶矩，故 $\int\lambda\,d\pi_h=\xi^2$，且 $\lambda(E)\le E^{-2}$。由[单频率下界 (1)](frequency.md)，当 $h\ge h_*$ 时
$$
 \frac{cT}{R^3}\le V_h(1/R)
 =h^2\sum_x K_h(x)(1-\cos(x_1/R))\le A\xi^2/R^2 .
$$
在给定的场区间内取 $v=C T^{-\eta/4} A^{1/3}$，则
$$
 v^{-2}/\xi^2\le C' T^{\eta/2}\,r/T\le C'T^{-\eta/2}.
$$
所以质量大于 $v$ 的部分只承担 $o(1)$ 比例的二阶矩。对充分大的 $T$，有
$$
 \mathcal S_h(v)\ge \tfrac12\chi m^2\xi^2 .                            \tag{4}
$$
[整段历史 (2)](../lee/history.md)和[吸收下界](absorption.md)给
$$
 \frac{\chi}{1+\xi}\le C(1+\chi m)^2
  \left(1+\sum_{j=1}^{\lceil 1/m\rceil}G(j e_1)\right)
 \le C(\chi m)^2\log(2R).
$$
在此 $G$ 是临界零场全格自由点积。末步用 $G(j e_1)\le C/j$、$\chi m\ge c$ 和 $\chi\le h^{-1}\le R^3$。$h\to0$ 在当前区间一致成立，因为 $A\le C R^{-3\eta}$，且 $h\mapsto A$ 连续严格递增。由临界磁化率发散及 $K_h\le1$ 有 $\xi\to\infty$。代入 (4) 得
$$
 \mathcal S_h(v)\ge c\,\xi/\log(2R)
 \ge \frac{c}{\log(2R)}\sqrt{\frac{T}{R A}}
 =\frac{cR}{r\log(2R)}\sqrt{T/r}.
$$
此处若只用 $m\xi$ 的粗下界而提前去掉 $\chi$，就会损失幂次。

最后，临界[磁化下界 (2)](../lee/transverse.md)给 $A\ge c h^{4/3}$。当 $h\ge h_*$，
$$
 r\ge c R h_*^{4/9}=c R^{1/9}T^{2/9}.
$$
因此 $T\ge cR^{1/9}$，$\sqrt{T/r}\ge T^{\eta/2}$ 吸收对数。小场支用 $A^{-1/3}=R/r\le R$ 且 $T\to\infty$ 即得 (2)。临界性用在带场整层估计中的零场红外界、磁化下界和磁化率发散上。一般有序相不能套用这组输入。

## 场区间上的含义

以 $u=\log(1/A(h))$ 参数化，给定 $0<\epsilon<1$ 和 $\delta>0$，称满足
$$
 \mathcal S_h(\delta A(h)^{1/3})\ge A(h)^{-(1-\epsilon)/3}
$$
的 $u$ 所成集合为 $\mathcal E$。若纪录无界，则由 (2)，在区间 $[3\log(R/T),3\log R]$ 中，$\mathcal E$ 至少包含去掉左右各 $3\eta\log T$ 后的整个闭区间。对每个固定 $\eta>0$ 都成立，故其相对长度趋于一。也可用 $\log(1/h)$ 度量相对长度，因为 $1\le d\log A/d\log h\le2$，见[纵向与横向响应 (1)](../lee/partner.md)。

该结论说的是同一纪录下不同齐次场各自的谱测度，没有假定谱投影随场单调。尚未证明临界点不允许这样的长区间，故全尺度扭角上界仍未闭合。
