# 全分量的极点尺度磁预测

**研究推导，待复核。** 在 [W 和可积二荷纪录](../continuation/weight/README.md#临界设定与量词) 下，对每个固定有限 $N\ge3$，将[振幅预测](../continuation/weight/apply.md)、[条件谱律](../continuation/weight/law.md)及[多块同时加场](../continuation/weight/joint.md)的范围推进到
$$
                      t\to\infty,\qquad t d^{1/4}=O(1).
$$
这去掉了高分量在[普通桥亲和度 (10)](../continuation/space/pole.md#二访的常数与临界应用)中的附加尺度条件。证明只用匹配张量窗，得到实部和虚部的全部固定次矩预测。这里的带场结论是对零场 Wick 反设的限制，尚未推出零场四阶亏损有正底。

## 有限图上的命题

取一列有限零场铁磁球面图，固定分量数，允许逐点确定的半径，已含入实际自旋 $s_i$。取非负窗 $f,v$，均可随图改变。写
$$
 \begin{gathered}
 M_b=\sqrt2\sum_i f_i s_i^b,\qquad \mathbb E M_1^2=1,\qquad
 d=1-\mathbb E M_1^4/3,\qquad
 Q=\sum_i v_i(s_i^1+\mathrm i s_i^2)^2,\\
 B=\mathbb E[M_1^2\Re Q],\qquad J=\operatorname{Cov}(M_1^2,(\Re Q)^2).
 \end{gathered}
$$
$\mathbb E$ 为零场期望。假设某个 $a>0$ 有
$$
        \sup\mathbb E e^{a|Q|}<\infty,\qquad
                         B\longrightarrow1,\qquad J\longrightarrow2 .
$$
令 $\varepsilon\downarrow0$ 满足 $d=O(\varepsilon^4)$，固定 $s>0$，以 $\mathbb E_t$ 表在原图乘 $e^{t M_1}$ 归一后的期望，$t=s/\varepsilon$。则
$$
 \boxed{\qquad
   \frac{Q}t-\frac{tB}2-(M_1-t)-\mathrm i M_2
           \longrightarrow 0
                  \quad\text{于每个固定的 }L^p(\mathbb P_t),\ p<\infty .
       \qquad}                                                       \tag{1}
$$
任意固定 $b>0$ 乘左边的模再取指数，期望也趋于一。这里保留的是各图自己的 $B$，不要求 $t(B-1)\to0$。

## 小势和根的扇区

以下只在前两色上计算。令 $e=(1,0)^{\mathsf T}$，引入实矩阵和实读数
$$
 A_\theta=
 \begin{pmatrix}
 \cos 2\theta&\sin 2\theta\\
 \sin 2\theta&-\cos 2\theta
 \end{pmatrix},\qquad
 Q_\theta=\Re(e^{-2\mathrm i\theta}Q).
$$
$Q_\theta$ 是以 $A_\theta$ 作矩阵的真平方和。把原律乘 $e^{hQ_\theta}$ 归一，记为 $\mathbb E_{h,\theta}$。写 $M=(M_1,M_2)^{\mathsf T}$ 及 $V(h,\theta)=\mathbb E_{h,\theta} MM^{\mathsf T}$。在固定的零点邻域有一致展开
$$
         V(h,\theta)=I+hB A_\theta+\tfrac12h^2 J I+O(|h|^3).      \tag{2}
$$
确实 $Q_0$ 对两轴交换变号，$Q_0^2$ 不变，两者对单独翻号均不变。再同时转动两轴即得系数。由小指数矩和磁次高斯界，分子、分母对复 $h$ 在某个共同圆盘上一致有界，分母在缩小的圆盘上离零。

所用磁次高斯界见 [D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2)，应用于未加势的非负权磁窗。加势后需用更强的[实锥无零性](../../continuity/cone-source.md#实铁磁图)。具体地，$h\ge0$ 时以 $\theta$ 方向为第一轴，$hQ_\theta$ 等于常数减去非负横向二次型，正交的第二轴系数为 $2hv_i$，其余各轴系数为 $hv_i$。故 $\mathbb E_{h,\theta}e^{r M_1}$ 在
$$
             |\Re r|\cos\theta>|\Im r|\,|\sin\theta|
$$
无零。用 $f\ge0$，零权可由 Hurwitz 逼近，负实部用偶性。此处只取 $|\theta|\le\theta_0<\pi/8$，$\theta_0>0$ 固定。按 $r^2/2$ 作亏格零分解，在 $h=\varepsilon u$、$u\ge0$ 时有
$$
 \begin{aligned}
 F_\varepsilon(z,u,\theta)
  &:=\mathbb E_{\varepsilon u,\theta}
          e^{\sqrt{2z}\,M_1/\varepsilon}
           \exp\{-z V_{11}(\varepsilon u,\theta)/\varepsilon^2\}\\
  &=\prod_j(1+c_j z)e^{-c_j z},\qquad |\arg c_j|\le 2|\theta|.
 \end{aligned}                                                       \tag{3}
$$
每图磁窗有界，未扣二次项时关于 $z$ 的阶至多 $1/2$，系数实，非实根成共轭对。取 $\theta=0$ 时 $c_j$ 全正。记
$$
 L_\varepsilon=\log F_\varepsilon,\qquad
 D_{m,\varepsilon}(u,\theta)=\sum_j c_j^m,\qquad m\ge2 ,
$$
对数在正轴取实值。从 (3) 也可用 $(-1)^{m-1}m[z^m]L_\varepsilon$ 定义幂和。

## 控制缩放后的根

对 $z>0$，
$$
        \log |1+cz|-z\Re c\le
             -c_0\min(|cz|^2,|cz|)
                       \qquad(|\arg c|\le2\theta_0).                \tag{4}
$$
事实上 $|1+w|^2=1+2\Re w+|w|^2<e^{2\Re w}$，因 $\Re(w^2)\ge |w|^2\cos(4\theta_0)>0$。零点和无穷处用展开，中间取紧集。

另一侧只需[一访的亲和度界](../continuation/space/pole.md#一访的损失)。用 $t=\sqrt{2z}/\varepsilon$，由该文 (2) 首行及第二轴翻号，
$$
       |\mathbb E_t Q_\theta-t^2 B\cos(2\theta)/2|
                    \le C t^3\sqrt d.                              \tag{5}
$$
对每个固定 $z>0$，$t\sqrt d\to0$，且 (5) 的常数可与 $z$ 无关。$u=0$ 时 $\sum c_j^2=d/\varepsilon^4=O(1)$，故 $L_\varepsilon(z,0,\theta)\ge-C z^2$。在 $\mathbb P_t$ 下对 $e^{\varepsilon u Q_\theta}$ 用 Jensen，得
$$
 \begin{aligned}
 L_\varepsilon(z,u,\theta)
   &\ge L_\varepsilon(z,0,\theta)
          +\varepsilon u\,\mathbb E_t Q_\theta
          -\log\mathbb E e^{\varepsilon u Q_\theta}
          -z\,[V_{11}(\varepsilon u,\theta)-1]/\varepsilon^2 .
 \end{aligned}
$$
(2)、(5) 使右边在有界的非负 $u$ 区间一致有下界。代入 (4) 的 $z=1$，先得每根有界，再得
$$
               \sum_j |c_j|^2\le C_U
                \quad(0\le u\le U,\ |\theta|\le\theta_0).           \tag{6}
$$

## 复参数上的正规性

在每个固定 $m$，$D_{m,\varepsilon}$ 等于 $\varepsilon^{-2m}$ 乘未缩放磁窗对数矩母函数的相应系数。后者是 $h=\varepsilon u$ 的解析函数，在固定小圆盘上一致有界。这里用 (2) 同一指数矩论证，磁源也取小圆盘。其 $h^j$ 系数是 $\cos 2\theta,\sin 2\theta$ 的 $j$ 次齐次多项式。故按 $u$ 在零点截到 $2m$ 次，在每个固定紧集上误差 $O_m(\varepsilon)$，常数允许依赖紧集。截断项在 $0\le u\le1$、$|\theta|\le\theta_0$ 上有界，由 (6) 即得。有限维空间上取这个矩形的上确界已是范数，可对所有 $m$ 共同抽列，使
$$
        D_{m,\varepsilon}\longrightarrow D_m(u,\theta)
$$
在 $u$ 的复紧集及实角度上一致。极限在 $u$ 上为次数至多 $2m$ 的多项式。这里和下文超出扇区时，左边用对数在 $z=0$ 处的系数定义。

还要把 (3) 本身延拓至复 $u$ 紧集并保留任意阶导数。为此记
$$
 A_m(h,\theta)=[y^m]\,
     \mathbb E_{h,\theta} e^{\sqrt{2y}M_1}\, e^{-y V_{11}(h,\theta)} .
$$
取固定充分小 $r>0$。由小指数矩、Cauchy–Schwarz 和磁次高斯界，$|h|\le r$ 时提取系数以前的整个式子模至多 $C e^{C|y|}$。在 $|y|=m$ 上估计得
$$
                  |A_m(h,\theta)|\le(C/m)^m\qquad(m\ge1).
$$
因此 $[z^m]F_\varepsilon=\varepsilon^{-2m} A_m(\varepsilon u,\theta)$ 按 $u$ 截至 $2m$ 次的误差，在任意 $|u|\le U$、$U\ge1$ 上至多为 $\varepsilon(C_U/m)^m$，只要 $\varepsilon U\le r/2$。另一方面，由 (3)、(6) 及 $|(1+w)e^{-w}|\le e^{|w|^2/2}$，在 $0\le u\le1$、$|\theta|\le\theta_0$ 上有 $|F_\varepsilon|\le e^{C|z|^2}$，故由半径 $\sqrt m$ 的圆，
$$
        |[z^m]F_\varepsilon|\le (C/\sqrt m)^m .
$$
对 $u$ 的截断多项式在 $[0,1]$ 上取 $2m+1$ 个等距点插值。在 $|u|\le U$ 的放大因子至多
$$
               (1+U)^{2m}(2m)^{2m}
                     \sum_{j=0}^{2m}\frac1{j!(2m-j)!}
                    \le (C_U)^{2m}.
$$
所以 $|[z^m]F_\varepsilon|\le(C_U'/\sqrt m)^m$ 仍成立。由零点处对数系数的收敛，这些系数逐项有极限，遂得 $F_\varepsilon\to F$ 在 $(z,u)$ 的复紧集及 $|\theta|\le\theta_0$ 上一致，含任意固定阶 $z,u$ 导数。对 $\varepsilon$ 足够小时才使用相应紧集。对正实 $z$、非负实 $u$ 和上述扇区，极限由前面的下界严格正，写 $L=\log F$。

## 将二次项抵消

固定 $s>0$、$z=s^2/2$、$|\theta|<\theta_0$，记 $g=A_\theta e$。考虑在原图上
$$
       u\longmapsto
       \log\mathbb E\exp\{[(s/\varepsilon)e-su g]\cdot M
                                      +\varepsilon u Q_\theta\}.
$$
这是实凸函数。把磁源方向转回第一轴，它的长度对应
$z'=z|e-\varepsilon u g|^2$，小势的角度只改变 $O_s(\varepsilon u)$。因此由 (3) 和正规性，扣去磁二次项与纯小势压强后，在每个非负实紧区间趋于 $L(z,u,\theta)$。纯小势压强趋于零。由 (2) 磁二次项为
$$
 \begin{aligned}
  &\frac z{\varepsilon^2}(e-\varepsilon u g)^{\mathsf T}
                    V(\varepsilon u,\theta)(e-\varepsilon u g)\\
  &\quad=\frac z{\varepsilon^2}
            +\frac{zu}\varepsilon(B-2)\cos(2\theta)
            +zu^2(1-2B+J/2)+O_s(\varepsilon).
 \end{aligned}
$$
这里 $|g|=1$，$g\cdot A_\theta e=1$，误差在该紧区间一致。由假设，$u^2$ 项消失，故 **$L(z,\cdot,\theta)$ 凸**。

让 $z\downarrow0$，$z^{-2}L\to-D_2/2$，所以 $D_2$ 关于 $u$ 凹。它是非负多项式，定义在整个 $[0,\infty)$ 上，故至多仿射。先取 $\theta=0$。由正实根参数，
$$
             0\le D_m\le D_{m-1}^{m/(m-1)}\qquad(m\ge3).
$$
归纳可知全部 $D_m$ 至多仿射，因为 $m/(m-1)<2$。

对每个固定 $u\ge0$，测度 $\sum_j c_j^2\delta_{c_j}$ 在 $\theta=0$ 时由 (6) 在一段紧区间上紧，全部矩由 $D_{m}$ 确定，故有确定的极限 $\mu_u$。在任何离零有正距的区间，极限只含有限个原子，每个正位置 $x$ 的质量为 $x^2$ 的整数倍。确实该区间稍扩大以后仍只能有有界多根。又由幂和的仿射性和紧支矩确定性，
$$
                    \mu_u=(1-u)\mu_0+u\mu_1 .
$$
即使右端先视为有号测度也成立。对每个正位置，其质量关于 $u$ 仿射且只能取离散值，因此恒定。故只剩二次质量中的零点原子可变，设 $D_2(u,0)=D_2(0,0)+\gamma u$。由零点处展开及整函数唯一性，
$$
          F(z,u,0)=F(z,0,0)\exp(-\gamma u z^2/2).
$$
在 $u=0$ 求导，由正规性与 (5) 得
$$
    |\gamma| z^2/2
      =\lim\left|\varepsilon\mathbb E_{\sqrt{2z}/\varepsilon} Q_0
                                           -z B/\varepsilon\right|
          \le C z^{3/2}.
$$
任意固定 $z>0$ 均可用，故 $\gamma=0$。

再看 $|\theta|<\theta_0$。$D_2$ 关于 $u$ 的一次系数只是角度零时相应系数乘 $\cos(2\theta)$，因为它来自一次 $Q_\theta$ 插入，翻转第二轴消去虚部。因此 $D_2$ 在整个小扇区上与 $u$ 无关。由
$$
   |D_{m,\varepsilon}|\le
         \left(\frac{D_{2,\varepsilon}}{\cos(4\theta_0)}\right)^{m/2}
$$
可知各 $D_m$ 多项式在 $[0,\infty)$ 上有界，故全是常数。由系数收敛和整函数唯一性，
$$
               F(z,u,\theta)=F(z,0,0)
                   \qquad (|\theta|<\theta_0).                     \tag{7}
$$

## 恢复真实读数

对任意固定实 $u$，再用磁源 $(s/\varepsilon)e-su g$ 和 (7)。代入上节的二次项并去掉常数、线性项，得到
$$
       \mathbb E_t\exp\left\{
         u\left[\varepsilon Q_\theta
                  -\frac z\varepsilon B\cos(2\theta)
                  -s g\cdot(M-te)\right]\right\}\longrightarrow 1 .
$$
对正负 $u$ 一起使用即得括号内的量在任意有限阶平均范数趋零，并有任意固定强度的指数可积性。用 $\theta=0$ 及一个固定 $0<\theta<\theta_0$ 解两行，Hölder 即给 (1)。任一原子列均可作上述抽取，所给结论因而对整列成立。

## 临界应用

固定有限 $N\ge3$，三维最近邻单位球面，取[偶周期磁化率端点和选态](../continuation/README.md#阈值态与单位)。先取热力学极限，有限图实验按每个 $R$ 取足够大的偶周期体积。假设 W，在[可积二荷纪录](../continuation/weight/README.md#临界设定与量词)所取共同子列上，用[磁窗](../continuation/weight/apply.md#主窗的收敛)的任一种，$M_b=\sqrt2\sum_i f_i s_i^b$，$R^3\sqrt{g_R}f_i$ 的连续极限为 $F$，$G(F,F)=1$。令
$$
    p=G F,\qquad
    v_*(x)=F(x)/(\alpha p(x)),\qquad
    v_i=\frac{v_*(i/R)}{R^3 b_R}.
$$
对主特征向量使用 $F$ 在立方体内的连续版本，外面取零。$p$ 在所需紧集连续且有正底，主特征方程也给 $F$ 有界。故[一盒二荷实指数矩](../radiallaw/charge.md#结论)适用，固定大盒可平移覆盖成有限个半径 $R$ 的小盒再用 Hölder。由[两枚磁腿的系数](../continuation/weight/apply.md#系数及实际观测)，
$$
       B\to\alpha\int v_*p^2=1,\qquad
       J\to 2\alpha^2G(v_*p,v_*p)=2.
$$
第二式用 $Q^2$ 与 $M_1^2$ 的协方差为零，因整体转角的荷数分别为四和至多二。若窗在立方体边界有跳跃，可先用一致有界的光滑窗逼近。由[二荷线性矩](../slow/axisbound.md#结论)对每个固定阶的误差至多为格点化误差的 $L^2$ 单位乘常数，故同一公式适用。

因此 (1) 对 $t\to\infty,\ t d^{1/4}=O(1)$ 成立。与第二轴正交的其它横轴也各有同一式。令 $n$ 为单位场方向，$S$ 为任意实对称无迹矩阵。写 $M$ 为全部 $N$ 个磁轴的向量，则在场 $t n\cdot M$ 下有
$$
    \frac1t\sum_i v_i s_i^{\mathsf T} S s_i
        -\frac{tB}2 n^{\mathsf T}S n
        -(S n)\cdot(M-tn)\longrightarrow0 .                        \tag{8}
$$
取沿 $n$ 的差平方和交乘，再旋转横向子空间，便张成全部所需矩阵。$M-tn$ 的全部固定阶矩一致有界，可由零场磁次高斯界和 $\log\mathbb E e^{tM_1}\ge t^2/2-t^4 d/8$ 得到。因而 (8) 亦可按带场均值定心。

取 $S$ 为一块投影减去其迹的 $1/N$ 倍乘单位阵，左侧的张量可由该块平方振幅表计算。若只给一张表，取包含 $n$ 或垂直于 $n$ 的任一非平凡块，就能预测 $n\cdot M$，条件方差在均值趋零。若全图分成任意多个颜色块，所有块的表都给出，允许场在每块的分量不同。由[同时预测的条件独立性](../continuation/weight/joint.md#同时预测)，场不为零的各块均能预测自己的纵向磁窗。于是[条件谱律](../continuation/weight/law.md#结论)、[多块似然及联合大偏差](../continuation/weight/joint.md#只读振幅时的局部场变化)的其余论证可原样用到上述极点尺度。

未要求普通核为牛顿核，未用两块的振幅正关联，也未将[红外单位的条件高斯结论](https://hexagonmath.org/pdf/2612.07484v1#page=3)当作自身方差定标的输入。这里仍要求可积二荷纪录和 W，不能直接用它们推断零场存在非高斯子列。
