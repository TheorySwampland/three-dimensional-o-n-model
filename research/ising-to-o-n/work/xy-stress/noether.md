# 一份磁场上的正向键流与反对称磁点对

**研究推导，待独立复核。** 三维零外场最近邻铁磁 XY，取自由磁化率端点 $\beta_\chi$ 的全格自由态。用 $e_i$ 记空间格轴，$s_x=(\cos\theta_x,\sin\theta_x)$，$R(v_1,v_2)=(-v_2,v_1)$。这里 $J$ 记内部流，应力键差另记 $P_1-P_2$。

## 三层量词

令 $S_a(f)=a^3\sum_x f(ax)\cdot s_x$，先给定任一趋零实格距列及一份正单位 $z(a)$，使 $\Phi_a(f)=z(a) S_a(f)$ 沿该列弱收敛到共形磁场 $\Phi$，每实分量的二点为 $|x-y|^{-2\Delta}$。定义
$$
      j_i(x)=\beta_\chi\det(s_x,s_{x+e_i})
             =\beta_\chi\sin(\theta_{x+e_i}-\theta_x),\qquad
      \phi_a^b(x)=z(a)s_x^b .
$$
存在一份只依赖该归一磁场律的 $J$，在选取流数、位置、方向和差分阶数之前即可固定。有
$$
 \boxed{\quad
     E\!\left[\prod_{\alpha=1}^m a^{-2}j_{i_\alpha}(x_\alpha)
               \prod_{\gamma=1}^k\phi_a^{b_\gamma}(y_\gamma)\right]
        \ \longrightarrow\
        \left\langle\prod_{\alpha=1}^m J_{i_\alpha}(z_\alpha)
               \prod_{\gamma=1}^k\Phi^{b_\gamma}(u_\gamma)\right\rangle .
       \quad}                                                       \tag{1}
$$
这里 $a x_\alpha\to z_\alpha$，$a y_\gamma\to u_\gamma$，全部极限位置两两互异，$m,k\ge0$ 任意固定。可用键中点。任意固定阶的位置差商亦收敛到相应位置导数，均在互离紧集上局部一致。取差分是将该槽的格点代表沿固定整格向量平移后作差再除以 $a$。初始位置可独立取最近格点，含平局。直接在物理点先各自重新舍入再相减一般没有这个差商含义。

