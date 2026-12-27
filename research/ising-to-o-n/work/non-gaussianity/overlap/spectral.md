# 首达反对称量恰好检出混合质量

**研究推导，待复核。** 用[首达报告选真点](needle.md)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点、该温度周期极限、W 及宽二荷纪录的共同子列。这里不要求 Yukawa 谱总质量无限。只要有两个支撑点，在同一组固定的体窗上，靠近真首达点时就不能把反对称量替换成它在格点重合处的值。

## 判据

用未归一磁单位。$w$ 为开负侧起窗，$f,g$ 为开正侧终窗，都光滑紧支。$w,f$ 非负非零，允许 $g$ 有号。$d\nu$ 为从 $w$ 首次入步到零面的裸前缀，活动点 $i$、$y=i/R$、余表 $q$；$J$ 是面上有界连续紧支函数。对 $j=i+\lfloor R\epsilon\rfloor e_1$ 定义
$$
   D_R(\epsilon)=
      \int J(y)\frac{\left\langle
            (X_iY_j-Y_iX_j) X(g)Y(f)\right\rangle_q}{\sqrt{g_R}}\,
                 d\nu .
$$
$X_i,Y_i$ 为两根实轴，乘 $\sqrt 2$ 及实际半径，$g_R$ 是原图磁轴值。$D_R(0)=0$。所有极限先热力学再格距。

* 若 $G$ 为单一质量，则对每组所述测试，
  $$
             \lim_{\epsilon\downarrow0}\limsup_R |D_R(\epsilon)|=0 .
                                                              \tag{1}
  $$
* 若 $G$ 的质量谱至少有两个支撑点，则存在固定的 $w,f,g$ 及 $J\ge0$ 使
  $$
             \boxed{\qquad
             \liminf_{\epsilon\downarrow0}\liminf_R D_R(\epsilon)>0.
             \qquad}                                          \tag{2}
  $$
  $w$ 可预先固定为任意非负非零的光滑紧支乘积窗，$f$ 也可预先固定。若只用非负端窗，取两份 $g$ 即足以用两式的差检验。

## 两种换端

写 $M_h$ 为 $\mu_{w,h}$ 在首达点 $y$ 的边缘，限制成功，$p_h=G*h$。直接用[一枚真点 (1)、(6)](needle.md#末图的一枚真腿)给出
$$
 \begin{aligned}
 D_R(\epsilon)&=\int J(y)
   \big[p_f(y+\epsilon e_1)\,dM_g(y)
          -p_g(y+\epsilon e_1)\,dM_f(y)\big]+o_R(1).
 \end{aligned}                                                   \tag{3}
$$
固定 $\epsilon>0$ 以后取格距。因各终窗离面有正距离，(3) 右侧在 $\epsilon\downarrow0$ 时可将两份势的宗量改回 $y$，误差对 $R$ 一致。$M_h$ 可以依赖格距。它的总变差由 $|h|$ 的普通桥质量控制，按[六面比较](../../continuity/real-wick.md#反射图和二阶球谐)在面上紧。两端分处异侧，故其总质量趋于 $G(w,h)$。截断首达点的大盒尾代价在先格距后放大盒时为零。以下只用这些性质，不必识别 $M_h$ 的极限密度。

单一质量时，由[整条真桥的连续收敛](../onset/restore.md#结论)，$M_h$ 依测度弱收敛至
$$
                   dM_h(y)\ \longrightarrow\ p_h(y)\,d\pi_w(y).
$$
$\pi_w$ 是从 $w(x)\,dx$ 起步、含死亡的参考布朗运动首入面的位置测度。确实布朗运动触面后即进另一侧，终窗支在另一开侧，故首次触面位置可取极限，再用强 Markov 性积掉终时。代入 (3) 即证 (1)。

## 一枚在面上势为零的磁窗

取 $w(x)=\rho(-x_1)\varphi(x')$，其中 $\rho$ 光滑紧支于 $(0,\infty)$，$\varphi$ 光滑紧支于 $\mathbb R^2$，都非负非零。用[横频的质量表示](../onset/gap.md#硬命中至少收回线性预测)，
$$
   G(z)=\int_{[0,\infty)}\frac{e^{-\sqrt{\lambda}|z|}}{4\pi |z|}
                    \,\mu(d\lambda),\qquad
   s=\sqrt{|\xi|^2+\lambda},\quad dm_\xi=\frac{\mu(d\lambda)}{2s}.
$$
各式在非零横频 $\xi$ 使用。记
$$
       u(s)=\int_0^\infty e^{-s t}\rho(t)\,dt,\qquad
       A(\xi)=\int u\,dm_\xi,\qquad
       B(\xi)=\int u e^{-b s}\,dm_\xi
$$
其中 $b>0$ 固定。在离原点有正距离的有界环带内，这两个函数实光滑，因各阶导数均有来自 $\rho$ 支撑的正深度。选非负偶光滑截断 $\chi$ 紧支在这种环带内且 $\chi|\widehat\varphi|^2$ 不恒为零。先定义横向 Schwartz 窗 $g^0$，
$$
   \widehat g^{\,0}(t,\xi)
      =\chi(\xi)\widehat\varphi(\xi)
          \left[A(\xi)\rho(t-b)-B(\xi)\rho(t)\right].
$$
它实值，法向紧支于开正侧，且 $p_{g^0}$ 在**整张面**上为零。确实其面势的横向 Fourier 变换中两项相消。另一方面，
$$
 G(w,g^0)=
  \int \chi|\widehat\varphi|^2
        \left[A\int u^2 e^{-bs}\,dm_\xi
                     -B\int u^2\,dm_\xi\right]
                                  \frac{d^2\xi}{(2\pi)^2}>0 .         \tag{4}
$$
方括号是 $A^2$ 乘概率 $u\,dm_\xi/A$ 下 $u(s)$ 和 $e^{-bs}$ 的协方差。这两函数同为严格递减，而两种质量给出两个不同的 $s$，故严格为正。这一计算在有界环带内完成，不涉及零频或谱总质量。

## 固定紧截断

设 (4) 为 $a>0$。在 $g^0$ 上作光滑横向大盒截断，得到一族 $g^L$，则 $G(w,g^L)\to a$ 且 $\sup_{y_1=0}|p_{g^L}(y)|\to0$，因为法向有正距离、横向尾在一次范数趋零。可用两项各自的绝对值之和作统一的可积包络。

取面上光滑截断 $0\le\eta\le1$，在充分大的圆盘上为一，使
$$
          \limsup_R\left|\int(1-\eta)\,dM_{g^L}\right|<a/8
$$
对各充分大的固定 $L$ 都成立。具体先用上述包络的横向尾在普通二点积分中的小量，去掉某个固定大盒外的终窗。对盒内部分用一枚共同的光滑非负大窗支配，再应用六面比较。这里横向尾只比较各个紧支窗的极限积分，无须先把 $L$ 送到格距上。置 $J=\eta/p_f$，它有界且紧支。再固定 $L$ 足够大使 $G(w,g^L)>7a/8$，并使 $\|J\|_\infty\sup_{y_1=0}|p_{g^L}(y)|\,G(w,f)<a/8$。在 (3) 取 $g=g^L$，得到 (2)。

因此在全部固定有限分量下，若能在同一份宽纪录上令这组反对称测试连续到重合格点，就会迫使单一质量。这里的连续性是待证环节，(2) 给出混合质量时必然出现的不连续，没有排除它。
