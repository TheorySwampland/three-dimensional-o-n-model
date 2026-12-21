# 分层预测的极限与普通单链检验的失效

取[分层观测](interval.md)的三维临界 XY 自由态和半径列。对于观测律的结论，假设
$$
      X_s/X_R\le C_0(s/R)^{3/2}\quad(1\le s\le R),                   \tag{1}
$$
且归一磁场沿这列的所有子列极限都为高斯。$U=Z_R(w)$ 用[窗口估计](window.md)中的正时间非负光滑窗，$P$ 为给定全部过去的条件期望，$L$ 为到过去自旋及其共轭的闭线性张成空间的正交投影。固定 $0<\delta<1$，$k=\lfloor\delta R\rfloor$，将时间 $-k$ 作为镜面，$U'$ 为 $U$ 的镜像，写 $S=\{-2k\le x_1\le0\}$。

## 任意固定强度下的线性预测

固定 $M$ 充分大与任意有限 $\lambda>0$。在 $S\cap\{|x'|_\infty\le MR\}$ 取关于中心面对称的有限个时间子区间，宽度和间隙按 $R$ 缩放后均固定为正，宽度足够小。记所得观察集为 $D$。在 $D$ 上按[分层观测 (1)](interval.md)取标准圆复高斯噪声、参数 $\lambda$，条件期望记为 $T$。有
$$
      \|TU-\operatorname{proj}_{Y_D}U\|_2=o(1),\qquad
      \|TU\|_2^2\le \|LU\|_2^2+o(1).                                 \tag{2}
$$
具体地，另在 $w_R$ 的支撑区域给出同样的观测，独立用新噪声。先只用有限个时间子区间覆盖这个区域，彼此留正间隙，未覆盖总体积按宏观尺度至多 $\rho$。层宽取到满足同一总盒及同一 $\lambda$ 下的限制。因源与 $D$ 的时间距离有固定正下界，全部报告一起适用[分层结论](interval.md)。中心面和层边取整时可平移网格，或在各层的开端、末端分别取整，对称性保持即可。该证明对收敛到固定正长度、固定正间隙的各层同样成立，网格边界的取整差趋零。

以 $U_\rho$ 表示删去未覆盖区域的源。用新报告的线性组合
$$
       J_\rho=(\lambda R^3)^{-1/2}\sum_{\rm covered} w_R(x)Y_x
$$
得到 $U_\rho$ 加独立噪声。取 $V=J_\rho-\operatorname{proj}_{Y_D} J_\rho$，投影只用线性坐标和共轭。在匹配高斯律下 $V$ 与 $Y_D$ 独立且均值为零。两律下线性系数相同、方差一致有界，故截断 $V$ 后用总变差，再去截断，得到 $\|\mathbb E[V\mid Y_D]\|_1\to0$。两律下 $V$ 四阶矩也一致有界。事实上两律的报告协方差在 $[I,CI]$ 内，故 $V$ 的报告系数二范数一致有界。自旋项用逐项复 Wick 界取系数绝对值，再用总盒上 $G$ 的算子范数至多 $C X_R$，噪声项用普通高斯矩。故条件均值也在 $L^2$ 趋零。线性投影的范数至多 $\|L U_\rho\|_2$，因为报告在过去，噪声独立。最后 $\|U-U_\rho\|_2\le C\sqrt{\rho}+o(1)$，先固定 $\rho$ 再送零得 (2)。


## 两个精度之间的差

[整盒熵估计](../posterior/entropy.md)及[后验预测](../posterior/prediction.md)已将 (2) 推广到无间隙的整个有限薄层。下文的固定精度结论也可以这样使用。

由[反射差 (3)](window.md)，
$$
 \begin{aligned}
  \operatorname{Re}\mathbb E[\overline{(U-TU)}(U'-TU')]
     &\ge \mathbb E[\bar U U']-\|TU\|_2^2\\
     &\ge \|(P-L)U\|_2^2-C\delta-o(1).
 \end{aligned}                                                       \tag{3}
$$
第一行用观察集反射对称和 Cauchy–Schwarz。若 $\liminf_R\|(P-L)U\|_2^2>0$，取 $\delta$ 充分小后，对每个固定的 $\lambda$，所有上述分层都保留严格正的平均条件协方差下界。另一方面，在同一有限薄层取全部格点，用[窗口估计 (2)](window.md)把每个实分量的精度提高至 $A/R$，先取 $\delta$ 小、$M$ 大，再取 $A$ 大，就能把 $U$ 的预测误差降至整面预测误差加任意小的固定量。由 (1)，$X_R/R\to\infty$。这两种观测之间还差增长的精度倍率。

## 不能用普通链的短路低尾补齐

这个限制由[固定点的二荷融合系数为零](../../xy-threshold/zero.md)给出，**不需要** (1) 或高斯假设。用 $w_R(x)=w(x/R)$ 及其镜像 $w'_R$ 定义普通路径测度
$$
 \nu_R=\frac1{R^3X_R}\sum_{a,b}w_R(a)w'_R(b)
                       G^{\rm box}_{ab}\mathbb P_{ab}^{\rm box}.
$$
先取有限自由盒，$\mathbb P_{ab}^{\rm box}$ 用[带噪开路](../../continuity/noisy-path.md)的零场球面标记路，$N_S$ 为在 $S$ 内不同访问点数。则每个 $\eta>0$ 均有
$$
                 \limsup_R\limsup_{\rm box}
                         \nu_R\{N_S>\eta X_R\}=0 .                   \tag{4}
$$
因此按 $X_R$ 缩放后，快速穿越已占渐近全部质量。不能以排除该事件来与 (3) 矛盾。

事实上，上述带削弱参数的路径是从球面配对图中沿开放链积分得到的，积分掉参数后保留同一访问集。由[球面单访 (1)](../../large-charge/universalwire.md)的 $N=2$ 版本，在有限盒中有
$$
  G^{\rm box}_{ab}\Pr_{ab}^{\rm box}\{x\in\gamma\}
     =8\langle s_a^1 s_b^2 s_x^1 s_x^2\rangle_{\rm box}
     =\langle z_x^2\bar z_a\bar z_b\rangle_{\rm box}.
$$
最后一式由整体旋转保留总荷零的两项。对固定 $R$ 先取自由极限。薄层内任一点到两个源的距离都至少为 $c_w R$，故由[零融合 (1)](../../xy-threshold/zero.md)最后一项在极限中一致为 $o(1)G_{ax}G_{xb}$。任意 $x$ 上 $\sum_a w_R(a)G_{ax}\le C X_R$，用两尺度界对近处求和、对远处逐点估计即可。$b$ 端同理。因此横向 $MR$ 内的平均不同点数至多 $o_M(1)X_R$。访问更远横向位置必须先触及以 $(-k,0,0)$ 为中心的远方立方体面之一，盒极限上质量至多 $C/M$，由[六个远面](window.md)在 (5) 中的估计得到。先固定 $M$ 用 Markov 不等式再令 $M\to\infty$，得 (4)。

## 存活权与真实响应

记 $K^\circ_{ab}(Y)$ 为每个真实后验实场下的[标记路径上界](../../continuity/real-wick.md)，用一个实分量归一。每实分量精度 $2\lambda/X_R$，区域可任取 $D\subset S$。按[高斯消元 (2)](../../continuity/noisy-path.md)，
$$
 \frac{2}{R^3 X_R}\sum_{a,b}w_R(a) w'_R(b)\mathbb E K^\circ_{ab}(Y)
  =\int\exp\!\left[-\frac{\lambda}{X_R}
                    \sum_{x\in D}(1-p_x^2)\right]d\nu_R .
$$
右端与 $\nu_R(1)$ 的差在相同迭代极限下趋零，因为 $0\le\sum_{x\in D}(1-p_x^2)\le N_S$，且总质量有界。此处只需有限盒中的式子。这个上界甚至在层内没有间隙时也几乎不衰减。

相比之下，在 (1) 及高斯反设下，真实平均条件协方差对小固定 $\lambda>0$ 有严格损失。取 $D$ 为整段的固定有限横向部分，直接用[整盒线性预测 (5)](noise.md)。记 $m_a=\mathbb E[\bar U z_a],\ m'_a=\mathbb E[\overline{U'}z_a]$，限制在 $D$。则
$$
 \operatorname{Re}\mathbb E[\overline{TU}\,TU']
   =\frac\lambda{X_R}\,m^{\mathsf T}
       (I+\lambda G_D/X_R)^{-1}m'+o(1)
   =\frac\lambda{X_R}\,m^{\mathsf T}m'+O(\lambda^2)+o(1).
$$
$G_D/X_R$ 算子范数一致有界，且 $\|m\|_2+\|m'\|_2\le C\sqrt{X_R}$。反过来，[纪录处的位置比较](../../large-charge/conedrop.md#纪录处的轴差分)的论证只用 (1) 就在任意固定比例的距离上给 $G\gtrsim X_R/R^3$。故在 $D$ 上 $m_a,m'_a\gtrsim\sqrt{X_R/R^3}$，从而上式至少为 $c\lambda+o(1)$。也就是说，平均条件协方差已下降，而普通路径的存活权还没有可见损失。要进一步使用带噪分隔，须保留真实后验协方差小于路径上界的部分，或换用不同的表示。
