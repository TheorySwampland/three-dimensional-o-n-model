# 两份真实振幅的和上一份径向散度

**研究推导，待复核。** 采用[双输入的标记](latent.md)及[零场设定](../discovery/gap.md#一张非负密度)，取 $N=3,4$，两块维数 $d,e\le2$，$d+e=N$。先在任意有限零场铁磁球面图工作。令 $a_i$ 为第一块平方振幅，$q_i=a_i-d/N$，两块各取一根实轴 $X,Y$，均含 $\sqrt2$。$f$ 为非负磁窗，$\mathbb E X_f^2=1$。记
$$
  F=d\,\mathbb E[X_f^2\mid q],\qquad
  G=-e\,\mathbb E[Y_f^2\mid q],\qquad
  J=F+G,\qquad R=F-G .
$$
下文 $R$ 表径向读数，长度另记 $r$。$D=\operatorname{Cov}(F,G)$，$h_i=\operatorname{Cov}(F,q_i)=\operatorname{Cov}(G,q_i)$，$H=\sum_{i\in I} w_i q_i$。要求 $w_i>0$，$\operatorname{Var}H$ 有界，$Y_0\sum_i w_i^2\le1$，$Y_0>0$。

## 可在报告前计算的矩阵

取两份独立完整样本，用 $B^\pm=(B\pm B')/\sqrt2$。令 $U=(q_i^+)_{i\in I}$，$R_0$ 为所有实轴的磁窗平方之和，$\mathbb E[R_0\mid q]=R$。定义
$$
  \begin{aligned}
       V^X_{ij}&=\mathbb E[X_iX_j\mid q],\qquad
       V^Y_{ij}=\mathbb E[Y_iY_j\mid q],\\
       B^0_{ij}&=\frac1{2N}\sum_{X,Y} X_iY_i X_jY_j,\qquad
       B_{ij}=\mathbb E[B^0_{ij}\mid q]=\frac{de}{2N}V^X_{ij}V^Y_{ij},\\
       Z_{ij}(U)&=\frac1{\sqrt2}\,\mathbb E[R_0^- (B^0_{ij})^-\mid U].
  \end{aligned}
$$
$Z$ 为实对称矩阵。若 $\sum_i w_i h_i$ 有固定正下界且 $D$ 充分小，则
$$
    \boxed{\qquad
        \sum_i w_i\,\mathbb E
                 \left(\sum_{j\in I}|Z_{ij}(U)|^2\right)^{1/2}
                                    \gtrsim \sqrt{Y_0/D} .
           \qquad}                                                   \tag{1}
$$
这里的条件平均给定真实的和，不带弱报告。也允许给出更细的资料，矩阵范数的下界由条件 Jensen 保留。

确实对任一有界光滑函数 $r$，
$$
       \int r(u)(\nu_i^F-\nu_i^G)(du)
         =\mathbb E[R^-q_i^- r(U)]
         =\mathbb E\sum_j Z_{ij}(U)\partial_j r(U) .               \tag{2}
$$
第一步是标记定义。第二步先将 $R$ 换成所有实色的 $X_f^2$ 之和，这份全长平方在同时旋转任两根轴时不变。只转第一份样本中分属两块的颜色 $X,Y$，生成元取 $\mathcal R X=-Y,\mathcal R Y=X$。则 $\mathcal R q_j=-X_jY_j$，$\mathcal R(X_iY_i)=X_i^2-Y_i^2$，最后一项对所有跨块颜色求和给 $2N q_i$。在旋转分部中，$r(U)$ 的导数多 $1/\sqrt2$。再对第二份样本作同样计算并取差。给定两份全部振幅，两块角度条件独立。这里若径向因子与两个角度对在同一份样本中，还要保留相应的条件协方差，下一段明确此项。

具体写 $C_{ij}=\operatorname{Cov}(R_0,B^0_{ij}\mid q)$，则
$$
       Z_{ij}(U)=\frac1{\sqrt2}
          \left(\mathbb E[R^- B_{ij}^-\mid U]
                  +\frac12\mathbb E[C_{ij}+C'_{ij}\mid U]\right).
                                                                    \tag{3}
$$
每个 $C_{ij}\ge0$，因为按两块分开后，在含普通二点的一块中对方差项和二点用 Ising 或 XY 的相关不等式，另一块二点非负。任一轴的实色单项式展开为角荷时，取该轴为余弦方向即可；在计算 $R_0$ 时亦可把同块各轴的平方和写成内积之和。因而不能将 (3) 的第二项在分部时直接删掉。

现在用[两套集合](latent.md#有间距的两套集合)的 $r_i$。取 $T=C_*D$，$C_*$ 为足够大的固定常数，再取 $D$ 充分小。由该页错选界，
$$
       \sum_i w_i\int r_i(u)(\nu_i^F-\nu_i^G)(du)
                   \ge\sum_i w_i h_i-C\sqrt{D/T+T}\gtrsim1 .
$$
每个 $r_i$ 的欧氏 Lipschitz 常数至多 $\tfrac12\sqrt{T/Y_0}$。可先作光滑卷积，保持这一常数，用 (2) 上控再令卷积宽度到零，即有 (1)。

## 一份非负上界

记
$$
    A_{ij}^0=\frac1d\sum_X X_iX_j,\qquad
    L_{ij}^0=\frac1e\sum_Y Y_iY_j,\qquad
    J_0=\sum_X X_f^2-\sum_Y Y_f^2 .
$$
各和在相应块内取遍实轴。则
$$
   \boxed{\begin{aligned}
       |Z_{ij}(U)| &\le\frac{de}{\sqrt2\, N} K_{ij}(U),\\
       K_{ij}(U)&=\mathbb E[J_0^- (A_{ij}^0-L_{ij}^0)^-\mid U],\\
       \mathbb E K_{ij}
          &=4\langle X_f Y_f X_iY_j\rangle
                     \le4\langle X_f X_i\rangle\langle X_f X_j\rangle .
   \end{aligned}}                                                    \tag{4}
$$
先将 $U$ 加细为全部振幅的逐点无序对。给定无序对时，选择哪一份取较大值的符号有格条件且对整体反号不变，见[双样本的真实和](twin.md#给定真实的和)。$F,G$ 均递增，故 $J^- \pm R^-$ 为次序符号的奇递增函数。又 $0\le V^X,V^Y\le2$，第一份随振幅不减，第二份不增，故
$$
              \frac{de}N(V^X_{ij}-V^Y_{ij})^-\ \pm B_{ij}^-
$$
也为奇递增函数。取两种同号选择相加、两种异号选择相加，分别用 FKG 再条件回 $U$，即得
$$
          |\mathbb E[R^- B_{ij}^-\mid U]|
               \le \frac{de}N
                 \mathbb E[J^-(V^X_{ij}-V^Y_{ij})^-\mid U] .
$$

给定 $q$，写 $R_X=\sum_X X_f^2,\ R_Y=\sum_Y Y_f^2$。由 $B^0_{ij}=(de/(2N)) A_{ij}^0 L_{ij}^0$，有
$$
       0\le C_{ij}\le\frac{de}N\big[
         \operatorname{Cov}(R_X,A_{ij}^0\mid q)
                  +\operatorname{Cov}(R_Y,L_{ij}^0\mid q)\big].
$$
括号正是 $\operatorname{Cov}(J_0,A_{ij}^0-L_{ij}^0\mid q)$。将两项代回 (3) 给出 (4) 第一行。最后的期望是原图 $\operatorname{Cov}(J_0,A_{ij}^0-L_{ij}^0)$。按球面色旋转，四阶张量中将两枚 $f$ 腿连在一起的项完全相消，其余给 $4\langle X_fY_f X_iY_j\rangle$。用 $z=(X+\mathrm i Y)/\sqrt2$ 有 $2\langle X_fY_f X_iY_j\rangle=\langle z_f^2\bar z_i\bar z_j\rangle$，由[同号磁矩](../../phase-diagram/charge.md)即得末式。

## 另一上界及近对

不要求 $i,j$ 不同。由 (3) 展开正项，或直接按两份真实读数相乘的四项展开，有
$$
       \mathbb E|Z_{ij}|
          \le \frac1{\sqrt2}\big[
                  \langle R_0 B^0_{ij}\rangle
                      +\langle R_0\rangle\langle B^0_{ij}\rangle\big].
                                                                    \tag{5}
$$
每项先条件于全部振幅后均非负，因为同一份中的乘积可用 $C_{ij}\ge0$。现在取三维最近邻、偶周期磁化率端点 $\beta_*$，取[可积二荷纪录](../symmetric/shell.md#结论)的磁窗与测量盒 $I$，先送热力学极限。令尺度为 $r$，$b=b_r$，$Y_0\asymp r^3 b^2$，$w_i\lesssim1/(r^3 b)$，$1<\rho<3/2$。有
$$
       \mathbb E|Z_{ij}|
                 \lesssim b^2\left(\frac{r}{1+|i-j|_\infty}\right)^{2\rho},
       \qquad
       \mathbb E\sum_{i,j} w_iw_j |Z_{ij}|\lesssim 1 .               \tag{6}
$$
具体，$R_0$ 在磁窗侧有常数反射范数，由普通磁窗四阶界。$B^0_{ij}$ 在另一侧，其反射平方由四枚分离的无迹张量按[分离点估计](../symmetric/chart.md)上控为 $C b^4(r/|i-j|_\infty)^{4\rho}$。可取镜面在磁窗与测量盒的空带内，两边均留正距。各颜色可按全局转动变为同一平面荷二的实部，因 $B^0_{ij}$ 的每一项在两点使用相同的 $X,Y$ 轴。重合点用常数界和 $b r^\rho\gtrsim1$。以 $1$ 替代 $R_0$ 也是相同估计。故 (5) 给首式，$2\rho<3$ 直接给第二式。

若另有 $\langle X_i X_f\rangle\lesssim\sqrt{g_r}$ 于测量盒，则 (4) 给
$$
       \sum_i w_i\,\mathbb E
              \left(\sum_{|j-i|_\infty\le L}|Z_{ij}|^2\right)^{1/2}
                                    \lesssim L^3\,g_r/b,\quad L\ge1.
                                                                    \tag{7}
$$
这里将二次和开根后用绝对和上控。若 $L^3 g_r/b=o(\sqrt{Y_0/D})$，(1) 仍须在 $|i-j|_\infty>L$ 上成立。结论 (6) 只约束总的绝对和，尚未控制单行中承载径向散度的点集大小。

上述热力学上界可在有限周期图先对右侧普通矩取极限。所需矩阵保留为给定真实和后的条件平均时，(2) 在全格有限点集上同样成立；沿有限周期图取极限，对每个固定 $r$ 的有界连续输入测试，其有号积分由原自旋有限矩给出。对绝对和的上界用全变差的下半连续性即可。
