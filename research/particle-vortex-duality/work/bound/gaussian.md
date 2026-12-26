# 触面迹局域化与高斯磁核的三次检验

**后续加强。** [总方向闭迹检验](probe.md)与本页的[一余弦两正弦检验](#一余弦两正弦消去无穷总谱重)合用，已能在下述输入 1、2 下推出 (3)。下文保留只用差方向内闭迹的版本及其中的充分条件，供比较两种配对的用途。

**条件推导，待复核。** 沿用[单团检验](visit.md)的模型、格距列与过格点镜面 $H$。点 $x=(s,z)$ 在左半，$s<0$，$z$ 为两个横坐标，记 $x'=\theta x$。用 $b=g(R)$ 作每一对磁腿的单位，$G_{\rm lat}$ 表当前温度的点积。只对一列 $R\to\infty$ 作假设。这里的高斯性仅指该列归一后的**分离磁矩**。

## 所用输入

1. 每个固定正倍数的磁轴值与 $b$ 可比，$X_R\lesssim R^3 b$，且无[磁接触 (11)](visit.md#近投影与同点的代价)。
2. 在互异点的紧集上，二、四、六磁腿矩按每腿 $b^{-1/2}$ 的归一，局部一致趋于圆对称中心复高斯场的 Wick 配对。其二点在分离位置为
   $$
             G(v)=\int_{[0,\infty)}
                  \frac{e^{-m|v|}}{4\pi |v|}\,d\mu(m),\qquad
                              0\ne\mu\ge0.                            \tag{1}
   $$
   这里只要求每个正距积分有限，允许无界及连续质量谱。正深度表示见[磁谱的推导](../../../ising-to-o-n/work/non-gaussianity/spectrum/charge.md#只用一荷和二荷取得分离核)。在本页也可直接把 (1) 作为输入。
3. 若 $\mu([0,\infty))=\infty$ 或 $\inf\operatorname{supp}\mu>0$，不再加条件，证明见[一余弦两正弦](#一余弦两正弦消去无穷总谱重)及[严格正谱隙](#严格正谱隙)。当总谱重有限且无正谱隙时，下文的一个足够条件是
   $$
            \sum_{|v|_\infty\le C R}G_{\rm lat}(v)^2
                                               \lesssim_C R^3 b^2.    \tag{2}
   $$
   实际只需下文 (7) 的不同时间带的内闭迹重叠矩。

**结论。** 存在固定 $d>0$，使
$$
                \liminf_R R^4 N(\lfloor dR\rfloor)>0 .               \tag{3}
$$
假设 (3) 不成立，按 $d=1/j$ 及轴值不增性可对角取列，使所有正距的 $R^4 N(\lfloor dR\rfloor)$ 均趋零。将证明矛盾。这里不要求真空流方差或分离两流的上界。

## 同迹重叠的二阶消失

使用[触面局部时间](../../../ising-to-o-n/work/sector/residue/fold-moment.md#共同实现)，所有辅助概率先在有限镜像对称自由盒中取。为免重复，以下辅助期望的上界可以先取盒耗尽上极限，再送 $R\to\infty$。磁矩的极限与耗尽无关。用一个固定的左侧物理紧盒 $K$，到镜面距离严格为正。定义
$$
 \Lambda_R(f)=\frac1{R^3 b}\sum_{x/R\in K} f(x/R)\Lambda_x,\qquad
 C_R(f)=\frac1{R^3 b}\sum_{x/R\in K} f(x/R)\cos(\theta_x-\theta_{x'}).
$$
这里 $f$ 可有号。先有
$$
                 \mathbb E\Lambda_R(\mathbf1_K)^3\le C_K.            \tag{4}
$$
为证，用[三枚标记的 (10)](../../../ising-to-o-n/work/sector/residue/third.md#用另一套配对去掉非直连损失)。把三点中最近的一对定为 $y,z$，另一点为 $x$，设三点最大距离为 $l$，距离取最大范数。则 $|x-y|,|x-z|\ge l/2$，取 $A=\max(b,g(\lfloor l/2\rfloor))$。所引上界为
$$
             C_K b A(A+G_{\rm lat}(y-z)).
$$
所需的 $G_{\rm lat}(x-x')\gtrsim b$ 在固定 $R$ 和充分大盒中已有。后一个因子可由 $C(b+g(\lfloor |y-z|/2\rfloor))$ 放大，而 $A$ 可由 $b+g(\lfloor|x-y|/2\rfloor)$ 放大。各一次行和至多 $C_K R^3 b$，由 $X_R$、坐标压缩和固定倍数轴值比较得到。逐叶求和即得 (4)，包含重合点。此处未使用 (2)。

令 $B_{xy}=\sum_{p\in\mathcal P}L_p(x)L_p(y)$ 只计同一条触面迹。反设给
$$
           \lim_R\frac1{R^6 b^2}\sum_{x/R,y/R\in K}
                                             \mathbb E B_{xy}=0.      \tag{5}
$$
确实，按[保留两端口](visit.md#先删远端口的标记再取平方)的规则保留好标，固定 $\delta>0$ 时，归一坏标总和 $V_R$ 的期望趋零，由该页 (6)、(8) 即得。又 $V_R\le\Lambda_R(\mathbf1_K)$，所以 (4) 给 $\mathbb E V_R^2\to0$。含一个坏标的贡献至多 $2\mathbb E[V_R\Lambda_R(\mathbf1_K)]\to0$。其余同迹标记必有投影间距至多 $2\delta R$，用[近带估计](visit.md#近投影与同点的代价)和无磁接触，送 $\delta\downarrow0$，即为 (5)。

对固定实光滑 $f$，由[异迹标记 (1)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#任意阶镜面读数)及 (5)，
$$
          \lim_R\mathbb E \Lambda_R(f)^2
            =\iint f(x)f(y)
                   [G(x-x')G(y-y')+G(x-y')^2]dx\,dy .               \tag{6}
$$
左边的有限盒上下极限相同。对右边的异迹项，原格磁四点只含正负跨面配对，上界 $C_K b^2$，所以去掉小对角无损。式 (6) 的核在整个紧盒上都光滑。这与 $G(x-y)$ 在近点的奇性不同。

## 一余弦两正弦消去无穷总谱重

写 $C_x=\cos(\theta_x-\theta_{x'})$，$S_x=\sin(\theta_x-\theta_{x'})$。有限镜面对称图上，三个不同左内点有
$$
          \langle C_x S_y S_z\rangle
              \ge -\mathbb E\sum_{p\in\mathcal P}
                                      L_p(x)L_p(y)L_p(z).             \tag{9}
$$
给出标号证明。将三个角分别展开为 $e^{\mathrm i\epsilon_a(\theta_a-\theta_{a'})}$，$a=x,y,z$，$\epsilon_a=\pm1$。系数为 $-\epsilon_y\epsilon_z/8$。在[双定向折叠](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)中，每点有两枚标签，总方向外荷为零，差方向两枚外腿同号 $\epsilon_a$。固定忘掉差方向后的配对，两个标签直连时要求它们异号，通面时无要求。各允许符号下质量相同，改变方向只需反转对应的整段开迹。点位相同的两标签间若有直连，则没有允许的符号。

只把标签间的直连画成三顶点的图。若 $y,z$ 不在同一连通分支，符号求和相消。若有直接相连的边，$\epsilon_y\epsilon_z=-1$，贡献非负。余下的负项只有路径 $y,x,z$，两端各还有一腿到面。此时只有两种符号，系数之和为 $-1/4$。对给定的边副本与内配对，指定 $x$ 的哪枚标签连向 $y$，再指定 $y,z$ 各自哪一枚连向 $x$，共 $2^3$ 种。改为[红色自环标记](../../../ising-to-o-n/work/sector/residue/fold-moment.md#标号插入)的差方向各有一正一负，在这八种里只有两种可行，固定 $x$ 的标签次序后其余即确定。标签重排与开段换向保权，故负项的 $1/4$ 因子恰把八种降为两种。接回红标记后正是同一条触面迹按 $y,x,z$ 或反序经过三标的质量。标号插入的单纯形表示给 (9)。

对三个两两分离的左侧小盒分别以非负窗求和。由[触面三阶一致可积 (3)](three.md#结论)，(9) 右端在三对磁腿单位下趋零。由分离六点的连续性，极限每个互异位置都有非负读数。记
$g_{ij}=G(i-j)$，$r_{ij}=G(i-j')$，$U_i=r_{ii}$。直接用 Wick 展开，得到
$$
   0\le U_x(g_{yz}^2-r_{yz}^2)
       +g_{yz}(g_{xz}r_{xy}+g_{xy}r_{xz})
       -r_{yz}(g_{xy}g_{xz}+r_{xy}r_{xz}) .                          \tag{10}
$$
右边是连续一余弦两正弦读数的两倍。各项只用互离位置，尚未让两点碰撞。

取 $y,z$ 位于同一负时间，横向距离 $d>0$，$D=|y-z'|>d$。令 $x=y-\epsilon (y-z)/d$，即 $x$ 从 $y$ 向 $z$ 移动。写 $G(r)$ 为径向函数。式 (10) 中 $g_{xy}=G(\epsilon)$ 的系数等于
$$
      -\epsilon d\,G(d)G(D)
               \left[\frac{(\log G)'(D)}D-\frac{(\log G)'(d)}d\right]
                + O(\epsilon^2).
$$
中括号严格为正，由 (1) 知 $G$ 严格递减，$\log G$ 凸。其余项在 $\epsilon\downarrow0$ 时有界。若 $\mu$ 的总质量无限，则 $\epsilon G(\epsilon)\to\infty$，(10) 右边趋于负无穷，矛盾。这一分支不需要 (2) 或 (7)。

## 严格正谱隙

若 $m_*=\inf\operatorname{supp}\mu>0$，也直接用 (10)。由 (1) 有
$$
        (\log G)'(t)\longrightarrow-m_*,
        \qquad G(t)=\exp(-m_*t+o(t)).
$$
确实，导数为 $-1/t$ 减去以 $e^{-tm}d\mu$ 归一后的质量均值。任意 $\epsilon>0$ 下，$m\ge m_*+\epsilon$ 对该均值的贡献指数衰减，分母只用 $[m_*,m_*+\epsilon/2]$ 的正质量即可。

取 $y,z$ 深度均为 $1$、横距 $d$，$x$ 深度 $d$、横坐标在两者的中点。记
$$
        a=g_{xy}=g_{xz},\quad c=r_{xy}=r_{xz},\quad
        v=g_{yz},\quad w=r_{yz}.
$$
此时 $w/v\to1$，因两距离之差为 $\sqrt{d^2+4}-d\to0$。而
$$
       \sqrt{(d+1)^2+d^2/4}-\sqrt{(d-1)^2+d^2/4}
                   \longrightarrow 4/\sqrt5 ,
       \qquad c/a\longrightarrow e^{-4m_*/\sqrt5}<1.
$$
将 (10) 右边除以 $va^2$，得到
$$
      \frac{U_x v}{a^2}\left(1-\frac{w^2}{v^2}\right)
                   +2\frac ca-\frac wv\left(1+\frac{c^2}{a^2}\right).
$$
第一项趋零，因为 $U_x v/a^2=\exp(-(3-\sqrt5)m_*d+o(d))$。后两项之和趋于 $-(1-e^{-4m_*/\sqrt5})^2<0$，矛盾。这里同样先在每个固定三角形上取分离极限，最后才令 $d\to\infty$。

## 三条不同的时间带

在[余弦场的共同表示 (9)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#镜面角差的正表示)中，给定无色迹和单纯形权，$C_R(f)-\Lambda_R(f)$ 由各内部闭迹的独立公平号与各点的独立对称空位变量线性合成。对 $x\ne y$ 记
$$
          D_{xy}=\sum_{\lambda\text{ 内闭迹}}L_\lambda(x)L_\lambda(y),
 \qquad
          D_R(f,h)=\frac1{R^6 b^2}\sum_{x,y}f(x/R)h(y/R)D_{xy}
$$
只在两窗互离时使用，$B_R(f,h)$ 同样定义并只计触面迹。需要的重叠矩条件为：对同一紧盒内相距至少 $1/k$ 的两条时间带 $K_i,K_j$，有固定 $p,C_K<\infty$ 使
$$
          \limsup_R\mathbb E D_R(\mathbf1_{K_i},\mathbf1_{K_j})^2
                                                    \le C_K(1+k)^p. \tag{7}
$$
各个 $k$ 均固定后送 $R\to\infty$。若取 (2)，(7) 直接成立，甚至不损失 $k$。事实上 $D_{xy}$ 是 $C_x,C_y$ 的条件协方差。非负窗上因此有
$$
             D_R(\mathbf1_{K_i},\mathbf1_{K_j})\le
                \mathbb E[C_R(\mathbf1_{K_i}) C_R(\mathbf1_{K_j})
                                  \mid \text{无色迹与单纯形权}].
$$
用 Jensen 和 Cauchy 即可由 $\mathbb E C_R(\mathbf1_K)^4$ 型界控制。把四枚余弦展开为八磁腿，用复 Wick 并在图上把同一点与其镜像标作一个位置，得到每顶点度二的若干圈，允许自环。自环给 $O_K(b)$。任意长度 $l\ge2$ 的圈的加权和，按每点权 $R^{-3}$，由 $O_K(b)+G_{\rm lat}(x-y)$ 在这个计数测度上的 Hilbert–Schmidt 范数的 $l$ 次方上界。由 (2) 该范数为 $O_K(b)$，故所需四阶矩一致有界。

取三枚实窗 $f_1,f_2,f_3$ 各在一条不同时间带，$|f_i|\le C$，写 $C_i=C_R(f_i)$，$\Lambda_i=\Lambda_R(f_i)$。有
$$
 \begin{aligned}
   \mathbb E C_1 C_2 C_3
     &=\mathbb E\Lambda_1\Lambda_2\Lambda_3+
       \sum_{\rm cyc}\mathbb E\big[\Lambda_i D_R(f_j,f_l)\big].
 \end{aligned}
$$
条件于无色迹与权，奇阶噪声为零，且三窗不读同一空位。由[触面三阶一致可积 (3)](three.md#结论)，可去掉所有含一对同触面迹的三标项，因这些项的绝对值至多
$\sum_{\rm cyc}\mathbb E[\Lambda_R(|f_i|)B_R(|f_j|,|f_l|)]$。余下 $\mathbb E\Lambda_1\Lambda_2\Lambda_3$ 的三条不同触面迹恰给三正腿在左半、三镜像负腿在右半的六磁点。于是
$$
 \left|\lim_R\mathbb E C_1 C_2 C_3
          -\int\prod_i f_i(x_i)\,
            \operatorname{per}[G(x_i-x_j')]_{1\le i,j\le3}
                                          \prod_i dx_i\right|
        \le C_K(1+k)^{p/2}\sum_i
           \left(\lim_R\mathbb E\Lambda_R(f_i)^2\right)^{1/2}.         \tag{8}
$$
$\operatorname{per}$ 为矩阵积和式，所有置换均取正号。左边两项都只读互离磁矩。右边只剩 (6) 的光滑核。

## 一次横向高频检验

在 $s=-1$ 的左侧固定小邻域工作。取非负非零 $\tau\in C_c^\infty(0,1)$，非负非零 $\psi\in C_c^\infty(\mathbb R^2)$，$\chi=\psi*\psi^\vee$，$\psi^\vee(z)=\psi(-z)$。取大整数 $k$，置
$$
  f_i(s,z)=\tau(k(s+1)-3i)\,
                 \chi(z)(\cos(k z_1)+\cos(2k z_1)),\qquad i=1,2,3 .
$$
三条时间带相距至少 $1/k$，窗高一致有界。由 (6) 在横坐标分部积分，(8) 右边对 $k$ 以任意次幂衰减。$\operatorname{per}$ 项也如此，因为所有配对跨面。

计算第一项的 Gaussian 代价。记 $g_{ij}=G(x_i-x_j), r_{ij}=G(x_i-x_j'), U_i=r_{ii}$。对互异点，Wick 公式给出 $C_1 C_2 C_3$ 积分中所用的连续核
$$
   U_1U_2U_3+\tfrac12\sum_{\rm cyc}U_i(g_{jl}^2+r_{jl}^2)
   +\tfrac12(r_{12}r_{23}r_{31}
                  +r_{12}g_{23}g_{31}
                  +r_{23}g_{31}g_{12}
                  +r_{31}g_{12}g_{23}).
$$
可将左右复磁变量的和、差分别除以 $\sqrt2$，两组相互独立的协方差为 $g+r,g-r$。余弦差读数是两模方之差的一半。对模方的三阶累积量为三条边乘积的两倍，展开即为上式。只在互异点使用此算法，每个单点常数由左右差消去，无需在连续场上定义同点平方。

该核所有项与 $\prod f_i$ 的积分均非负。确实，对于任意 $s\ne0$，按 (1) 的两维横向 Fourier 密度为
$$
       \widehat G(s,p)=\int\frac{e^{-|s|\sqrt{|p|^2+m^2}}}
                         {2\sqrt{|p|^2+m^2}}\,d\mu(m)\ge0 .
$$
每条边皆有正时间间距，故密度可积。每个横窗 Fourier 变换为 $|\widehat\psi|^2$ 的四个平移之正和，热积分的权也非负。逐边 Fourier 反演即可。

只保留 $r_{12}g_{23}g_{31}$。将 $12,23,31$ 三条边按此方向依次赋动量 $p_{12},p_{23},p_{31}$，取各自在 $0,k e_1,-k e_1$ 的同一固定小邻域内。各顶点的动量差依次落在 $k e_1,k e_1,-2k e_1$ 或其相反数的小邻域，三个横窗的 Fourier 值于是均有正下界。取有正质量的有界质量区间，$r_{12}$ 的密度有固定正下界，两条 $g$ 边的时间间距为 $O(1/k)$，各自密度至少 $c/k$。三条时间带的积分再给 $c k^{-3}$，动量积分体积固定，故
$$
                           \lim_R\mathbb E C_1 C_2 C_3\ge c k^{-5}.
$$
这与 (8) 的任意次幂衰减矛盾，证明 (3)。整条论证中高频 $k$ 最后才送到无穷，未把格点的同点乘积带进六点的分离极限。

## 把内闭迹矩降到三标

在总谱重有限的分支，(7) 还可减弱。对每条内部闭迹 $p$ 记 $l_p(i)=(R^3 b)^{-1}\sum_{x/R\in K_i}L_p(x)$。一个充分条件是
$$
     \limsup_R\mathbb E\sum_p
          \big[l_p(i)^2 l_p(j)+l_p(i)l_p(j)^2\big]\le C_K(1+k)^q
           \qquad (i\ne j).                                        \tag{11}
$$
这里仍取两条间隙至少 $1/k$ 的不同时间带，$k$ 固定后送格距极限。只要求**同一条内闭迹的三次访问**。

确实，置 $A_p=l_p(i)l_p(j)$，$T=\sum_p A_p$，则
$$
          T^{3/2}\le
          \left(\sum_{p\ne p'} A_p A_{p'}\right)^{3/4}
                     +\sum_p A_p^{3/2}.
$$
后一项用 (11)。前一项内的异迹和有直接四标上界。在每条被标闭迹上切开两标，将两段的差方向都改为由 $K_i$ 标走向 $K_j$ 标，保留总方向及标签。这样在 $K_i$ 两个点各有差方向双正端，在 $K_j$ 两个点各有双负端，各点总方向荷仍零。这是[单纯形标号插入](../../../ising-to-o-n/work/sector/residue/fold-moment.md#标号插入)后的换向，原始每点同一对标号中的一正一负可由标签唯一恢复；不同迹这一要求使每条被切闭迹只有两标。可先固定两条迹与四个标签之间的对应，只损失固定常数。标记在同点时仍按独立标签计算。于是质量至多为相应四个正腿及四个负腿的磁矩。物理正腿在 $K_i$ 和 $K_j'$，负腿在 $K_j$ 和 $K_i'$。全部正负配对边都有固定间隙 $\gtrsim R/k$。按复 Wick，上述异迹和的期望至多 $C_K(1+k)^{12}$，因为对固定 $k$，$g(\lfloor R/k\rfloor)\lesssim k^3 b$ 由 $X_R\lesssim R^3 b$ 可见。故 (11) 给 $T$ 的 $3/2$ 阶矩至多多项式增长。

在 (8) 的估计中改用 Hölder 指数 $3,3/2$。第一因子按
$$
        |\Lambda_R(f_i)|^3\le C\Lambda_R(\mathbf1_K)\Lambda_R(f_i)^2
$$
处理。由[三标同迹消失](three.md#结论)，右边期望极限只含三条不同触面迹，故是 $\mathbf1_K,f_i,f_i$ 乘以跨面核的三阶积和式的积分。形状相同的两窗即使重叠也无短边，去重合细带只需复 Wick。故以两次横向分部积分论证的任意高阶版本，第一因子在格距取极限后仍以任意次幂衰减。其余证明相同。

这个条件本身还需要证明。只在一个内闭迹上用三标换向，因奇数标不能交替定向，会在其中一点留下平衡标签，故不能直接仿照上面的异迹估计。
