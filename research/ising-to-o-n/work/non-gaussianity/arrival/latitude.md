# 任意真子块内的角度拆分和切空间协方差

**研究推导，待复核。** 用[逐对合并](../plateau/gather.md)的全部设定、给定资料后的联合核及记号。三维最近邻铁磁单位球面、任意固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$、W 与[可积二荷纪录的纯牛顿平台](../plateau/selector.md)。对任意真子块中的任意两根轴，可以在空间逐点转过一份光滑实角。其余轴保持原样，且允许这两根轴自身有零集或涡旋。在合并之后作拆分，得到任意分量的半球变分和相应的 Schur 补。

关键是把[用特征函数固定横场价格](phasecost.md#共线源的条件横向二点)改到**纯虚转角**，而非只把某一个场分量改成纯虚。这样参考负势可以直接取常数乘紧支截断，参考实场在各点取该势乘给定的长度。不需要对长度的二阶导数作假设。

## 记号与结论

照[共同条件律](../plateau/gather.md#共同的条件律极限)，$\Phi$ 是 $N$ 份中心牛顿场，$\mathcal L=-\Delta/(4\pi)$，$G(x)=|x|^{-1}$。固定真子块 $I$，$k=|I|\ge2$。给定 $\mathcal H_I$ 后的条件磁场核是 $K_I$。写
$$
    \|F\|^2=\mathcal E(F)=(4\pi)^{-1}\int|\nabla F|^2,\qquad
    \mathsf X(F)=\Phi(\mathcal L F),\qquad
    A_I(F)=t^{-2}\log K_I\big(e^{t\mathsf X(F)}\big).
$$
用 $(F,H)$ 表能量内积。这里 $A_I$ 的输入为 $\dot H^1$ 轮廓。用 $\mu_F$ 表按 $\exp(t\mathsf X(F))$ 平移后的归一律，$Q_F$ 表 $\mathcal H_I$ 的相应边缘。以下允许 $\mu$ 先按外部各轴作任意确定的高斯平移。

设 $Q$ 为一列资料律，$F$ 为 $I$ 内的固定轮廓，$P=|F|$。若 $\mathsf D(Q\mid Q_F)=o(t^2)$，则

* 对任意一对轴，将其合成复坐标乘 $e^{\mathrm i\phi(x)}$，$\phi$ 为光滑紧支实函数，所得 $F'$ 满足
  $$
                  \boxed{\qquad \mathsf D(Q\mid Q_{F'})=o(t^2).\qquad} \tag{1}
  $$
  此操作允许任意固定有限次，仍可穿插[合并操作](../plateau/gather.md#结论)。
* 若 $P$ 光滑且处处正，$H$ 是任意 $\dot H^1$ 轮廓且 $|H|=P$，只要 $H$ 某个指定坐标处处非负，就有
  $$
                       \boxed{\qquad
                           \mathsf D(Q\mid Q_H)=o(t^2).
                          \qquad}                                   \tag{2}
  $$
  这里及下文关于 Sobolev 函数的逐点条件按几乎处处理解。坐标系可事先固定为所需的任一正交基。

从而实现下文的[半球变分](#任意多个坐标)和[条件高斯响应](#原场的切空间)。下面先只取两根轴。

## 用一个二次罚项表示能量

令 $R\ge0$ 属于 $\dot H^1$，并假设 $Q$ 满足 $\mathsf D(Q\mid Q_{(R,0)})=o(t^2)$。取 $V_l$ 非负光滑紧支，对每一紧集一致趋于正无穷，例如取 $l$ 乘覆盖第 $l$ 个球的光滑截断。置 $h_l=V_l R$。每个 $l$ 固定时 $h_l\in L^{6/5}$ 且紧支。对 $U\in\dot H^1$，引入
$$
   M_l(U)=\inf_B\left\{\|B\|^2+\int V_l|B-U|^2\right\},\qquad
                  G_l=(\mathcal L+V_l)^{-1}.
$$
$B$ 走遍相同维数的 $\dot H^1$。有
$$
     G_l(V_l U,V_l U)=\int V_l |U|^2-M_l(U),\qquad
                       M_l(U)\longrightarrow\|U\|^2 .              \tag{3}
$$
第一式配方即可。对第二式，在右边的下确界中试 $U$ 给上界。近优列能量有界，且局部 $L^2$ 收敛到 $U$，故有下界。

对可测的单位复方向 $n$，$U=R n\in\dot H^1$，写
$$
     L_{l,t}(n)=
        \mathbb E_Q\big[A_I(G(h_l e_1))-A_I(G(h_l n))\big],\qquad
                    J(U)=\tfrac12(\|U\|^2-\|R\|^2) .
$$
$e_1=(1,0)$。整体常数方向任意选择。$G$ 作用于两根实坐标，复方向仅表示这两根坐标。

由[合并后的上界 (3)](../plateau/gather.md#结论)及其在标量轮廓处的取等，
$$
     \mathbb E_Q A_I(G(h_l e_1))\longrightarrow \int h_l R,\qquad
     \liminf_{l\to\infty}\liminf_{t\to\infty}L_{l,t}(n)
                                          \ge J(U).                  \tag{4}
$$
说明第一式的下界。在 $Q$ 上接 $K_I$ 的 $(R,0)$ 磁倾斜，所得全律对 $\mu_{(R,0)}$ 的熵为 $o(t^2)$，因两者给定资料后的核完全相同。故 $\mathsf X(B)/t$ 在该全律下的均值趋于 $(B,(R,0))$，直接用高斯指数及熵不等式。对 $A_I$ 用 $(R,0)$ 处的一阶凸下界，再用合并页的 $\mathbb E_Q A_I((R,0))\to\|R\|^2$ 即得。第二式在每个 $l$ 的下界为
$$
     \tfrac12\inf_{|B|=R}
         \left\{\|B\|^2+\int V_l|B-U|^2\right\}-\tfrac12\|R\|^2,
$$
按 (3) 即可。

对任意固定的 $U=Rn$，若 $\mathsf D(Q\mid Q_U)=o(t^2)$，用 $U$ 处的一阶凸下界，同样得到 $\limsup_t L_{l,t}(n)\le J(U)$。反过来，
$$
   \boxed{\qquad
        \limsup_l\limsup_t L_{l,t}(n)\le J(U)
                    \quad\Longrightarrow\quad
                       \mathsf D(Q\mid Q_U)=o(t^2).
          \qquad}                                                   \tag{5}
$$
事实上令 $D=G(h_l n)$，则
$A_I(U)\ge 2 A_I(D)-A_I(2D-U)$。合并页的上界给出
$$
 \limsup_t\mathbb E_Q A_I(2D-U)\le
       2\int h_l R+\tfrac12\|R\|^2
         -\inf_{|B|=R}
             \left\{\int V_l|B-U|^2+(B,U)+\tfrac12\|B\|^2\right\}.
$$
花括号的下确界趋于 $\tfrac32\|U\|^2$，用 (3) 的紧性论证即可，线性项在弱极限连续。因此
$\liminf_t\mathbb E_Q A_I(U)\ge(\|R\|^2+\|U\|^2)/2$。代入恒等式
$$
       \mathsf D(Q\mid Q_U)/t^2
          =\mathsf D(Q\mid Q_0)/t^2-\mathbb E_Q A_I(U)
                                               +\tfrac12\|U\|^2
$$
并用合并页第一项即得 (5)。

## 纯虚转角

固定光滑紧支实角 $\phi$。写 $n_z=(\cos(z\phi),\sin(z\phi))$，$z$ 可为复数，此时把两项分别复化，不能再用一个复数替代这一对复数。令
$$
       T(z)=K_I\!\left(e^{t\Phi(h_l n_z)}\right).
$$
在 $|\operatorname{Re} z|\,\|\phi\|_\infty<\pi/2$ 上 $T$ 无零，且
$$
        T(\mathrm i y)>0,\qquad
           |T(x+\mathrm i y)|\le T(\mathrm i y)
                       \qquad (x,y\in\mathbb R).
                                                                    \tag{6}
$$
这里第一式对所有实 $y$，第二式的模上界甚至不限于无零条带。

先在有限图用非负光滑 $h$。对 $x+\mathrm i y$ ，纵向实部和横向虚部的绝对值分别使用
$$
                 h\cos(x\phi)\cosh(y\phi),\qquad
                 h|\cos(x\phi)\sinh(y\phi)| .
$$
前者在条带内且 $h>0$ 时严格较大，故[球面锥无零](../../continuity/cone-source.md#实铁磁图)适用。$h=0$ 处可加小正纵场再送零。另一方面，将所有边和场作圆周 Fourier 展开，角度积分删去不配平的项，每一项都是非负系数乘 $\exp(\mathrm i z\sum_j m_j\phi_j)$。这些系数在全部 $m_j$ 反号后相同，故 $T$ 为偶函数，$T(\mathrm i y)$ 正且随 $|y|$ 不减，模上界也成立。

传递到 $K_I$ 时，先对固定 $t,l$ 和固定紧圆盘。对有限图条件配分的绝对值，在圆盘内部取上确界后的期望由稍大圆盘上中心磁指数矩的上界控制，直接用全纯函数的平均值不等式。这里实部的磁窗都可由一枚固定正包络上控，用实色的正配对展开和[实磁指数矩](polemode.md#固定增边参数)。因此在紧开拓扑紧，稠密点上的极限由截断指数并传递条件核确定。极限全纯函数由 Hurwitz 保留无零，因为 $T(0)\ge1$。一般 $h_l$ 用非负光滑窗在 $L^{6/5}$ 中逼近，同样用高斯指数矩和紧开拓扑。也可在极限核上直接定义这一全纯函数，逐项用可数 Taylor 级数在稍大圆盘的 Cauchy 界即可。于是这些性质在 $\mu$ 几乎处处成立，资料换律后仍成立。对一般固定有限维的复线性源也有相同的全纯传递，只要求所用方向留在锥内。

取在零处为零的解析分支 $f(z)=t^{-2}\log(T(z)/T(0))$，$f$ 仍为偶函数。对每个固定实 $y$，
$$
 \boxed{\quad
    0\le \limsup_l\limsup_t\mathbb E_Q f(\mathrm i y)
             \le \frac{y^2}{8\pi}\int R^2 |\nabla\phi|^2 .
     \quad}                                                         \tag{7}
$$
为证，令 $W_l=B_I(V_l)/2$，即两份 Wick 平方之和的一半在 $V_l$ 上的读数，由共同核页知其对资料可测。对每个固定 $l$ 有
$$
                       \mathbb E_Q W_l/t^2\longrightarrow
                                        \tfrac12\int V_lR^2 .
$$
确实在 $Q_{(R,0)}$ 下扣去 $t^2\int V_l R^2/2$ 后为 $t$ 倍一阶加一份固定二阶高斯混沌。因这两项的任意充分小实指数矩的对数至多为 $C_l u^2(1+t^2)$，先对 $Q$ 用熵不等式，再送实参数 $u\to0$ 即得。二阶项的指数矩可由[负势的二次型对角化](phasecost.md#一份可测的高斯负势)在零邻域直接得到。

在资料律上对 $\log T(\mathrm i y)-W_l$ 作熵比较。$T(\mathrm i y)$ 逐份资料为正，因而参考指数均值可按原来的复高斯积分恰好计算，无需对振荡逐项取绝对值。用[高斯负势 (6)](phasecost.md#一份可测的高斯负势)有
$$
 \begin{aligned}
   \mathbb E_Q[\log T(\mathrm i y)-W_l]
      &\le \mathsf D(Q\mid Q_0)+\log\mathbb E_{Q_0}
                                        [e^{-W_l}T(\mathrm i y)]\\
      &=\mathsf D(Q\mid Q_0)+\log C_l\\
      &\quad+\tfrac{t^2}2\big[
          G_l(V_l U_+,V_l U_+)-G_l(V_l U_-,V_l U_-)\big],
 \end{aligned}
$$
其中 $U_+=R\cosh(y\phi),\ U_-=R\sinh(y\phi)$。两者均属 $\dot H^1$。由 (3)、(4) 和 $U_+^2-U_-^2=R^2$，
$$
         \limsup_t\mathbb E_Q f(\mathrm i y)
           \le \tfrac12[\|R\|^2-M_l(U_+)+M_l(U_-)] .
$$
送 $l\to\infty$，由
$\|U_+\|^2-\|U_-\|^2=\|R\|^2-y^2\int R^2|\nabla\phi|^2/(4\pi)$
得到 (7)。

## 有限角度和任意绕数

在条带内取固定小圆盘 $|z|\le b$。按 (6)，$\operatorname{Re}f(z)\le f(\mathrm i b)$。由 $f(0)=0$ 和 Borel–Carathéodory 估计，$|z|\le b/2$ 时有 $|f(z)|\le C f(\mathrm i b)$。因此 $g_{l,t}=\mathbb E_Q f$ 在该盘内全纯，且在 $t$ 先、$l$ 后的上极限下一致有界。取二次系数，由偶性和 (7) 得
$$
             \limsup_l\limsup_t -g_{l,t}''(0)/2
                  \le \frac1{8\pi}\int R^2|\nabla\phi|^2
                   =J(R e^{\mathrm i\phi}).
$$
确实对充分小的实数 $y$，先用 $g_{l,t}(\mathrm i y)/y^2$ 比较，余项在上述上极限下是 $O(y^2)$。

对每个 $l,t$，由[双角不等式](../plateau/gather.md#共同的条件律极限)，
$$
    L_{l,t}(e^{\mathrm i\phi})\le 4^j L_{l,t}(e^{\mathrm i\phi/2^j})
                   =-4^j g_{l,t}(2^{-j}) .
$$
对固定 $l,t$ 先送 $j\to\infty$，就得到左侧至多 $-g_{l,t}''(0)/2$。所以对于从标量 $(R,0)$ 到 $R e^{\mathrm i\phi}$ 的改变，(5) 适用。

现在设原轮廓是一般的 $U=Rn$，$\mathsf D(Q\mid Q_U)=o(t^2)$。合并页给出对 $(R,0)$ 的相同熵假设，故上面的结论对同一个 $Q$ 成立。由[两份圆周的 Gram 核](../plateau/torsion.md#两份圆周)，对任意两个可测单位方向 $n,m$ 有
$$
        L_{l,t}(nm)+L_{l,t}(n\bar m)
                           \le 2L_{l,t}(n)+2L_{l,t}(m).
$$
此式从有限图传递时，两个辐角可各取任意有界可测提升，并在 $h_l$ 所在紧集上逼近。固定 $l,t$ 时 $A_I(Gz)$ 关于输入实窗在磁范数下连续于 $Q$ 平均，见下一节的凸性界。取 $m=e^{\mathrm i\phi}$。右侧上极限至多 $2J(U)+2J(Rm)$，而
$$
                      J(Um)+J(U\bar m)=2J(U)+2J(Rm)
$$
由梯度直接展开。按 (4)，左侧两项都须取到各自的价格。因此 (5) 分别给出两种转动后的熵结论。这里未将 $n$ 分解成一份 Sobolev 实角，零集处 $n$ 也可随意指定。

## 任意多个坐标

先把任一对坐标的转角移到 $I$ 中。设 $J$ 是这对，$J\subset I$。从 $Q$ 出发按 $\mu_F$ 在给定 $\mathcal H_I$ 后的条件律补足全部资料和磁场，得 $\nu$。则 $\mathsf D(\nu\mid\mu_F)=o(t^2)$。把 $\nu$ 限到 $\mathcal H_J$，用数据处理即有相同上界。$I\setminus J$ 的高斯平移对该条件问题全在外部，可先吸入底律，故上面的两轴结论在这份较细资料上适用。改成 $F'$ 后再投回 $\mathcal H_I$，正得到 (1)。

对于当前的 $Q$，有
$$
     0\le \mathbb E_Q A_I(U)\le
                 \mathsf D(Q\mid Q_0)/t^2+\tfrac12\|U\|^2 .
                                                                    \tag{8}
$$
下界来自条件零场反号，上界来自熵比较。由凸性，在每个能量有界球内都有共同的 Lipschitz 界，可以用扩大一单位的球上的上界控制各向斜率。结合熵恒等式，故满足 (1) 的轮廓在能量范数下闭合。这里的闭合指每个固定轮廓先送 $t\to\infty$，随后再按能量逼近。

按合并页可先达到 $P e_1$。欲证 (2)，可选 $H_1\ge0$。写 $n=H/P$，则 $n\in H^1_{\rm loc}$、$|n|=1$、$\int P^2|\nabla n|^2<\infty$。可在能量范数中将 $H$ 逼近为 $P m$，$m$ 是光滑单位向量，$m_1>0$，在紧集外等于 $e_1$。说明构造。先对大球截断 $\chi_l$ 取
$$
                  \frac{\chi_l n+(1-\chi_l)e_1}
                       {|\chi_l n+(1-\chi_l)e_1|} .
$$
分母至少 $1/\sqrt2$。误差只需付尾部的 $\int P^2|\nabla n|^2$、$\int|\nabla P|^2$ 和 $l^{-2}\int_{l<|x|<2l}P^2$，均趋零。在固定球内再加 $\epsilon e_1$ 并规范化，随后取卷积再规范化。固定 $\epsilon$ 时分母有正下界，故光滑逼近成立；送 $\epsilon\downarrow0$ 用第一次规范化的导数有界及支配收敛。由此得到所称逼近。

这样的 $m$ 可用至多 $k-1$ 个光滑紧支平面转角变成 $e_1$。依次将第一坐标和第 $j$ 坐标合成正的第一坐标，角取相应比值的负反正切，分母始终为正。反向应用这些转角和 (1)，再按 (8) 的闭合性，即得 (2)。

特别若 $z$ 为光滑紧支实向量源且 $z_1\ge0$，则
$$
 \boxed{\quad
        A_I(Gz)\longrightarrow
        \sup_{|H|=P}\left\{\int z\cdot H
                         -\tfrac12\|H\|^2+\tfrac12\|P\|^2\right\}
                      \qquad\text{在 } Q\text{ 下依概率}.
       \quad}                                                       \tag{9}
$$
确实将 $H_1$ 换成绝对值不增能量，不减线性项。对换过后的 $H$ 用 (2) 和 (4) 证明中的凸下界即可，反向是合并页的 (3)。同样的平均结论对任何概率有正下界的 $Q$ 事件限制后都成立，故有依概率结论。若只要求 $Q=Q_F$，平均收敛还可取任意固定有限次范数。对本节暂未处理的任意实源，仍有所有由 (1) 和能量闭合可达的方向给出的下界。

## 原场的切空间

现在回到原格点试验，给出 $I$ 之外的所有真坐标，在 $I$ 内加场 $t p$，$p$ 为固定的非零光滑紧支实向量源。设第一坐标已取成满足 $p_1\ge c|p|$ 的方向，$c>0$。那么 $F=Gp$ 的长度光滑且处处正。给定所给资料后的有场条件律记为 $\pi_p$。对任意实向量测试 $a\in C_c^\infty$，满足 $|a|\le C_a|p|$，有
$$
 \boxed{\quad
    \operatorname{Var}_{\pi_p}\mathbf X_R(a)\longrightarrow
       \sup_{\substack{U\in\dot H^1(\mathbb R^3;\mathbb R^k)\\ U\cdot F=0}}
           \big\{2\int a\cdot U-\|U\|^2\big\}.
    \quad}                                                          \tag{10}
$$
按先热力学、格距后大场的上极限，在旧资料律下依概率且在所有固定有限次平均范数成立。这里 $\mathbf X_R$ 用 $\sqrt2$ 及普通磁窗的单位。亦可只给出 $I$ 内逐点合计的平方半径。

确实，在 $z=p+u a$ 的一个固定实邻域，(9) 的第一坐标条件保持。取 $Q=Q_F$，各共同极限上都可用 (9)，且允许共同极限随 $t$ 改变。因此对每个固定实 $u$，格点对数配分在同一次序下收敛到 (9) 右侧。否则在违反上界或下界的 $t$ 列上，对每一固定 $t$ 先取相应共同极限，实际场倾斜和条件配分用磁指数矩去截断，就会违反上述结论。

在固定小复圆盘内使用[原场的切空间证明](phasecost.md#原先非共线场的二阶响应)的全纯估计。该处的纵轴现在取第一坐标，其余坐标组成横向向量，锥条件由统一角度余量成立。该页式 (15) 的能量计算没有平面限制。反向逼近任一 $U\cdot F=0$ 时，先乘大球截断，在紧区光滑逼近后再投到 $F^\perp$，最后用
$$
                  H_u=P\,\frac{F+u U}{|F+u U|}
$$
作光滑紧支切向变分。于是二阶导数的极限恰为 (10)。更高条件累积量如同该页，$k'$ 阶要多乘 $t^{2-k'}$，故给定资料、减去各自条件均值的任意有限组受控磁窗，所有联合条件矩收敛到由 (10) 极化的中心高斯矩。

这还说明，在这些受控方向上，条件均值到线性径向预测的二阶平均误差趋零。具体地，中心化后的实际场在大场极限前记为 $\Psi_R=\mathbf X_R-tF$，其中 $F$ 按积分测试。令 $G a=U+B$ 是到 (10) 中切空间及其能量正交补的分解。则 $B$ 可由 $G(v F)$ 逼近，$v$ 为光滑紧支实标量，因为这些函数共同的正交补正是约束 $U\cdot F=0$。每个 $\Psi_R(v F)$ 在所给资料下的条件方差平均趋零。确实在共同核内，给定资料已读到块总 Wick 平方，它在平移后是中心场的 Wick 平方加 $2t\Psi(vF)$ 及确定项，除以 $2t$ 即得均方逼近。对固定 $v$、固定 $t$ 也可直接用[格点单块恢复](../thickness/square.md#总平方半径为一时)。故对 $G(v_j F)\to B$，
$$
     \lim_{j\to\infty}\limsup_{t\to\infty}\limsup_R
         \mathbb E\left|\pi_p\Psi_R(a)-\Psi_R(v_j F)\right|^2=0 .
$$
这是因为第一项二阶矩由总方差和 (10) 趋于 $\|B\|^2$，交叉项可用第二项的条件残差消失换回实际场。此处只须 $a$ 受控，$v_j F$ 不必受控。
