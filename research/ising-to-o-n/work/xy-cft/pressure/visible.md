# 单份同角柱内的慢函数与三种观测

本页在[中段角响应](amplitude.md)的同一标准柱上工作。两端实际角均固定为零，不另取二值标记。假设三维 $\beta_\chi$ 自由 XY 有非零全格距磁极限，且有标准柱曲率纪录 $T=T_R\to\infty$。令 $D$ 为位于左端与中面之间的一段完整横截面柱段，长度及到左端的距离均至少 $cR$。写 $F,G$ 为两端角得分，$\mathcal D$ 为逐点转动能量。以下为研究推导，待复核。

## 单侧真记录的角信息

给定 $D$ 中的全体自旋，记 $F_D=\mathbb E[F\mid D]$。则
$$
        \mathbb E e^{s F_D}\le e^{C T s^2},\qquad s\in\mathbb R .   \tag{1}
$$
$G_D$ 同样成立。这里可将 $D$ 扩到距相应端至少 $cR$ 的全部记录。

确实令 $n\asymp R$ 为左端到 $D$ 最近一层的格步数。给定那一层 $\omega$，从左端到 $\omega$ 的配分核记作 $P(a,\omega)$，$a$ 是左端共同角。由 Markov 性，$F_D=\partial_a\log P(0,\omega)$。按[任意角的负对数二阶差](../winding/angle.md#与固定端曲率比较)，有
$$
       P(s,\omega)/P(0,\omega)
            \ge \exp(s F_D-t_n^*s^2/2),
$$
$t_n^*$ 是同截面长度 $n$ 的完全对齐相对角曲率。对 $\omega$ 积分，左侧为整柱的两端相对角配分比，至多一。按[分片及标准柱比较](strength.md#同一批较短柱)，$t_n^*\le C T$，即得 (1)。在零点比较二阶项还给
$$
              \mathbb E F_D^2\le t_n^*-T .
$$
同样比较其余每一层，可以把中面到任一较短距离的全部预测增量按真实鞅正交求和。

## 三个不相容的代价

有仅依赖 $D$ 真角的预定光滑函数 $g$，均值为零，
$$
          \|g\|_2\le1,\qquad  \mathcal D(g)\le C/R^2,\qquad
          \mathbb E[Fg]=\sqrt T,\qquad
          \mathbb E[Gg]\ge0 .                                      \tag{2}
$$
取[活动切口平均 (4)](amplitude.md#二完整真角的低能见证)即可。为见最后一项，写 $H=T^{-1/2}\mathbb E[G\mid J]$，$J$ 为中面。任何所用切口 $U$ 在 $J$ 左侧，故
$$
          \mathbb E[G\mid U]=\sqrt T\,\mathbb E[H\mid U].
$$
与相应切口预测配对，贡献为 $\sqrt T\,\mathbb E|\mathbb E[H\mid U]|^2$。甚至由 $\mathbb E[Fg]=\sqrt T$ 及 (1) 有 $\|g\|_2\ge c_1$，因而 $\mathbb E[Gg]\ge c_1^2\sqrt T$。下述结论均可把 $g$ 换成一个一致有界的光滑函数，只须把 (2) 第三项改为至少 $\sqrt T/2$。具体地把 $H$ 作固定大奇截断，在 (1) 内用 Cauchy 及[中面四阶矩](orbit.md#结论)，截断误差可任意小；总角响应也可保持至少 $\sqrt T/2$。

考虑三类对 $D$ 的读数。记 $\delta>0$ 为[一臂增益](../charge/soft.md)中的指数。

* 令 $Y$ 为 $D$ 上完整逐点高斯报告，信号振幅 $\sqrt{t/X_R}$。允许 $0\le t\le T^\gamma$，其中 $0<\gamma<(1-2\Delta/3)\delta$。由[局部匹配的旋转信息 (2)](../charge/local.md#固定端的增长精度)，
$$
         \|\mathbb E[F+G\mid Y]\|_2^2=o(T).
$$
  因为给定 $D$ 后报告通道独立于其余自旋，$F_D+G_D$ 对 $Y$ 的预测相同。故 $g$ 与任何报告函数的均方距离都有正下界。确实
$$
   \sqrt T\le\mathbb E[(F_D+G_D)g]
      \le C\sqrt T\,\|g-\mathbb E[g\mid Y]\|_2+o(\sqrt T).
$$
  特别地，$\mathbb E\operatorname{Var}(g\mid Y)\ge c_2$，且在后验角扩散能量下 $\mathbb E\mathcal D_Y(g)\le C/R^2$。这里不要求报告与 $D$ 之间有任何缓冲。
* 取任意一条固定内轴，只给 $D$ 上对应分量的平方。选择每份格表时轴可变，在表内统一。给定这种振幅的函数 $p$，若 $\mathcal D(p)\le c_3 T^\delta/X_R$，$c_3$ 充分小，则由[振幅输运 (2)](amplitude.md#一振幅输运的二次代价)，$|\mathbb E[Fp]|\le\sqrt T/4$。端轴与给定轴重合时，反射使配对直接为零。由 (1)、(2)，
$$
                 \|g-p\|_2\ge c_4 .                                \tag{3}
$$
  即使 $p$ 没有预先给定上确界也成立。若 $D$ 限成一对相邻中段层，同一推导用某一对切口的能量 $C/R$，振幅门槛变为 $c_3 R T^\delta/X_R$。
* 最后允许直接读 $D$ 的复杂真角函数，但限制[逐点动力学](dynamic.md)的谱。设 $\mathcal L_D$ 是 $D$ 边缘的角扩散非负生成元，即转动形式对应的算子。按上两项，
$$
 \begin{aligned}
  \left\|\mathbf1_{\{\mathcal L_D\le C_0/R^2\}}
                     (F_D+G_D)\right\|_2 &\ge c_5\sqrt T,\\
  \left\|\mathbf1_{\{\mathcal L^{\rm amp}_D\le s\}}
        \mathbb E[F_D+G_D\mid \text{振幅}]\right\|_2^2
            &\le C s X_R T^{1-\delta}.
 \end{aligned}                                                       \tag{4}
$$
  $C_0$ 充分大，$\mathcal L^{\rm amp}_D$ 是将同一能量限制到振幅函数后在其边缘空间的非负生成元。第一行把 (2) 的 $g$ 截到所列低谱，二阶误差至多 $C/\sqrt{C_0}$，由 (1) 吸收。第二行对该低谱内任一单位向量用 (2) 所引输运式并取上确界。两个谱投影作用的空间不同。这里没有断言投向全部振幅以后能量仍然不增。

这些都是无界曲率的必要后果。在普通固定端柱上，仅需将共同角得分的 $R^{-2}$ 低谱部分在真实磁报告或同阶能量振幅空间中作定性逼近，即可得到反证。这项逼近未在 XY 证明。