* **给定共形磁聚点。** (1) 沿实现这份场的原列成立。两列实现同一归一磁律时所有这些极限相同。若只知一份聚点，不据此断言其余格距也选中同一磁场。
* **给定 W。** [方差单位](../xy-cft/normalization.md#标度和指数)取 $b(a)=\|a^3\sum_x p(ax)s_x^1\|_2$，$p$ 固定实非零 Schwartz 测试。由 [X610](../xy-cft/comparison/fixed.md#从直臂到共形不动场)，W 给非高斯共形不动场和 $1/2<\Delta<3/4$。当方差单位的分量二点系数为 $C_p$ 时，取 $z(a)=1/(\sqrt{C_p} b(a))$，(1) 对**全部正实格距**成立。任何给出同一归一化弱极限的正单位都可用。
* **从临界模型出发。** [X1081](../xy-cft/equator/global.md#结论)先使每份方差单位磁聚点不动，可逐份用第一条。采用 [X1462 的选择证明](../xy-cft/uniqueness.md#结论)后取得 W，再用第二条即得模型版。这里及下文沿用上游研究证明的状态，没有假定纯幂振幅或其它临界阈值的等价。

沿用同一份 $\Phi,J$，另有[接触与单流涂抹](insertion.md)及[任意同时变动的原格点裂](splitting.md)。后者在点对的自身尺度用原格二点作单位。下文先处理原格单键和连续点裂。

## 由磁场锁定全部混合核

两项原格输入无须另加假设。[全尺度增长 (1)](../xy-cft/aperture/drift.md#结论)及[二荷下幂](../xy-cft/aperture/interval.md#只给普通盒和)给[标准柱曲率 H](../xy-cft/column/history.md#只检验真二荷磁化率)，见[清单 X362](../xy-cft/result.md)。[单盒联合密度收敛 (1)–(2)](../xy-cft/aperture/cube.md#结论)在每份磁聚点给[镜像盒 P](../xy-cft/entropy/grid.md#同一立方体的镜像二次式)。此处的 P 专指磁分箱恢复。指定一圈的三次幂是另一项条件。

取整数分辨率 $n$。由[混合核上界 (1)](../xy-cft/channel/mixed.md)、[源的正规族](../xy-cft/screen/source.md#两种源)及[分离实解析性](../xy-cft/screen/rotation.md#局部核与正转移)，任一磁场收敛列上可以再取混合子列。正向流就是表中 $d^{-2}$ 那一行。该文[回到原键](../xy-cft/channel/mixed.md#从格点奇流回到原键)还说明居中流 $[j_i(x)+j_i(x-e_i)]/2$ 与正向流差一阶差分，两种取法对任意多个槽及给定阶数位置差商都相同到消失误差。

[X573](../xy-cft/oddgain/current.md#结论)给出每份磁聚点上的唯一共同源和分离核。它先用[多盒恢复和开集分隔](../xy-cft/aperture/local.md#有隙的多个盒)，在同一磁场上由任意小球内的真实磁记录给出流代表，同时替换互离各槽。两种代表之差有零内部 Ward 作用，[薄层消去](../xy-cft/oddgain/current.md#两份局部代表之差)使它在所有正距外测上为零。因而每一条进一步子列都有一条再子列给出相同核。各混合阶、各固定差分在任何互离紧集上如有一致收敛失败，取误差离零的列并用这一性质即矛盾。这里同时有原格高一阶差商界，故差商的聚点由核的分布微分唯一决定。可数紧集穷竭和所有整数阶共用同一份核。没有在每一种外测试下另选流。

## 从整数步数到任意实格距

令 $n=\operatorname{round}(1/a)$，$\lambda=an\to1$，$B_\lambda f(x)=\lambda^3 f(\lambda x)$。逐样本有 $S_a(f)=S_{1/n}(B_\lambda f)$。由[方差归一的紧性和标量换算 (1)–(2)](../xy-cft/normalization.md#只需要哪一种唯一性)，$b(a)/b(1/n)\to1$，$z(a)b(a)\to\|\Phi^1(p)\|_2\in(0,\infty)$。这里第一个比值只用 $B_\lambda p\to p$ 及方差单位的一致二阶界，第二个用非零弱极限和紧性，均不需要 W。故沿原列以 $z(a)$ 作为格距 $1/n$ 的点单位也实现同一 $\Phi$。这是逐项换单位，未对原先未指定的格距另取 $z(1/n)$ 的值。

在原格点表上，(1) 从整数分辨率读数只须乘每枚流的 $\lambda^{-2}$ 和每个差分的 $\lambda^{-1}$，物理位置整体乘 $\lambda$。格点表取任意趋近给定互离紧集的位置仍适用。源的磁窗换为 $B_\lambda f$，一形式换为 $x\mapsto\lambda A(\lambda x)$，边积分精确相等。由[两种源的有界集导数界](../xy-cft/screen/source.md#两种源)，趋于恒等的测试变换不改变任何固定阶导数极限。这就补足 (1) 的实格距版本。

## 反对称化及定号

以 $n$ 暂记实单位向量，$h>0$。在分离磁核中定义
$$
 \begin{aligned}
   A(x,y)&=\tfrac12(\Phi^1(x)\Phi^2(y)-\Phi^2(x)\Phi^1(y)),\\
   W_h(n,z)&=(2h)^{2\Delta-2}A(z+hn,z-hn),\\
   B_J&=\lim_{h\downarrow0}\langle(\Theta W_h(n,0))W_h(n,0)\rangle ,
 \end{aligned}                                                       \tag{2}
$$
$\Theta$ 是单位球反演和复共轭，各磁点带标量反演权。有
$$
  \boxed{\begin{gathered}
       0<B_J<\infty,\qquad C_J=\frac1{16\pi^2B_J},\\
       -\frac{W_h(n,z)}{4\pi B_J}\longrightarrow n_i J_i(z),\\
       \langle J_i(z)J_j(0)\rangle
             =C_J |z|^{-4}(\delta_{ij}-2\widehat z_i\widehat z_j),\\
       \langle J_i(z)\Phi^1(x)\Phi^2(y)\rangle
             =-\frac1{4\pi}
            \frac{(x-z)_i/|x-z|^2-(y-z)_i/|y-z|^2}
                  {|x-y|^{2\Delta-1}|x-z|\,|y-z|}.
  \end{gathered}}                                                    \tag{3}
$$
每枚 $h$ 独立趋零，方向也可变动，收敛在互离紧集上对方向一致，并保留中心和外点的任意固定阶导数。按正向键从 $z-hn$ 指向 $z+hn$ 时，$A$ 是沿键顺序的行列式乘 $-1/2$。所以 (3) 第二行是沿键顺序的行列式乘 $+2\pi C_J(2h)^{2\Delta-2}$。正向键计一次，不再合并一条反向键。

证明依次使用以下事实。

* 给定的磁场归一回方差单位后是伸缩不动点，见[标度换元 (2)](../xy-cft/normalization.md#标度和指数)，故可用 [X627](../xy-cft/oddgain/fixed.md#真角流)。在磁径向空间中真流按 X573 的跨场伸缩有能量二，内部乘行列式，空间按极向量变换。[偶层下界](../xy-cft/stress/fusion.md#只假定共形子列时)使其降元为零，[自旋一的散度范数 (4)](../xy-cft/stress/radial.md#截能生成元)给分离守恒。每个有界能带[有限维](../xy-cft/stress/volume.md)。同一量子数的另一个初级由 [X627 的球面全矩代表 (2)](../xy-cft/oddgain/fixed.md#有限带在真球上的矩)及[逐场通量唯一性 (2)](../xy-cft/oddgain/flux.md#局部的守恒假设)必与它成比例。W 下亦可直接使用 [T25](../xy-cft/stress/onlycurrent.md#磁场径向空间中的重数)，其 H、P 已由上文取得。逐聚点时使用 X573 和 X627，无须把 T25 原文的 W 假设带入。
* 取这组能量二极向量初级的实正交规范基 $O^b_i$，以 $c_b$ 为[两磁腿系数 (1)](../ising-iii/internal.md#自旋一的下界与双磁模板)，$d_b$ 为 $J_i$ 在该基的系数。[单对反对称磁点 (4)–(5)](../../../particle-vortex-duality/work/radial/template.md#两磁腿在能量二以下的消去)给 $W_h(n,0)$ 的强径向极限 $\sum_b c_b n_i O_i^b$，故 $B_J=\sum_b c_b^2$。带内标量在平移后只读位移，旋转半周会交换两色位置，故配对为零。内部行列式型的标量一级后裔在二以下及二处由 $2\Delta>1$ 排除。若用[球平均模板](../ising-iii/internal.md#自旋一的下界与双磁模板)，角面取概率 $d\omega=dS/(4\pi)$，$\int n_i n_j\,d\omega=\delta_{ij}/3$，原系数 $3(2r)^{2\Delta}/4$ 正好给同一投影。
* 正向键的角变分给流槽 $\nabla\xi$ 配对等于逐磁窗 $f\mapsto-\xi R f$ 的和，见[格点式 (3)](../ising-iii/current.md#单流与全部磁阶的共同极限)。使 $\xi$ 在第一色点 $x$ 附近为一，在第二色点 $y$ 附近为零，右端为 $-|x-y|^{-2\Delta}$。上式三点分式在 $x$ 周围用外向法线和**面积** $dS$ 积分给 $-4\pi |x-y|^{-2\Delta}$，分部积分再反号，所以 $4\pi\sum_b d_b c_b=-1$。从而流非零，$B_J>0$。重数一给 $d_b=-c_b/(4\pi B_J)$，得到 (3)。归一后的欧氏外通量将 $\Phi^1,\Phi^2$ 依次送至 $\Phi^2,-\Phi^1$，在 $(\Phi^1+i\Phi^2)/\sqrt2$ 上是 $-i$。采用本征值 $+i$ 的内部群导数须反号，见 [X802](../xy-cft/oddgain/internal.md)。

## 同时去掉所有点裂宽度

说明单个强径向极限如何给 (1) 中的全部联合核。使用[点对的多槽推广](../../../particle-vortex-duality/work/radial/template.md#多个互离流与格距)与[逐槽消元](../xy-cft/stress/multiple.md#同时收敛与外测)。在每个中心固定一个小分隔球。在其径向空间，(2) 从 $h_0$ 到 $h$ 的传播为 $(h/h_0)^{D-2}$。对每个固定 $L$，只有有限种指数 $\mu=D-2\in[0,L)$ 需要保留，余项为 $O(h^L)$。方向在紧球面上变动时，由旋转酉性界一致。中心微分、局部共形推前在稍大的缓冲球内使用[有隙生成元界](../xy-cft/stress/radial.md#两个任意径向态的分离配对)，仍有同阶余项。

其余点对的外词反射范数至多损失最小宽度的某个固定负幂 $-d$，见[粗估计](../xy-cft/stress/multiple.md#其余槽的粗估计)。取 $L>d+1$，以 $h_\alpha=2^{-n_\alpha}u_\alpha$ 表示各槽宽度，$u_\alpha$ 留在同一固定倍增区间。在每个下标施以 $\prod_\mu(1-2^{-\mu}B_\alpha)$，$B_\alpha$ 为该下标的滞后一格，互异根中计入零指数。全差分用最大下标的径向余项，得 $C2^{-(L-d)\max n_\alpha}$，在所有非负多重下标上可和。各逆卷积核的系数有界且有极限。由此得与次序和宽度比无关的联合极限。逐槽先取单极限即识别为 (3) 的规范流，次数与方向均可预先任取。X573 的同时替换和 [X627 的球内代表](../xy-cft/oddgain/fixed.md#有限带在真球上的矩)说明这就是原格混合极限，在其中保留已有的 $J$ 槽也成立。

## 同一组分离关联

对 $O\in O(2)$，内部作用为 $\Phi\mapsto O\Phi,\ J\mapsto(\det O)J$。若 $g$ 为局部共形变换，$Dg(z)=\omega_g(z)\mathcal R_g(z)$，$\mathcal R_g(z)$ 正交，则同时将每槽换成
$$
 \Phi^b(z)\mapsto\omega_g(z)^\Delta\Phi^b(gz),\qquad
 J_i(z)\mapsto\omega_g(z)^2\sum_j(\mathcal R_g(z))_{ji}J_j(gz)
$$
保持核值。此处用能量二初级的极向量律。每枚流在互离处有 $\sum_i\partial_iJ_i=0$。所有分离 Gram 矩阵共同反射正，磁点反射取复共轭及位置反射，流另按该空间反射矩阵作用于指标。确实把每个开半空间内的有限词先换成互离的磁模板，同侧各词可独立选宽度，反射后取上述共同极限即可。球面反演同理。[带接触的源反射正性 (4)](../xy-cft/screen/source.md#反射正性及符号)另按一形式拉回，未将重合多流解释为普通自旋随机变量的乘积。
