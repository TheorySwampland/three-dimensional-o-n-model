# 单轴 Walsh 变换后两根磁腿的平方一致可积性

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期热力学极限。假设 W。按[单轴 Walsh 变换](../fock/walsh.md#只变换一根轴)用横向偶周期、时间无限的柱。先取柱宽极限，再沿 $3/2<\rho<2$ 宽二荷纪录取[分离 Wick 公式](rigid.md#分离词)的共同子列。以下用 $\limsup_R$ 缩写这个次序。

## 结论

取时间零面，反射为 $\theta$。在偶指标上以 $\nu$ 表变换商，$\mu$ 表真空概率。$X,Y$ 是纵轴和一根横轴上的磁单位 $\sqrt{2/g_R}\,s$。对两个严格正侧互异点 $x,y$，记
$$
 \begin{aligned}
    B_{xy}&=G(x-\theta y),\qquad C_{xy}=G(x-y)-B_{xy},\\
    A_R&=\nu(X_xX_y),\qquad M_{xy,R}=A_R-C_{xy}.
 \end{aligned}
$$
则
$$
   \boxed{\quad
       \lim_{L\to\infty}\limsup_R
                    \mathbb E_\mu[A_R^2\,\mathbf1_{\{A_R>L\}}]=0 .
      \quad}                                                       \tag{1}
$$
因此[两根磁腿的非负核](../fock/even.md#两根磁腿)在任一共同分布聚点上不丢二阶矩。给定任意有限点表，还可在取极限后按二阶均方把 $M_{xy}$ 延拓到 $x=y$，并有
$$
 \begin{aligned}
   M_{xy}&\ge0,\qquad \mathbb E M_{xy}=B_{xy},\\
   \mathbb E M_{xy} M_{uv}
      &= B_{xy} B_{uv}+B_{xu} B_{yv}+B_{xv}B_{yu}.
 \end{aligned}                                                     \tag{2}
$$
这里逐元非负，不假设矩阵半正定。合点延拓只对减去 $C_{xy}$ 的核而言，先取格距极限再合点。若另把两点向无穷分开或令其趋近切面，(1) 没有给出统一模。

## 与变换交换的一组读数

先取 $x_1\ne y_1$。取 $f,g$ 为正侧不交的光滑概率窗，分别支在两点半径 $\delta$ 的邻域。写
$$
 \begin{gathered}
     X_f=R^{-3}\sum_i f(i/R)X_i,\qquad
     D_f=X_f^2-Y_f^2,\qquad
     D_x=((s_x^e)^2-(s_x^j)^2)/b_R ,
 \end{gathered}
$$
$e,j$ 是所用纵轴和横轴，位置按格点逼近。注意下标为窗和为点的两种 $D$ 所用单位不同。

考虑多项式的全部有限个系数
$$
        Q_R(a,b)=
             \nu\big[(a^2+2aY_f-D_f)(b^2+2bY_g-D_g)\big].
$$
在先取格距再送 $\delta\downarrow0$ 时，这些系数与
$$
   Q_R^0(a,b)=
      \nu\big[(a^2+2aY_x-2D_x/\alpha)
                         (b^2+2bY_y-2D_y/\alpha)\big]               \tag{3}
$$
的对应系数之差在二阶均方趋零，$\alpha=1/\sqrt2$。

确实偶表的变换保持完整反射平方。该平方里每个中心只出现一次，对 $Q_R$ 的窗及 (3) 的点可用[分离 Wick 公式 (1)](rigid.md#分离词)及[磁窗去碰撞](../offdiagonal/window.md)。这里同一窗平方内部的自配在 $X_f^2-Y_f^2$ 中抵消。因而送 $\delta\downarrow0$ 后得到同一个无迹平方，差的反射范数趋零。同一理由给
$$
      A_R^\delta=\nu(X_f X_g)\ge0,\qquad
      \lim_{\delta\downarrow0}\limsup_R
                   \|A_R^\delta-A_R\|_2=0 .                         \tag{4}
$$

(3) 的九个系数都有任意固定阶的一致矩界。要点是 $Y_x,D_x$ 都与零层所作的符号变换相容。它们在变换后的正 Markov 转移上仍为对角乘法，各层的联合律和物理律相同。对这份转移用[夹在两侧的一枚二荷 (1)](../flux/bridge.md#结论)及其磁版本。为说明用法，把两个位置按时间先后排列。较迟的读数先向零层方向作固定正距离的预测，有全部固定阶界。较早的读数与这份预测之间、与零层测试之间各留一段正间隙，用该处两侧估计，可选零层测试的指数任意略大于一。该证明的乘积估计只用正谱 Markov 性；同层矩和横移的谱锥分别由对角乘法的联合律不变和酉共轭保留。点磁预测及二荷预测的处理亦见[留轴矩阵的转移](../blocktilt/reservoir.md#转移和横向磁窗)。故系数二阶一致可积。

## 用正在检验的两腿作权

记 $A=A_R^\delta$。在 $A>0$ 上令
$$
        \nu_A H=\nu(X_f X_g H)/A,\qquad
              d\mu_A=\frac{A^2}{\mathbb E_\mu A^2}\,d\mu ,
$$
其中 $H$ 只读横向。由[纵向偶表的正性](../fock/even.md#逐点的一阶响应)，$\nu_A$ 在这些读数上是真正的概率。在 $\mu_A$ 下置
$$
          u=\nu_A Y_f,\qquad v=\nu_A Y_g,\qquad
                      c=\nu_A(Y_fY_g)-uv .
$$
对每份固定的 $f,g$，有
$$
          (u,v)\ \Longrightarrow\ \mathcal N(0,B_{f,g}),\qquad
                      c\longrightarrow C(f,g)
                          \quad\text{依概率},                         \tag{5}
$$
$B_{f,g}$ 是两窗的反射协方差阵，$C(f,g)=G(f,g)-G(f,\theta g)$。

这是[带纵向腿的横向条件律](../fock/even.md#横向条件律)证明中只用 $A^2$ 的那一份。具体地，给定记录独立两次按 $\nu_A$ 抽样，其联合横向边缘来自原物理柱上插入 $X_fX_g$ 及其反射，再归一。W 使横向极限仍为原联合高斯，固定阶矩都能传递。按[两份条件独立样本](../positive/mirror.md#一对条件独立样本)，得 (5)。送 $\delta\downarrow0$ 时两预测均值保持紧，$C(f,g)\to C_{xy}>0$，因 $G$ 是非零正 Yukawa 混合且两点都在开侧。这里无需比较 $\mu_A$ 与 $\mu$ 下的横向均值。

现在对每份记录取实根多项式
$$
     P(z)=\nu\big[(z+Y_f-u-\mathrm iX_f)^2
                              (z+Y_g-v-\mathrm iX_g)^2\big].
$$
确实 $-\mathrm iX+Y$ 为闭锥方向，四个多仿射因子可分别实平移再作同变量特化，见[逐指标实根性](../fock/walsh.md#每个偶指标上的实根性)。可先取有理平移再用闭性同时允许全部实值。纵向奇项消失，故逐格精确有
$$
       \boxed{\qquad
          P(z)=Q_R(z-u,z-v)-4A(z^2+c).
              \qquad}                                              \tag{6}
$$
这一步让内缩并 $C(f,g)$ 出现在确定符号的二次式中。若改用原真空记录的均值平移，余下的一次项不受同一估计控制。

## 大值不携带平方质量

若 (1) 失败，取一列 $\delta\downarrow0$ 和相应的格距及柱宽，使得某 $\epsilon>0$、$L\to\infty$ 满足
$$
                    \mathbb E_\mu[A^2;A>L]>\epsilon .
$$
选择时先用原 $A_R$ 的大值下界，对每个固定 $\delta$ 可让 $R$ 充分大，(4) 保证仍保留固定正质量，并且可保留 (5) 的紧性和 $c\to C_{xy}$。同时 $0<c_*\le\mathbb E_\mu A^2\le C_*$，由反射平方即可。

在这列上，$\mu\{A>L\}\to0$。按 (3) 和其后的二阶逼近，
$$
    \mathbb E_{\mu_A}
        \left[\mathbf1_{\{A>L\}}
                \frac{\|\operatorname{coeff}Q_R\|^2}{A^2}\right]
       =\frac{\mathbb E_\mu[\|\operatorname{coeff}Q_R\|^2;A>L]}
                        {\mathbb E_\mu A^2}
                         \longrightarrow0 .
$$
因 $\mu_A\{A>L\}\ge\epsilon/C_*$，在此事件的条件概率下，(6) 除以 $A$ 后逐系数趋于 $-4(z^2+C_{xy})$。这份非零二次式有非实根，与次数至多四的实根多项式族加零为闭集矛盾。故得 (1)。

在两个点同高度时，先把一个点抬升固定小量。两份 $A_R$ 的差按反射平方只用分离磁四点，故格距后连续，再令抬升量趋零得 (1)。对 $M_{xy,R}$ 的任意两组互异点对，减去各自 $C$ 后，反射平方的交叉项正给 (2)。因此在先固定正距再合点时于二阶意义连续。对角值亦可用 $2\nu D_x/\alpha+(\nu Y_x)^2$ 表示，按 (3) 的单点版本和[横向条件高斯](../fock/even.md#横向条件律)即可。所有以上论断都不把真实同一格点的 $X_x^2$ 当作合点后的 $M_{xx}$。
