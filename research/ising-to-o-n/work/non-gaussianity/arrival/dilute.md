# 直接边的格条件余量与淬火的二阶抵消

**研究推导，待复核。** 在三、四分量的[磁极点](polemode.md)上，两个互补色块的磁平方趋于独立。小的铁磁增边允许同时给两个端点的振幅施加负的二次势。单看混合后的二次项，似乎能让两个磁平方正相关。下文计算逐图使用格条件时必须扣除的均值变化，说明这一检验的限制。

## 一条真边

取有限零场铁磁单位球面图，按正交和 $\mathbb R^N=A\oplus B$ 分色，$d=\dim A\le2,\ e=\dim B\le2$，两者都非零。写 $a_i=|s_{i,A}|^2,\ q_i=a_i-d/N$。设 $i\ne j$，原图可以已经有边，新增非负强度 $t$。任取
$$
            0\le\gamma<\gamma_*=\frac12\left(\frac1d+\frac1e\right).
$$
有只依赖于 $\gamma,d,e$ 的 $t_0>0$，使 $0\le t\le t_0$ 时乘权
$$
         L_{ij}(t)=\exp\{t\,w_{ij}-\gamma t^2 q_iq_j\},\qquad
                      w_{ij}=s_i\cdot s_j                            \tag{1}
$$
后，振幅表仍有 FKG 格条件。可以给任意多对不同点同时各乘一份。故取任意非负格点权 $F$、$M=\sum F_i s_i$，有
$$
                \operatorname{Cov}(|M_A|^2,|M_B|^2)\le0
$$
在每张如此加权的图上成立。

