# 随格距增大的磁源、振幅表上的零点谱及真实界面

**研究推导，待独立复核。所求非高斯性尚未闭合。** 本组的主要进展是在物理四点 Wick 反设及可积二荷纪录下，算出用大实场加权后振幅表所见的条件零点谱。对三、四分量，可将场强同时推至双层问题所需的极点尺度。两项原有充分判据所要求的小似然在这些假设下都会反向发散。另有三篇分别处理慢增长、异色簇的真交与随机界面的角度信息。

## 临界设定与量词

固定 $3\le N<\infty$ 为整数。三维格点单位球面均匀先验，零场，每条无向最近邻边在权重指数中计一次 $\beta s_i\cdot s_j$。采用[偶周期磁化率端点](../../../continuity/endpoint.md#定理)及[该处的热力学极限](../../../continuity/sphere.md)，
$$
 \begin{aligned}
  \beta_*&=\inf\left\{\beta>0:\sup_{L\ge4,\ L\ {\rm even}}
       \sum_{y\in(\mathbb Z/L\mathbb Z)^3}
                        \langle s_0\cdot s_y\rangle_{L,\beta}=\infty\right\},\\
  \nu&=\lim_{L\to\infty,\ L\ {\rm even}}\langle\cdot\rangle_{L,\beta_*}.
 \end{aligned}
$$
不把 $\beta_*$ 与自发磁化起点等同。格距 $R^{-1}$，记
$$
 \begin{gathered}
   z=s^1+\mathrm i s^2,\quad G_{\rm lat}(i)=\nu(z_0\bar z_i),
   \quad X_R=\sum_{|i|_\infty\le R}G_{\rm lat}(i),
   \quad g_R=G_{\rm lat}(Re_1),\quad b_R^2=\nu(z_0^2\bar z_{Re_1}^2),\\
   \Phi_R(f)=\frac{\sum_i f(i/R)s_i}{\sqrt{R^3(N/2)X_R}},
   \qquad d_R(f)=1-\frac{\nu(\Phi_R^1(f)^4)}{3\nu(\Phi_R^1(f)^2)^2}.
 \end{gathered}
$$
W 表示按此单位的所有子列极限四点均为 Wick。由[单窗判据](../decay/one.md#一个预先固定的体窗即可)与[分离点及重构](../README.md#必须再证什么)，目标可归结为对一个固定光滑紧支非负非零体窗证明 $\limsup_R d_R(f)>0$。非零场子列和重构的已有输入与尚缺的截断四点结论见[续稿总览](../README.md#阈值态与单位)。

本组关于带场预测和真交的临界应用另要求无穷多个二进 $R$ 满足
$$
        b_l\le C b_R(R/l)^\rho\qquad(1\le l\le R),\quad 1<\rho<3/2 .
$$
沿这些可积二荷纪录，取[磁场与张量的共同子列](../report/recover.md#所用的联合极限)。若 $\limsup\log_R(R^3 b_R)>3/2$，可取适当 $\rho$ 后用 $R^\rho b_R$ 的纪录。尚未在一般情形证明这个增长条件。所有全图条件律在每个 $R$ 的充分大偶周期图上使用，取体积使所需的零场近似成立，随后随 $R$ 同时改变磁源。实场只用于换测度，目标仍为上面的零场问题。

## 条件谱和联合似然

以 $M$ 表单实色磁窗按零场标准差归一的读数，允许固定光滑体窗或固定宏观立方体的主磁窗。令 $d=1-\mathbb E_0 M^4/3=\eta^4$。$\mathbb P_t$ 为用 $e^{tM}$ 加权归一的物理律，$\pi_t$ 为全图振幅 $a_i=\sum_{c=1}^k(s_i^c)^2$ 的边缘，$1\le k<N$，磁轴取第一轴。取 $t\to\infty$，在上述反设和纪录下证明
$$
 \begin{gathered}
   \mathbb E_t\operatorname{Var}_t(M\mid a)\to0,\qquad
        t^{-2}\log(d\pi_t/d\pi_0)\longrightarrow 1/2
                                       \quad\text{于 }L^1(\pi_t),\\
   t=O(d^{-1/4})\quad(N=3,4),\qquad
   t=o(d^{-1/8})\quad(\text{任意固定有限 }N\ge3).
 \end{gathered}
$$

1. [中等场](middle.md)用交错根在复圆上量化两枚二荷插入的判别式，控制二荷随实场增大时的方差。该步骤适用一般分量，无需振幅正关联。
2. [极点尺度](pole.md)在 $N=3,4$ 时用横向平面的振幅正关联比较辅助实场。由同号各阶矩的集中消去解析商的极点，再以交错根控制大圆，得到二荷均值和纵向涨落的正确常数。一般分量尚缺文中 (2) 的比较或其替代。
3. [临界应用](apply.md)用零场联合矩算出回归系数。只观察一根正交轴的绝对值也足以预测纵向磁涨落。一般分量在更大的 $t\asymp d^{-1/4}$ 处，仍可证明似然超过任意固定幂的概率有正下界。
4. [条件谱律](law.md)写 $\mathbb E_0[e^{hM}\mid a]=\prod_j(1+\lambda_j h^2/2)$，置 $y_j=t^2\lambda_j/(2+t^2\lambda_j)$。于 $\pi_t$ 概率下，
   $$
            \frac2{t^2}\sum_j y_j\delta_{y_j}
                   \Longrightarrow \frac{dy}{\pi\sqrt{y(1-y)}}\quad(0<y<1).
   $$
   条件零场方差在这些带场表上依概率发散，尽管它在原零场表上均值为一。与[原有的零场谱尾估计](../report/spectrum.md)合看，换测度改变了主导配分的表。
5. [多块同时加场](joint.md)推广至任意固定颜色分块，证明每个有场块的纵向预测、局部场变化对应的高斯似然及零场联合大偏差。以固定正密度混合单块实场 $tu$ 的似然得 $L_j$，在同一张零场表上对任意固定 $b_j>0$，
   $$
         \Pr_{\pi_0}\{\forall j,\ L_j\ge e^{t^2 b_j}\}
                  =\exp[-t^2(\textstyle\sum_j b_j+o(1))].
   $$

## 三项独立推进

* [整迹首交](arrival.md)不用 W。令 $x=\limsup\log_R X_R$。在慢增长反设 $x=1$ 下，以留盒真穿越桥选取高度与端点，令另一条独立首达路第一次碰到它的整条迹。在该文 (1) 的抽样量词下，接触距离 $L\ge R^{1/80}$，首达路已扣量的余表响应须超过 $R^{-\epsilon}L^{-1}$，$\epsilon>0$ 任意。仍缺对两路共同选点偏差的上界。
* [异色 FK 簇](sign.md)在 W 和可积纪录下证明，至少一半的真交二阶质量由两侧都有正磁质量的簇对承载。只用一个对角张量，即可区分体积、各轴磁簇与每对异色交量各自集中的集合。无需先消去独立余张量，尚未证明真交等于点分裂交量。
* [角度信息](band.md)对任意固定有限 $N\ge3$ 直接使用零场真实界面。分隔带相对角的 Fisher 信息为 $I_j$，$H=(\sum_j I_j^{-1})^{-1}$。两端归一磁窗的相关 $c$ 位于 $(0,1)$ 的固定紧区间时，和窗亏损 $d$ 迫使 $\Pr(H\ge x)\ge\exp[-((1-c)/c+\epsilon)x]$ 一直延伸到 $x=\delta/d$。高斯极限还要求临界参数处指数矩发散。真实界面信息的相应上界未得。

## 方法上的限制

对 $N=3,4$，在和[投影极点实验](../trace/posterior.md#单层实验)共用全部假设及同一子列时，令 $t=r/\eta$，$r>0$ 固定。写 $\ell_t=d\pi_t/d\pi_0$，$K_a=\sum_j y_j^2$。[条件谱律 (4)](law.md#与原有单层判据的关系)给出 $\eta\ell_t$ 和 $\eta\ell_t/(1+K_a)^{1/4}$ 都依 $\pi_t$ 概率发散。两个原充分条件都要求相应的量趋零。不能据此反驳 W，也不能推出双层余迹必有正质量。还需利用实际投影余量与两层空间磁化的关系。

更直接地，零场 $V_a=\mathbb E_0[M^2\mid a]$，则
$$
         d=\mathbb E_{\pi_0}\big[V_a^2-\mathbb E_0[M^4\mid a]/3\big]
                              -\operatorname{Var}_{\pi_0}(V_a).
$$
以上结果没有排除两项正量抵消，也没有为余下的增长情形构造可积二荷纪录。因此尚不能给出所求非高斯子列及非零的 Wightman 截断四点。
