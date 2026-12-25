# 单窗亏损、二荷衰减与访问集合

**第十七批研究推导，待复核。尚未证明非高斯子列存在。** 对任意固定有限整数 $N\ge3$，本批将四点问题化到一个可预先指定的体窗，给出非 Wick 所需的同尺度二荷和普通盒和不等式。在二荷增长较快的条件下，得到了两条真实桥的访问集合之间必须产生的信息量。

## 模型和量词

三维零场最近邻铁磁单位球面模型，每条无向边在 Gibbs 指数中贡献 $\beta s_i\cdot s_j$，各点先验为均匀概率。取[周期磁化率端点](../../../continuity/endpoint.md#定理)及周期热力学极限，
$$
 \begin{gathered}
  \beta_*=\inf\{\beta>0:\sup_{L\ge4,\ L\ {\rm even}}
                \sum_x \langle s_0\cdot s_x\rangle_{L,\beta}=\infty\},
  \qquad \nu=\lim_{L\to\infty,\ L\ {\rm even}}\langle\cdot\rangle_{L,\beta_*},\\
  z=s^1+\mathrm i s^2,\quad
  G(y)=\nu(z_0\bar z_y),\quad X_R=\sum_{|y|_\infty\le R} G(y),\quad
  b_R^2=\nu(z_0^2\bar z_{R e_1}^2),\\
  \Phi_R(f)=\frac{\sum_i f(i/R)s_i}{\sqrt{R^3(N/2)X_R}},
  \qquad
  d_R(f)=1-\frac{\nu(\Phi_R^1(f)^4)}{3\nu(\Phi_R^1(f)^2)^2},\\
  p=\limsup\log_R(R^3 b_R),\qquad x=\limsup\log_R X_R .
 \end{gathered}
$$
不用自发磁化起点与 $\beta_*$ 的关系。W 表示所有标度子列极限的全部四点均满足 Wick 式。由[已有紧性、对角消去和管域传递](../README.md#必须再证什么)，否定 W 就能在同一条子列得到非零非高斯场及 $W_4^{\rm tr}\ne0$。下述推导均沿用这个传递，未重新构造场。

## 新结论

1. [单窗到多窗](one.md)在任意零场铁磁球面有限图上控制两窗之间的亏损，允许支撑不交。对任意预先固定的非负非零光滑紧支体窗 $f$，
   $$
     \boxed{\qquad
        \neg\mathrm W\quad\Longleftrightarrow\quad
                       \limsup_R d_R(f)>0 .
            \qquad}
   $$
   沿任意共同收敛子列也有相同检验。若某个截断四点非零，每个这样的单色体窗都给出严格负四阶累积量。证明只在辅助计算中加场，利用相反荷源导数的极点距离及同号三阶导数界。
2. [角图停留](color.md)将上一批仅对三、四分量得到的 $p\ge9/8$ 必要条件推广到所有固定有限 $N\ge3$。还控制了给定平面振幅时的条件磁方差涨落。[保留普通盒和](joint.md)在每个距离档加一枚辅助窗，只对高阶矩加窗，无须改变原桥。合起来有
   $$
     \boxed{\quad
        \neg\mathrm W\ \Longrightarrow\
        \limsup_R\frac{(R^3 b_R)^{11}}{R^9 X_R^3}>0
        \ \Longrightarrow\ \limsup_R R^{15/8} b_R>0
        \ \Longrightarrow\ p\ge9/8 .
          \quad}
   $$
   对 $N=3,4$，另有[保留首达后段的估计](first.md)给出无条件的 $x>1+3/625$。这只涉及普通盒和的上增长，不能代替二荷下界。
3. [四枚固定端窗腿](fast.md)处理所有满足 $b_l\lesssim b_R(R/l)^\rho$、$1\le l\le R$、$1<\rho<3/2$ 的无穷二进纪录列，特别适用于 $p>3/2$。取该文选出的子列和端窗 $f$。当 $d=d_R(f)$ 充分小时，有只看分离盒中两条桥访问集合 $D_1,D_2$ 的事件 $E$，使
   $$
       P(E)\lesssim d^\xi,\qquad Q(E)\ge c,\qquad
       I_Q(D_1;D_2)\ge c\log(1/d)-C .
   $$
   $P$ 是两条独立桥的概率，$Q$ 是同图指定两桥的归一概率。这里用[单窗替换](one.md#一个预先固定的体窗即可)去掉了较大窗的输入。不预设 W 或排除纯接触子列。给定第一条桥后，在正概率的同一批旧桥上，第二桥既要有条件稀有事件，又须在许多旧点压低命中率而在所在小盒恢复平均命中率。

## 未解的部分

慢增长时得到的是亏损上界。快增长时得到的是小亏损所需的补偿。没有证出真实模型必进快增长范围，也没有排除这种补偿。具体可继续研究 [fast.md 的 (10)](fast.md#定量信息及给定第一条桥的版本) 中同一批旧桥上，余图把访问从旧点移到近邻要付多少配分费用。例如在 W 下，若能同时证明全图共同访问数 $K=o_Q(\log(1/d))$ 及[异点远项 (7)](../scales/interval.md#同图增益的剩余量)在每个固定截断距离后的正部为 $o_Q(\log(1/d))$，就能在相应纪录条件下得到矛盾。此处 $o_Q$ 表按同图律依概率趋于相对零。仍需单独攻克纪录条件。
