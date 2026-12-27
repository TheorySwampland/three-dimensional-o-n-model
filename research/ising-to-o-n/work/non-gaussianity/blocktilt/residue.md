# 全部分量的双弱系数与唯一二次余项

**研究推导，待复核。** 三维最近邻零场球面，任意固定整数 $N\ge3$，在偶周期磁化率端点先取原温度周期热力学极限，假设 W。两端和几何用[弱远腿的常数形状](horizon.md#结论)，内端有向外正则半径，向内只需 $3/2<\rho<2$ 的宽纪录。以下不使用角 Gram，也不要求二荷二点局部可积。

## 结论

用[三种外窗](crown.md)及其各自的 $\lambda$，$q=q_{2,r}\asymp1$。$V=-\mathrm i S(W)$，$B=-\mathrm i\bar S_i$，$H=B^2/(\alpha d_r)$，$F=V^2/(\lambda q)$，$|i|\le C r$，$\alpha=1/\sqrt2$。则
$$
   \boxed{\qquad
    a_r=\tfrac12\pi[F H],\qquad
         \liminf_r a_r\ge1,\qquad
    a_r\to1\ \text{若}\ \liminf_r\max(d_r,\lambda)>0 .
        \qquad}                                                      \tag{1}
$$
特别，取 $d_s/d_r$ 有正底且外两点相距 $s$ 级，则在分开外点的线性组合中可精确识别主项，见末节。第一式是相对单位中的单向界，未要求 $\lambda$ 有正底。$\lambda,d_r$ 同趋零时，余下的二次项系数在 (10) 写出。

## 需要的初始信息

可先按[一根弱腿连同真二荷](stiff.md#结论)取 $i/r\to x$ 的典型点列。若有多份实际远点，对各自的一次项同时选取。对指标 $i$ 移动 $O(r)$ 时，$\pi[FH]$ 一致只差 $o(1)$，由[单处移动](precision.md#真实单处系数的移动)的空带证明即可，那一步本来就对所有分量和宽纪录成立。因此只在这些典型点列上工作即够。固定一侧开盒，与 $x$ 由坐标面以正间隙分开。内磁列 $U$ 和沿有号报告的生成式 $P_L(w)$ 均如[单弱腿的逐步记录](single.md#逐步记录与一个单向界)。

保留以下插入及所有子词：
$$
                  1,\quad V,\ B,\ F,\ H,\quad VB,\ FB,\ VH,
                       \quad FH .
$$
前八份的初始各固定阶 Wick 张量都有强逼近。两份远词用[整张磁 Wick 平方和 (1)](traceclass.md#结论)，$VB,FB$ 在此式多留一枚普通内点槽，再用典型点选取及离盒间隙，见[典型位置](single.md#典型位置上的初始信息)。$VH$ 用[单弱腿与真二荷的强逼近](stiff.md#结论)。这些论证允许同侧开盒的有限并。

$FH$ 的零至二阶张量一致有界。前两阶由两团界和翻转。给出二阶时的近对控制。用 $A=S(W)$，$Z=\bar S_i$，$g=\pi[A Z]\to1$，$P=\pi[A^2Z^2]\asymp\lambda d_r$。令盒内两个磁点为 $j,k$，记
$$
        U'=\pi[AZ S_j\bar S_k],\qquad
        J=\pi[A^2Z^2 S_j\bar S_k].
$$
按[四标签三角 (2)](../../large-charge/labelexchange.md#三角不等式)，
$$
       |\sqrt{g J}-\sqrt{P U'}|^2
            \le \pi[A^2 Z\bar S_k]\,\pi[Z^2 A S_j]\lesssim P .
$$
末步分别用[两团上界](../onset/pin.md#结论)及[一近一远](../twoplane/regular.md#结论)。再用空背景的四标签式，$|\sqrt{U'}-\sqrt{g K(j,k)}|\lesssim1$。故 $|J/P-K(j,k)|\lesssim 1+\sqrt{K(j,k)}$，在格胞的平方积分有界。其它符号选择由总荷决定。由此可用[有限插入的全阶界](../forecast/signal.md#允许有限枚插入)，两枚二次词分别以 $1-\tau F,1-\tau H$ 作实一次因子分解。可逐步选取有号报告记录，仅对 $FH$ 保留各固定阶的界，对其余各词保留强误差消失。

## 有号记录下的实不等式

按参考的两根零方向 $V,B$ 的均值和到内列的行置
$$
       X=m_X+x_1(w),\qquad Y=m_Y+y_1(w).
$$
$x_1,y_1$ 为实线性式。两根腿在参考中的自配分别记 $-\eta,-\delta$，互配记 $-c$，均有 $\eta,\delta,c\ge0$。初始 $\eta=\delta=0,\ c\to1$。令
$$
 \begin{aligned}
    R_*&=(X^2-\eta)(Y^2-\delta)-4cXY+2c^2,\\
    \Delta&= P_{FH}-R_* .
 \end{aligned}
$$
各次选取后，任意有限个范数有界的确定测试方向上抽取全部固定系数极限。$P_{FH}$ 次数至多四，由[逐根的有号相邻商](leading.md#一条正射线)及[不同点标签](crown.md#报告后的点标签)。可加两种非负磁窗保证各前段生成式不恒零，在记录律中按实解析性删去例外集。其余词都按参考缩并，特别
$$
  P_{VB}=XY-c,\quad
  P_{FB}=(X^2-\eta)Y-2cX,\quad P_{VH}=X(Y^2-\delta)-2cY .
$$
固定一枚 $V$ 和一枚 $B$，对余下两枚作 Rayleigh 比较。归一因子恰相消，得到 $P_{FB}P_{VH}\ge P_{VB}P_{FH}$。展开为
$$
    \boxed{\quad
      (XY-c)\Delta\le
                c[(X^2+\eta)(Y^2+\delta)-2cXY+2c^2].
            \quad}                                                   \tag{2}
$$
在 $H$ 的两条实际腿作背景时，对两枚 $V$ 另有
$$
       \boxed{\quad
     [X(Y^2-\delta)-2cY]^2
            \ge r_V(Y^2-\delta)(R_*+\Delta),
          \qquad r_V=\lim\lambda q .
            \quad}                                                   \tag{3}
$$
对换 $V,B$ 有同样式子，$r_B=\lim\alpha d_r$。各极限沿进一步子列取。$0\le r_V,r_B\le1$ 来自[一访矩阵](../traceaxis/active.md#一访的矩阵)作用于归一正窗和两个分离体窗，或两枚同号标签的 Rayleigh。

## 最高偏差与二次项

沿有限步保持所有确定方向上的四次偏差为零。确实 (2) 的六次部分给
$$
                       x_1(w)y_1(w)\Delta_4(w)\le0 .
$$
初始时 $\Delta_4$ 在两号磁测试上双次数为 $(2,2)$，而 $x_1,y_1$ 分别只读异号的一组。因此对一组整体换号使左边变号，得到零。两根线性式可在固定有限维测试空间上要求独立，初始时取两种普通窗即可，以后由回归的可逆行变换保持。每次可加入两列对偶测试，当前行上的取值为 $(1,0),(0,1)$。每份固定报告下它们的范数可保持有界。

归纳时，取确定方向使 $x_1 y_1$ 有非零极限。[一步 Hermite 等式](../forecast/signal.md#恒等式)取新噪声零阶，给出乘本步归一因子 $\Lambda$ 后，四次偏差的均值是初端在回拉方向上的四次偏差，趋零。这份乘积有一致二阶界，且 $\Lambda\to1$ 依概率。按上述单向符号，四次偏差只能依概率趋零，见[保持三次偏差](single.md#保持三次偏差为零)的同一选取。其余确定方向以对偶测试作有限次插值。这里始终只需预先给定的有限或可数个方向；每一步可把以后要用的确定回拉列一并加入。于是 (2) 的五次项又迫使 $\Delta_3=0$。

四次项比较现在给
$$
                 x_1y_1\,\Delta_2\le c x_1^2 y_1^2 .
$$
在每个线性式的零超平面从两侧逼近可知 $\Delta_2=\sigma x_1 y_1$，$\sigma\le c$。再在 $X,Y$ 固定且 $XY\ne c$ 的实仿射空间上使用 (2)，余下一次部只依赖这两行。因此有
$$
                  \Delta=\sigma XY+L X+M Y+C,\qquad \sigma\le c .
                                                                    \tag{4}
$$

若 $r_V>0,\ \delta>0$，则
$$
                           |\sigma|\le 8c/r_V .                      \tag{5}
$$
为证，令 $P=Y^2-\delta$，(3) 作为 $X$ 的二次式给出
$$
   (1-r_V)P^2 X^2+
      [-4(1-r_V)cY-r_V(\sigma Y+L)]P X
            +4c^2Y^2+r_V\eta P^2-r_V(2c^2+M Y+C)P\ \ge\ 0.
$$
对 $P\ne0$ 作判别式后约去 $P^2$，再送 $Y\to\pm\sqrt\delta$，得
$$
       |4(1-r_V)cY+r_V(\sigma Y+L)|
                          \le4\sqrt{1-r_V}\,c|Y|.
$$
合并两号即得 (5)，$r_V=1$ 时直接用一次系数必为零。$r_B>0,\eta>0$ 时同理。

## 一个可保留均值的常数

下面将
$$
                             T=C+c\sigma                             \tag{6}
$$
与 $\sigma$ 一起从终步传到初始。因为各步的均值可变，不能直接把 $C$ 认作生成式在零点的系数。给出具体的一步计算。取对偶确定列 $u,v$，$x_1(u)=y_1(v)=1,\ y_1(u)=x_1(v)=0$，可先在末步选再逐步回拉。在逐格距的式子用
$$
 \begin{aligned}
     \widehat\sigma&=\partial_{u}\partial_v\Delta(0),\\
     \widehat T&=\Delta(0)-m_X\partial_u\Delta(0)-m_Y\partial_v\Delta(0)
                           +(m_X m_Y+c)\widehat\sigma .
 \end{aligned}                                                       \tag{7}
$$
极限恰为 (4)、(6) 的两系数。初末的对偶行均用本步自己的两根外腿，测试的回拉使对偶关系精确成立。

每一步对新标准高斯积分，以下撇号为新记录，记 $\xi_X=m'_X-m_X,\ \xi_Y=m'_Y-m_Y$。两者为有界方差的中心高斯，$\mathbb E \xi_X\xi_Y=c'-c$，直接由协方差更新公式。由一步 Hermite 等式有
$$
       E[\Lambda\widehat\sigma']=\widehat\sigma,\qquad
       E[\Lambda\widehat T']=\widehat T+o(1).                         \tag{8}
$$
说明次式中各项。零阶与单导数的均值都按回拉保持；$\xi_X\partial_{u'}\Delta'(0)$ 及 $\xi_Y\partial_{v'}\Delta'(0)$ 乘 $\Lambda$ 后的均值均为 $\widehat\sigma(c'-c)+o(1)$。确实以一步记号 $D_s$，第一项把初端的二导数作用于 $u$ 及 $D_s^\top D_s x_1^\top$；按 (4) 给 $\sigma\, y_1 D_s^\top D_s x_1^\top$，正是所述值，第二项同理。$\widehat\sigma'$ 与单个增量或两个增量的二次 Hermite 部分相乘，乘 $\Lambda$ 后均值趋零，分别用初端三、四次偏差在所需确定方向的消失。故 $m'_X m'_Y+c'$ 比初端多贡献 $2(c'-c)\widehat\sigma+o(1)$，抵消上述两项。每次用的额外测试列都是从固定报告及参考行算出的确定列。

(8) 意味着任意固定线性组合的上偏差可逐步保留，损失任小。具体乘 $\Lambda$ 后的 (7) 至少有一致的 $3/2$ 阶矩，由各导数乘 $\Lambda$ 后的二阶界及高斯增量的固定高矩即得。于是用[保持偏差的选取](../forecast/select.md#一步选取)，正部在任一固定截断外的代价以此矩界控制即可。其余同时要求的各阶有界性、四次偏差在指定列上的消失仍可保留。无需所有步骤的似然乘积一致可积。

## 令互配消失

按[一根弱腿的切断](single.md#切断互配)，在 $x$ 旁作多层报告，虚角以常数一和 $\mathcal G(\cdot-x)$ 配对。先固定球表送格距，再增加球数，末步有 $c\to0,\ \delta,\eta\to1$。若 $r_V$ 或 $r_B$ 有正底，按 (5)、(8) 可分别保留 $\sigma$ 的两个符号，故初始 $\sigma_0=0$。无此附加条件仍有 $\sigma_0\le0$。

对任意 $0<t<1$，在 (2) 分别取 $X=1,\ Y=\pm t$ 以及同时反号的两份值，并平均以去掉 (4) 的两项一次式。在 $0\le c<t/2$ 时得到
$$
                  |C|\le t|\sigma|+O(c/t).
$$
末步 $\delta,\eta$ 一致有界，故隐常数一致。因 $\sigma\le c$，有
$$
                           \pm T+2t\sigma\le O(c/t).
$$
用 (8) 分别保留这两份线性式，送球数趋无穷得到 $\pm T_0+2t\sigma_0\le0$。最后送 $t\downarrow0$ 得 $T_0=0$。初步均值为零、互配趋一，故
$$
                 \boxed{\qquad
                    2\lim a_r-2+\sigma_0=0,\qquad \sigma_0\le0 .
                      \qquad}                                      \tag{10}
$$
这证明 (1)。当两种真实单位同时趋零时，单用此法尚未排除严格负的 $\sigma_0$。

## 分离的两枚外点

若两外点相距 $s$ 级且 $d_s/d_r$ 有正底，对等权混合外窗 (1) 的 $\lambda$ 有正底。若 $d_s$ 有正底，同点的两份外窗也适用等式。若 $d_s\to0$，两份同点项本来就只占 $O(d_s)$ 的相对份额，按[两团上界](../onset/pin.md#结论)可直接舍去。故相减给
$$
          \boxed{\qquad
          \frac{\pi[z_a z_b\bar z_f^2]}{2G(0,a)G(0,b)}
                               \sim \frac{d_s}{d_r} ,
              \qquad |a-b|\asymp s,\quad \liminf d_s/d_r>0 .
            \qquad}                                                 \tag{11}
$$
这里 $f$ 是内尺度非负有界紧支概率密度，$\bar z_f$ 取格胞权；允许一枚内腿取 $O(r)$ 中的真点。用到[常数形状与点窗](horizon.md#结论)及外端分离 Wick 公式。若 $d_s/d_r\to0$，同一推导由 (1) 的首个单向界给出 (11) 中左边除以右边的上极限至多一，此时 $d_s\to0$。
