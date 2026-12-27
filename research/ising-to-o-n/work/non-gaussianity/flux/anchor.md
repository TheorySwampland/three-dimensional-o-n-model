# 一枚方差有界的外窗在真二荷处留下完整平方

**研究推导，待复核。** 采用[三次表](triple.md#输入和结论)的全部假设及记号，特别是三维最近邻零场 $N=3,4$、偶周期磁化率端点原温度的周期热力学极限、W 和已选的有效图列 $q$。给外窗增加一项假设
$$
                         \langle |S_W|^2\rangle_q=O(1).
$$
外窗仍可在知道 $q$ 后选择，亦可位于旧路走过的一侧。这里只在测量区要求有效。在 $D$ 中任一内紧盒上有
$$
  \boxed{\qquad
       \frac{\langle S_W^2\bar S_j^2\rangle_q}{2d}
                        -\alpha h_s(j)^2\longrightarrow0
                          \quad\text{依格胞测度}. \qquad}            \tag{1}
$$
这里 $d=b_s/g_s$ 可以趋零。更一般地，另给任意非负弱端 $S_P$，$\langle S_P\bar S_f\rangle_q=1$，不要求它自己的方差有界。写 $h_{P,s}(j)=\langle S_P\bar S_j\rangle_q$。则
$$
  \boxed{\qquad
       \frac{\langle S_P S_W\bar S_j^2\rangle_q}{2d}
               -\alpha h_{P,s}(j)h_s(j)\longrightarrow0
                          \quad\text{依格胞测度}. \qquad}            \tag{2}
$$
以下用一份实根测试在两个相邻的根区间取得相反的界。未断言 (1)、(2) 的乘积在空间一次范数收敛。

## 初始的四次式只差常数

沿子列取几乎处处收敛，取 $h$ 的 Lebesgue 点 $x$ 和三次表所给的点列 $j/s\to x$，要求 $c=h(x)$。有
$$
       0\le A_s=\langle V^2 H\rangle_q
                 \le \frac{2\langle S_W S_f\bar S_j^2\rangle_q^2}
                          {\alpha d\langle S_f^2\bar S_j^2\rangle_q}.
$$
这是[一访的相对方向 (7)](../traceaxis/active.md#只需二荷探针的相对方向)。由有效图上 $f$ 的单点二荷式与 $\beta_s(j)\to 2c$，右边有界，且 $c=0$ 时趋零。以下取 $c>0$，沿子列令 $A_s\to A_*$。目标为 $A_*=2c^2$。

在与 $x$ 有正法向间隙的测量区只保留 $h_s\le M$，$M>2c$ 固定，令 $X,Y$ 如[三次表](triple.md#输入和结论)。在一侧靠近 $x$ 的小盒上可以使这两行的范数均有正底，因 $h_s\to h$ 一次强收敛而 $x$ 是 Lebesgue 点。二者分别只读一类坐标，故可独立地调节。必要时先扩大测量区。对任意有限批二阶范数有界的方向，包括随格距变化的列，以下等号按固定各阶方向导数的极限计算：
$$
   P_V=X,\quad P_B=Y,\quad P_{VB}=XY-c,\quad P_H=Y^2,\quad
              P_{VH}=XY^2-2cY,\qquad P_{V^2}=X^2 .                \tag{3}
$$
前五式由[实根下界 (3)](../frame/intercept.md#只用两个测量行)与[三次表 (1)](triple.md#输入和结论)给出。

说明最后一式。对非负密度一致有界的内窗 $u$，有
$$
           \langle S_W^2\bar S_u^2\rangle_q
                      =2\langle S_W\bar S_u\rangle_q^2+o(1).
$$
若右侧交叉趋零，用普通配对上界。否则 $u$ 的方差有正底，由外窗方差有界及 Cauchy。内窗的四阶亏损趋零，由[分离角词 (1)](../frame/chamber.md#结论)及 W，允许按格点另选。故对 $u$ 的局部亏损 $d_{W|u}$ 有 $d_{W|u}\le\sqrt{\Delta(u)}$，用[交错的首根界](../spur/lock.md#条件期望)。[同号定向 (1)](../frame/orient.md#结论)给所需结论，正是在这里使用了外窗方差。对二阶密度一致有界的方向先截去过大值，因 $h_s\le M$，按普通配对截掉部分的交叉趋零。极化得到二阶项。

给出其余次数的理由。对
$$
       (P_V,P_{V^2}),\qquad (P_{VB},P_{V^2B}),\qquad
                                    (P_{VH},P_{V^2 H})
$$
都是同一实稳定表再添一枚 $V$。已知表在给定方向上的次数分别为一、二、三，且可在辅助方向使最高系数有正底。由[相邻商的次数](../harmonic/roottest.md#沿短步的次数与界)，相应的后一表至多为二、三、四次。此处只用该证明第一段的方向部分。所需从零到该次数的方向上界，只有普通腿时按普通配对，含一枚 $B$ 时另用 $h_s(j)$ 有界及法向间隙。含 $H$ 时同[负腿逐一抽对](triple.md#有共同符号的原始矩)，最后两枚正腿若都是 $W$ 就只付 $A_s$，其余情形仍用该文两项界。提出的每个普通二点按截断的 $h_s$ 或 $K_q$ 的算子范数计。原协方差的 Wick 收缩也有界。这就补完 (3)。

沿实源用三份 Rayleigh 比较
$$
 \begin{aligned}
        P_{VB} P_{V^2}&\ge P_V P_{V^2 B},\\
        P_{V^2 B} P_{VH}&\ge P_{VB}P_{V^2H},\\
        P_{VH}^2&\ge P_H P_{V^2H}.
 \end{aligned}
$$
分别用 $V,VB,B^2$ 作背景，实际的 $\alpha d$ 均在取限前约去。第一行的四次项随第二组磁坐标整体翻号而变号，故 $[P_{V^2B}]_3=X^2Y$。第二行的六次项同理给 $[P_{V^2H}]_4=X^2Y^2$，用到 $P_{V^2H}$ 四次项的双次数为 $(2,2)$。最后一行在 $Y\ne0$ 处给
$$
                        P_{V^2H}\le (XY-2c)^2 .
$$
余下的二次差随一组坐标翻号，故只能为零；奇次项由总翻转消失。因此
$$
                     P_{V^2H}=X^2Y^2-4cXY+A_* .                   \tag{4}
$$
这些论证可在任意有限批方向上同时加入两个槽投影和辅助方向，再用多项式恒等式，故没有在 $X=0$ 或 $Y=0$ 处直接除零。

## 在两根之间及外面分别测量

用[实根测试 (1)–(3)](../harmonic/roottest.md#设定)，已知表为 $P_{VH}$，未知表为 $P_{V^2H}$。已知表的整张平方和收敛及共同阶乘界由[三次表 (1)](triple.md#输入和结论)给出，未知表的方向要求已在上节核对。原协方差 $A$ 满足该文误差球条件，由[当前图的核上界](../frame/baseline.md#在只加一种荷的实源处归一)。实稳定插入 $H$ 为两枚同号标签除以正常数。测量用[实锥](../blocktilt/boost.md#实锥)容许的逐点报告 $\mathcal B=2^{-1/2}(c_x,-c_y)$。令 $R$ 为 $X,Y$ 的两行，
$$
       \Gamma=I+\mathcal B A\mathcal B^\top,\qquad
       R\mathcal B^\top\Gamma^{-1}\mathcal B R^\top
                  =\begin{pmatrix}\eta&-m\\-m&\delta\end{pmatrix}.
$$
先取 $\Gamma$ 有统一正底、$\delta>0$、$a=c-m>0$，均与零保持正间隙的固定设计。以更新后的均值仍记 $X,Y$，实根测试读出的两式为
$$
 \begin{aligned}
       p&=X(Y^2-\delta)-2aY,\\
       T&=(X^2-\eta)(Y^2-\delta)-4aXY+2m^2-4cm+A_* .
 \end{aligned}                                                     \tag{5}
$$
这是把 (3)、(4) 作负协方差的 Wick 收缩，特别 $XY$ 收缩后为 $XY+m$。第二式指实根测试中的**期望**，不对逐个报告值断言。

取 $u>0,\ u\ne1$ 固定，令
$$
               Y=\sqrt{u\delta},\qquad X=2aY/(Y^2-\delta).
$$
使回归后的两行等于这两个值，只需取对报告均值的仿射磁源位移。两行有共同有界的右逆，因为原两行各有范数正底且在不同槽，回归右乘的矩阵有有界逆 $I+\mathcal B^\top\mathcal B A$。此时 $p=0$，且
$$
            \partial_X p=\delta(u-1),\qquad
            \partial_Y p=2a(u+1)/(u-1).
$$
沿一根非负源方向，可使 $\partial p$ 的符号为 $-\operatorname{sgn}(u-1)$ 且远离零。确实在报告的同侧、离 $x$ 更近而仍有正间隙的一个小盒上，取第二槽单位质量窗，只用保留网。原斜率 $Y'$ 可取任意大的负值，因 $G(x-z)$ 在 $x$ 附近趋无穷，$X'=0$。两个回归修正均有界，因小盒与报告支撑有固定间隙，列在报告上的卷积二阶范数有界。足够小的固定小盒仍保留正比例体积，由 $M>2c$ 及 Lebesgue 点性质。此处可将辅助小盒在报告矩阵上置零。故按实根测试，有
$$
 \boxed{\quad
       A_*-4cm+2m^2-\eta\delta(u-1)-4a^2\frac{u}{u-1}
             \begin{cases}
                      {}\ge0 & (u<1),\\
                      {}\le0 & (u>1).
             \end{cases}
        \quad}                                                     \tag{6}
$$
各式取设计参数的格距极限；固定设计时可在格上以实际的 $\eta,\delta,m$ 精确取根。式 (4) 是对所有有界列成立的方向式，故允许实根测试所需的回拉。

## 保持两份自配有界

用[互离球及秩一反演](../harmonic/shell.md#在一侧选许多球)的几何，每个球在 $x$ 的同一侧。先固定 $b>0$，取 $n$ 个球，各球概率密度之和为 $\chi$，令
$$
       \gamma=b/n,\qquad c_x=\sqrt{\gamma\chi},\qquad
            c_y=\sqrt{\gamma\chi}/G(x-\cdot) .
$$
当 $n$ 大时，$\Gamma$ 有正底。按[球间比较](../frame/fan.md#相隔很远的尺度)，在 $L^2(\chi\,dz)$ 的写法下它为 $I+(\gamma/2)\mathbf1\otimes\mathbf1+O_{\rm op}(\gamma)$。可要求每个球上 $h$ 与常数 $c$ 的一次平均差小于 $n^{-2}$，同时保留原来的核比较，因为球体积和到 $x$ 的距离三次方可比。只用保留网时，将上述表示压到该子网。每个固定 $n$ 后送格距，$h_s\to h$ 一次强收敛，故被删体积在 $\chi$ 权下至多 $O_M(n^{-1})$。保留处 $h_s$ 有界，所以
$$
                \limsup_s\int_{\{h_s\le M\}}\chi |h_s-c|^2
                                              \lesssim_M n^{-1}.
$$
格上压缩前的算子误差仍为 $O(\gamma)+o_s(1)$，先截掉对角的行和再用分离核收敛，固定 $n$ 的密度有界。两行在这份报告中的向量因此为 $-\sqrt{\gamma/2}\,c$ 与 $\sqrt{\gamma/2}$ 的常数列，误差在先格距后 $n\to\infty$ 的二阶范数趋零。秩一反演给
$$
        (\eta,\delta,m)\longrightarrow
                 (c^2,1,c)\,\frac{b}{2+b}.
$$
固定 $b$ 时所需 $a,\delta$ 均有正底。故先在 (6) 用上述极限，再令 $b\to\infty$，最后从两侧令 $u\to1$。上、下界合给 $A_*=2c^2$，证明 (1)。

## 第二根可以任意弱

在 $B_j(k,l)=\langle S_kS_l\bar S_j^2\rangle_q/(2d)$ 上，以 $f$ 为参考窗，$W$ 为目标窗。由 (1)、[弱端一访](../frame/restart.md#结论)及分离角词，
$$
           \frac{B_j(f,W)}{B_j(f,f)}-\frac{h_s(j)}{K(j,f)}
                      \to0,\qquad
           \left(\frac{B_j(f,W)}{B_j(f,f)}\right)^2
                     -\frac{B_j(W,W)}{B_j(f,f)}\to0
$$
依测度成立，分母有正底。应用[相对方向 (7)](../traceaxis/active.md#只需二荷探针的相对方向)，前一比值在 $B_j(P,W)/B_j(P,f)$ 上仍适用，若分母为零则分子也为零。$B_j(P,f)$ 一致可积，由同一弱端一访式对 $P$ 的版本给出 (2)。