给定振幅，两个角图相互独立。第一块半径 $r_i=\sqrt{a_i}$，角向单位向量记为 $\omega_i$。同[两个相反的开关](../cascade/switch.md#两个相反方向的开关)，两角图的非负边读数的均值与相互协方差用 Griffiths 或圆周 Ginibre，磁平方的两个条件均值随 $a$ 分别不减和不增。具体在第一角图记 $m=\langle\omega_i\cdot\omega_j\rangle$，对数配分的 $a_i,a_j$ 混合偏导满足
$$
      \partial_{a_i}\partial_{a_j}\log Z_A
         \ \ge\ \frac{t m}{4r_i r_j}
                 +\frac{t^2}4\operatorname{Var}(\omega_i\cdot\omega_j).
$$
这里只取新边的直接混偏导及同一新边两次一阶导数的协方差。其余各项非负。以 $u=t r_i r_j$，删到只余这条边即有 $m\ge u/d-O(u^3)$。且 $\langle(\omega_i\cdot\omega_j)^2\rangle\ge1/d$，圆周时用二倍角余弦均值非负。若 $m\ge 2u/d$，第一项已够。否则第二项至少为 $t^2/(4d)-O(t^4)$。总得 $t^2/(2d)-O(t^4)$ 下界。另一块的两个偏导同时反号，得到 $t^2/(2e)-O(t^4)$。各点 Beta 密度无混偏导，故仍可扣 $\gamma t^2$。最优统一二阶系数不能超过 $\gamma_*$，取无原边的两点即可。

## 逐图的二阶式

记 $U=|M_A|^2,\ V=|M_B|^2,\ T=U+V$，$C$ 是原图上 $U,V$ 的协方差，$C_{ij}(t)$ 为乘 (1) 归一后的协方差，用 $\mathbb E$ 表原图。令 $Z_{ij}(t)=\mathbb E L_{ij}(t)$。给定非负权 $H_i$，置
$$
              B(t)=\sum_{i<j} H_i H_j Z_{ij}(t)[C_{ij}(t)-C].
$$
则有精确二阶式
$$
 \begin{aligned}
      [t^2]B(t)
       &=\operatorname{Cov}\left((U-\mathbb EU)(V-\mathbb EV),\,
           \sum_{i<j} H_iH_j\left(\tfrac12 w_{ij}^2-\gamma q_iq_j\right)\right)
             -\mathcal R,\\
     \mathcal R&=\frac{de}{N^2}\sum_{i<j} H_iH_j
                               \operatorname{Cov}(T,w_{ij})^2 .
 \end{aligned}                                                       \tag{2}
$$
确实乘回 $Z_{ij}$ 后把两枚磁平方一律按原图定心，须减去
$$
       Z_{ij}^{-1}
        \mathbb E[(U-\mathbb EU)L_{ij}]
        \mathbb E[(V-\mathbb EV)L_{ij}] .
$$
在二次项两侧各取一次。由原图整体旋转对称，$\operatorname{Cov}(U,w_{ij})=(d/N)\operatorname{Cov}(T,w_{ij})$，另一项同理。因此 (2) 中的扣除项不能省去。此处计算的是每个固定图先对 $t$ 求 Taylor 系数，非正协方差本身并不规定系数符号。

## 磁极点上的抵消

现限 $N=3,4$，三维最近邻铁磁的[周期磁化率端点](../../continuity/endpoint.md)，W，沿[可积二荷牛顿平台](../plateau/selector.md)，故 $\alpha=1/\sqrt2$。取[正秩一增边](polemode.md#逼近磁极点)的有限图列为上述原图。按该页的次序，先送热力学体积、格距，再送增边余量 $\delta\downarrow0$。设
$$
          G(f,f)=1,\qquad p_f=G*f,\qquad h=f/p_f,
                \qquad G(x)=1/|x| .
$$
这里 $f\ge0$ 为非零光滑紧支窗。于是 $h$ 也是非负光滑紧支窗，$c_h=\alpha/2$。令 $n=R^3$，取
$$
     F_i=(1+o(1))\frac{\sqrt{2\delta}\,f(i/R)}{n\sqrt{g_R}},
            \qquad H_i=\frac{\delta h(i/R)}{c_h n b_R}.
$$
设 $\zeta=\lim b_R/g_R\in[0,\sqrt2]$，可先取子列。上界见[单侧荷源 (2)](../../phase-diagram/charge.md)，用两枚单点源的二次系数不等式。

此时
$$
       \boxed{\quad
          \limsup [t^2] B(t)
             \le 2de\left(\frac{N-1}N+\frac{2\gamma de}{N^2}
                                   -\frac1{(\alpha\zeta)^2}\right)<0 .
                 \quad}                                            \tag{3}
$$
当 $\zeta=0$ 时右侧取 $-\infty$。具体地，$\sum H_i^2\to0$ 因 $n b_R^2\to\infty$。在 (2) 第一项的第二个读数中加回对角，不计确定常数，得到
$$
     \frac14 \operatorname{tr}\left(
                  \sum_i H_i (s_i s_i^{\mathsf T}-I/N)\right)^2
                        -\frac\gamma2 \left(\sum_i H_i q_i\right)^2 .
$$
这里 $\operatorname{tr}$ 作用于矩阵的平方。极限中 $U,V$ 为独立的 $\chi^2_d,\chi^2_e$，上述读数趋于
$$
           \frac{N-1}{4N}(U+V)^2
                       -\frac{\gamma}{2N^2}(eU-dV)^2 ,
$$
皆有各固定阶矩收敛。与两份中心化磁平方之积配对，只留下 $UV$ 项的系数乘 $4de$。

另一方面，因 $w_{ii}=1$，有
$$
        \operatorname{Var}T
           =2\sum_{i<j} F_iF_j\operatorname{Cov}(T,w_{ij}),
             \qquad
        \mathcal R\ \ge\ \frac{de}{2N^2}
                  \frac{(\operatorname{Var}T)^2}{(\sum_i F_i^2/H_i)^2}.
$$
后一式是 Cauchy，约定共同零点的商为零。代入 $\operatorname{Var}T\to 2N$ 及
$$
                 \sum_i F_i^2/H_i
                    =(1+o(1))\,\alpha b_R/g_R
$$
即得 (3)。在 $\gamma=\gamma_*$ 的形式边界，正项至多 $2de$，恰是扣除项下界在 $\alpha\zeta=1$ 时的值。

## 稀疏抽样的另一项限制

若独立以概率 $p$ 选中每对点，入选者用 $t_{ij}=\lambda\sqrt{H_i H_j/p}$，则二次系数的均值正是 $\lambda^2 H_i H_j$。但在 $f$ 有正底的一座小盒上，有
$$
        \frac{p\,t_{ij}}{F_i F_j}\ \asymp\
                      \lambda n\sqrt p\,g_R/b_R .
$$
因此固定 $\lambda>0$ 若想让平均新增的磁耦合在此远小于 $F_i F_j$，就须 $n^2p\to0$，整个窗内以趋一概率连一条新边也没有。在逐边二阶式之外，这种预算亦不足以把未归一的均值当成一张典型扰动图。
