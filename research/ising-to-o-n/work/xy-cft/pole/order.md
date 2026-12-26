# 两端实重叠的饱和迫使有限距离的转移成比例

**条件推导，待复核。** 取三维最近邻零场自由 XY 的 $\beta_\chi$，假设磁场按方差定标有非零全格距极限。沿用[强首项](nested.md)的 $Z,Y$，记 $1<q< D_2=q+\alpha\le3/2$，$G(z,w)=|z-w|^{-q}$，$x=0,y=e_1$。用 $C$ 表连续分离核，其中 $2x$ 表 $Y(x)$，普通点名表 $Z$。设
$$
 \begin{split}
   D(H)&= C(2x-2y+H),\qquad D(z,w)=D(z-w),\\
   I(z)&=C(x+z-2y),\qquad H_1(w)=C(2x-y-w).
 \end{split}
$$
上述第一行单自变量是带号位置表，双自变量是其中一个偶极的简写。$D(\varnothing)=1$。$I,H_1$ 在 $\Omega=\{z:0<z_1<1\}$ 上连续且严格正，见[真二荷](harmonic.md)和[三点下界](../../embedding/association/harmonic-bridge.md#结论)。

两份独立副本都插入 $Y(x)\bar Y(y)$，用 $L$ 表示这一读数。记
$$
    U=(Z+Z')/\sqrt2,\quad V=(Z-Z')/(\mathrm i\sqrt2),\qquad
    Q=(Z\bar Z'+\bar Z Z')/2 .
$$
$L$ 本身只表示磁矩，不假定任意角函数上有正性。

## 局部有序与跨端假设

在[无穷远二荷的实重叠](../endpoint/order.md#结论)取有序的第二支。固定非负光滑概率窗 $f$，支于 $z_1>0$ 的紧集，$c>0$ 为该文 $X_0(f)$ 在二值奇变量上的投影系数。在当前有限两端内取
$$
 \begin{aligned}
     M_x&=\int Q(p)\,d\mu_x(p)
       =\frac{1}{c B}\int_0^B\!\!\int
           (s e^{-u})^q Q(x+s e^{-u}v) f(v)\,dv\,du,\\
     M_y&=\int Q(p)\,d\mu_y(p)
       =\frac{1}{c B}\int_0^B\!\!\int
           (t e^{-u})^q Q(y-t e^{-u}v) f(v)\,dv\,du .
 \end{aligned}                                                      \tag{1}
$$
先固定 $B$ 使 $s,t\to0$，最后送 $B\to\infty$。也允许在此顺序下选取聚值。**跨端饱和假设**为
$$
                           L(M_x M_y)\to1 .                         \tag{2}
$$
下文说明 $L(M_x^2),L(M_y^2)\to1$ 由局部有序自动成立。尚未从局部有序推出 (2)。

## 结论

在上述极限的任何共同聚点上，记 $a_0=\gamma/\sqrt{c_2}>0$ 为[真二荷降阶系数](lower.md#两种独立的内尺度)，置
$$
       B_x(w)= a_0\int |p-x|^{-D_2} D(p,w)\,d\mu_x(p),\qquad
       B_y(z)= a_0\int |p-y|^{-D_2} D(z,p)\,d\mu_y(p).
$$
这两式指相应积分的聚值。则有一个常数 $\lambda>0$ 使
$$
 \boxed{\qquad
          B_x(w)=\lambda H_1(w),\qquad B_y(z)=\lambda I(z)
                            \qquad (z,w\in\Omega).
        \qquad}                                                     \tag{3}
$$
这里允许用所有点的乘积紧性取聚点。证明只用 $D$，不先构造真三荷极限。特别地，若这两类平均换成归一三荷的转移读数，(3) 可用作[正交两端判据](../winding/rigid.md#连续极限)的直接输入。

## 局部偶次的分解

在任意互异的 $z,w\in\Omega$ 上，三个线性泛函
$$
           L,\qquad L_U=L(U_z\bar U_w\,\cdot),\qquad
                    L_V=L(V_z\bar V_w\,\cdot)
$$
对实重叠窗 $Q$ 的实多项式平方均非负，窗先避开 $z,w,x,y$。事实上在格点作双角代换 $\theta=\xi+\delta,\theta'=\xi-\delta$。两份端点源只在 $\xi$ 上，$U$ 的实色因子为 $\cos\delta$，$V$ 为 $\sin\delta$。边次数固定后 $\xi$ 的积分为定向数乘正常数，另一层按两色展开；给定 $\cos 2\delta$ 后，符号积分保留每色偶度的项，全部非负，见[带开迹的实重叠](../endpoint/signed.md)。无 $U,V$ 的情形同样成立。

对固定窗口过格距极限，直接展开普通端。每层用[背景配对](../../embedding/association/harmonic-chart.md#背景下的配对)，在避开端点的紧集上，背景一对额外腿的读数至多为 $C(1+G(i,j))$，见[带背景的费用](../endpoint/insert.md#带背景的费用)。两层相乘可用 Cauchy 积分，各层内一枚标签只占用一次，$2q<3$。原格沿增大半径用正规变化取略大于 $q$ 的可积幂包络；固定 $z,w$ 分离，窗避开它们，故同址项亦可去掉后取极限。得到以上正性。

对 $L_*$ 取上述任一项，有
$$
   L_*\big((M_i^2-1)^2\big)\longrightarrow0
        \qquad(i=x,y).                                              \tag{4}
$$
先看固定 $B$ 和 $i=x$ 的二、四次幂。对内窗各腿的复符号逐项展开，内表中性时，每层用[强中性首项 (3)](nested.md#结论)。只要外词全在 $x$ 的一侧即可直接配对。下文的 $z,w$ 暂限 $0<z_1,w_1<1$，故对 $x,y$ 两端都成立。单用 $L$ 时无需此限制。两层相乘给出相应无穷远重叠矩乘 $L_*(1)$。

若内表不平衡，某一层内正腿比负腿多偶数 $k\ge2$，负腿数记为 $b$。两层分别用[不平衡次数界 (5)](../endpoint/order.md#偶次磁窗的混合)，上界为
$$
        C_B s^{k\alpha-bq},\qquad C_B s^{-D_2-q-bq}.
$$
该处的证明也适用于固定的 $x,y,z,w$。确实第一层在两端背景上把内正腿、内负腿分别赋 $s^\alpha,s^{-D_2}$，全体远处普通腿赋一。第二层把两端的同点双腿连同真实伙伴成组，若不相连，$x$ 组至多付 $C_B s^{-D_2-q}$，$y$ 组付常数；若两端相连一条，合并后所含的一对额外普通腿可用同一背景配对，至多付 $C_B s^{-D_2}$ 或近对的 $G$ 项；若相连两条则直接付一。余下至多 $b$ 条内短边。外部插入 $U_z\bar U_w$ 的两项交叉物理荷允许两层外表各自不平衡，分组只要求与内表合并后平衡。乘回内窗单位得 $O_B(s^{(k-1)D_2-q})=o(1)$。固定 $B$ 时删去内窗相撞的误差，仍用两层背景配对，前后两层 $s^\alpha,s^{-D_2}$ 的次数恰抵消所乘单位，故有上段的可积包络。

最后令 $B\to\infty$。无穷远的平均由[奇不变投影](../endpoint/order.md#奇子空间)在二阶趋向二值变量。更高固定阶矩由平稳性和 Jensen 一致有界，故四阶也收敛。得 (4)。

## 用两个平方代替有号端

记 $B(z,w)=U_z\bar U_w-V_z\bar V_w$，$A(z,w)=U_z\bar U_w+V_z\bar V_w$。置
$$
 \begin{split}
     S(z,w)&=L\big(A(z,w)(1-M_x M_y)\big),\\
     T(z,w)&=L\big(4Q_z Q_w(1-M_x M_y)\big),\\
     J(z,w)&=L\big(B(z,w)(M_x-M_y)\big).
 \end{split}
$$
则
$$
      S(z,w)\ge |J(z,w)|-o(1),\qquad
                 T\longrightarrow0\quad\text{在分离窗积分下}.        \tag{5}
$$
事实上 $L_U,L_V$ 上可用 Cauchy。由 (4)，对各自读数，
$$
     (1\pm M_x)^2(1\mp M_y)^2
                  \quad\text{可换成}\quad
                4(1-M_xM_y\pm(M_x-M_y))
$$
且误差趋零。每次对一端的 $M_i^2-1$ 应用 Cauchy，另一端最高只用四阶矩，无须同时处理两端的奇词。对 $L_U$ 取上下两号，对 $L_V$ 取相反号，利用平方非负即得第一式。对 $L$ 本身，(2)、(4) 给 $L((1-M_x M_y)^2)\to0$，由 Cauchy 得第二式。这里的两枚 $Q$ 须先以有界密度在分离小窗上积分，二次范数由 $2q<3$ 及背景配对控制，没有对单个点的 $Q$ 取平方范数。对任一分离的 $z,w$ 紧集，第一式的误差可取一致，因 (4) 证明中可积支配及分离收敛均一致。

## 保留近对角的单奇项

取 $z,w$ 在同一分离端点的紧集中，允许两者任意接近。记 $g=G(z,w)$。有
$$
     \left| T(z,w)-g\big(S(z,w)+S(w,z)\big)\right|\le C+o(1)g^2 .
                                                                    \tag{6}
$$
这里常数不依赖 $B$。说明带 $M_x M_y$ 的项。设 $p$ 在 $x$ 端、$u$ 在 $y$ 端，$r=|p-x|,l=|u-y|$，与符号相适应置
$$
           A_{+}=p-u,\quad A_-=-A_+,\quad
           a_+=(rl)^\alpha,\quad a_-=(rl)^{-D_2}.
$$
由[有向核估计 (2)](anchor.md#同时保留两处增益)及[六点交换](interval.md#四个窄团的相对误差)，
$$
 \begin{aligned}
     D(A_\pm)&\lesssim a_\pm,\qquad D(z,w)=g+O(1),\\
     D(A_\pm+z-w)&=g D(A_\pm)+O(a_\pm).
 \end{aligned}                                                      \tag{7}
$$
第一行的 $g$ 主项先从 $D$ 换到一荷背景，再从一荷换到零，见[背景差 (1)](../winding/rigid.md#背景差只付两条转移腿)。第二行用背景 $2x-2y$ 中的差向交换，误差除 $D(A_\pm)(D(z,w)-g)$ 外至多是 $D(p,w)D(z,u)$ 或 $D(u,w)D(z,p)$。普通探针在固定紧集内时，$D(p,w)\lesssim r^\alpha$，$D(z,p)\lesssim r^{-D_2}$，在 $y$ 端反向。这些单端估计直接用同一六点式以及[一对近腿](history.md#结论)，逐个固定几何送格距；例如 $D(p,w)$ 中的四点项有近对 $x+p$，而 $D(z,p)$ 中的四点项至多 $O(r^{-q})$。

在 $M_x M_y$ 中按两端 $Q$ 的符号分组。若两符号相反，$A(z,w)$ 的两项分别给
$$
           D(A_\pm+z-w)D(A_\mp),\qquad
                        D(A_\pm)D(A_\mp+z-w).
$$
$4Q_zQ_w$ 的平衡项为 $D(A_\pm+z-w)D(A_\mp+w-z)$ 及交换 $z,w$ 的一项。按 (7) 展开，二次和一次的 $g$ 项与 (6) 左式相抵，除去 $-2g^2D(A_+)D(A_-)$ 的二次修正。乘积误差至多 $C(rl)^{-q}$。两符号相同时只有 $4Q_zQ_w$ 有贡献，含
$$
                 D(p+u-z-w)D(z+w-p-u).
$$
各层用背景配对，一致至多 $C(rl)^{-q}$，无需 $z,w$ 分离。全部乘积误差对 $\mu_x\mu_y$ 积分有界，因为 $\int r^{-q}d\mu_x$ 和 $\int l^{-q}d\mu_y$ 为定值。没有 $M_x M_y$ 的项同样展开，故二次修正合为 $-2g^2 L(1-M_x M_y)$，由 (2) 即得 (6)。

## 由近对角推整片

$B_x,B_y$ 的积分在紧集上一致有界且等度连续。以第一项为例，要控制 $r^{-\alpha}D(p,w)$。在隔开 $x$ 与 $y,w$ 的固定正间隙平面上，$r^{-\alpha}Y(x)Z(p)$ 的反射平方范数有界，由 (7) 中跨两端的正方向界用在 $p$ 及其镜像即得。另一侧的 $Y(y)Z(w)$ 在反射范数中连续，来自分离联合矩连续性。故聚点可取局部一致。又由[反号强降阶 (3)](lower.md#两种独立的内尺度)，
$$
   r^{D_2}D(z,p)\to a_0 I(z),\qquad
   l^{D_2}D(u,w)\to a_0 H_1(w).
$$
两式均在紧集上一致。在 $L(B(z,w)Q_p)$ 中配平两层，只剩 $D(z,p)D(p,w)$。于是
$$
          J(z,w)\longrightarrow I(z) B_x(w)-B_y(z)H_1(w).
$$
在 (6) 中用 (5)，对 $z,w$ 的分离小窗取非负平均，先送所述极限再收缩两窗，得到
$$
        |I(z)B_x(w)-B_y(z)H_1(w)|\le C |z-w|^q .
$$
对紧集内两点用第三个共同的邻点，除以 $I,H_1$ 的正下界，得到 $B_x/H_1$ 及 $B_y/I$ 的振荡均至多为距离的 $q$ 次幂乘常数。$q>1$，将任意小线段等分求和得到两者局部常数且相等。连通性给 (3)。

## 饱和时系数严格正

固定内点 $w$。对中心在 $y$、半径为 $l$ 的厚壳 $E_l$，用[一壳平均的末式 (3)](../endpoint/shell.md#在一个壳上求和)，交换两端并转置 $D$，有
$$
     D(p,E_l)\,D(E_l,w)\lesssim l^{-q}D(p,w).
$$
此处取格点壳上的独立均匀平均再送分离极限；$p,w$ 为固定壳外点，不要求它们在同一半径。反号降阶给 $D(E_l,w)\gtrsim_w l^{-D_2}$，所以 $D(p,E_l)\lesssim_w l^\alpha D(p,w)$。同样对固定形状的光滑概率窗成立，因该窗受某固定倍厚壳的均匀概率乘常数控制。

对 (1) 中 $y$ 侧的每一壳用此式，结合 $D(u,p)\lesssim (rl)^{-D_2}$，得
$$
 \begin{aligned}
  L(M_x M_y)&=\tfrac12\iint D(p,u)D(u,p)\,d\mu_x(p)d\mu_y(u)\\
     &\lesssim_w \int |p-x|^{-D_2}D(p,w)\,d\mu_x(p).
 \end{aligned}
$$
常数独立于 $B,s,t$，因 $q+\alpha-D_2=0$。故 (2) 推出 $B_x(w)>0$，特别 $\lambda>0$。
