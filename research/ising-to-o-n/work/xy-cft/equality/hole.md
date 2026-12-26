# 向内打孔时不增加列算子费用

**条件推导，待复核。** 使用[内缩一致性](uniform.md)、[原格支撑](../modular/contig.md#原格支撑投影)及[打孔的两种支撑](../intersect/skeleton.md#一份向量的两种支撑)。在相同的物理格距超滤上，取固定有限个坐标矩形的剖分 $I$，内部不交。$Z$ 有界且与 $I$ 正距。假设带权压强有界，并有
$$
             \lim_{\mathscr U} I_\Omega(I:Z)<\infty .                 \tag{1}
$$
阶梯情形可用[逐格比较](../intersect/arc.md)。沿用 $H(h)$ 表各矩形四边内缩 $h>0$ 后的并，写
$$
          F_h=I\setminus H(h),\qquad R=(I\cup Z)^c .
$$
此处 $R$ 仅为区域名。

## 结论

取 $v$ 是 $I$ 和 $I^c$ 两边的原格有界算子列各自在真空上生成的复闭空间的交中任一向量。可取[支撑投影的像](../intersect/skeleton.md#一份向量的两种支撑) $q_I[X]\Omega$，其中 $X$ 支在 $I$。对任意 $\epsilon>0$，存在与 $h$ 无关的 $M_\epsilon$，使所有固定 $h>0$ 都有列 $C_h$ 满足
$$
       \operatorname{supp}C_h\subset F_h\cup R,\quad
             \sup_a\|C_{h,a}\|\le M_\epsilon,\quad
                   \|v-[C_h]\Omega\|\le\epsilon .                    \tag{2}
$$
$a$ 记格距。$M_\epsilon$ 可依赖所取的 $v,I,Z$ 及剖分。

因此可在超滤下选取趋零的一列宽度，保留同一误差和费用。具体地，对 $h=1/n$ 取 (2) 的列，误差略放大。在逐格代表中取同时满足前 $n$ 个误差要求的最大可用 $n$，另以格距倒数截断，便有沿超滤趋于无穷的 $n(a)$。这不是任意预先指定的内缩速度。

## 统一的支配量

由 $v\in\mathcal E(I)$ 且 $q_I v=v$，有 $I$ 上的收缩列乘一个有限常数 $L$，使 $q_I[X]\Omega$ 任意接近 $v$。故只需对这样的投影像证明 (2)，下文仍记它为 $v$，并缩放至 $L=1$。由[原格支撑投影](../modular/contig.md#原格支撑投影)，对每个 $\eta>0$ 可取 $I$ 上收缩列 $A$ 以及 $I^c$ 上有界列 $B$，使
$$
                    \|[A]\Omega-v\|,\ \|[B]\Omega-v\|\le\eta .
$$
第二个算子可有依赖 $\eta$ 的大范数。两者在确定 $h$ 前选择。

记 $H=H(h)$，$T$ 为 $H Z$ 的任意正收缩列。下列态的格距依赖略去，$\lambda$ 是 $v$ 的代表在 $H Z$ 上的约化，$\omega$ 表真空各相应边缘。由 (1) 和[二元信息支配](../intersect/raw.md#乘积表示中的正规性)，对任意 $\gamma>0$ 有 $K_\gamma$ 使
$$
 \begin{aligned}
    \lim_{\mathscr U}\lambda(T)
      &\le 2\eta+\gamma+
         K_\gamma\lim_{\mathscr U}
                  (\omega_I\otimes\omega_Z)(A^*T A),\\
    \lim_{\mathscr U}(\omega_I\otimes\omega_Z)(A^*T A)
      &\le 2\eta(2+\eta)+
                    \|B\|_\infty^2 \lim_{\mathscr U}
                               (\omega_H\otimes\omega_Z)(T).
 \end{aligned}
$$
第二行先在 $Z$ 上取真空切片，再将 $[A]\Omega$ 换成 $[B]\Omega$。所余切片与 $B$ 严格交换。按[内缩的一致反向式 (2)](uniform.md#一份共同的乘积态)，最后一项的真空乘积读数至多为
$$
                     C_\tau\lim_{\mathscr U}\omega_{H Z}(T)+\tau
$$
对一切 $\tau>0$ 成立。先取 $\gamma$ 小，再按 $K_\gamma$ 取 $\eta$，最后按 $\|B\|_\infty$ 取 $\tau$，使误差和至多为 $\epsilon^2$。因上述选择都与 $h$ 无关，取
$M_\epsilon^2=1+K_\gamma \|B\|_\infty^2 C_\tau$
便有
$$
      \sup_{h>0}\lim_{\mathscr U}
           \operatorname{Tr}(\lambda-M_\epsilon^2\omega_{H Z})_+
                                                        \le\epsilon^2 .
$$
用[带代价纯化](../modular/paid.md#带代价的边缘与纯化)，$HZ$ 的全部补部正是 $F_h\cup R$，得 (2)。

## 留在边上的问题

取 $Z=V\setminus I^d$，其中 $V$ 为固定大盒，$I^d$ 为 $I$ 向外扩大距离 $d$ 的区域。只要 (1) 成立，(2) 就可将内侧打孔精确到趋零的宽度，而外套仍是 $I^d\setminus I$。若 $Z$ 只是远处另一片测试所在的窗，甚至可把 $I$ 的无关外边从 $F_h$ 中去掉。具体地，给每个矩形只在遇到其它矩形的边内缩，仍有固定 $h$ 下的正距分片，逐次使用同一证明即可。例如两个矩形拼成的直角形，在一条整边相接时只须留下该边的一条窄带。

这里的常数不要求在 $d\downarrow0$ 时有界。内带与外套可以接触，不能把 (2) 的整份算子按两处独立测试来估计。
