# 有序横向桥上离开两端的真实热响应

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$。逆温度在有序分支内的任意紧区间 $J$，$h=R^{-2}$ 为沿 $T$ 的齐次场，$Y$ 为横轴。采用[有序温度微分](../thermal/smoothness.md)的 $m=m_*(\beta),\rho,\lambda=m/\rho,M=\mu_h T_0$。以下常数可依赖 $J$，不在有序边缘使用一致余项。

对正格边 $e=(z,z+\mathbf e_v)$ 记 $E_e=s_z\cdot s_{z+\mathbf e_v}$，取
$$
 \begin{aligned}
   K(y)&=\mu_h(Y_0Y_y),\\
   b_e(y)&=\operatorname{Cov}_h(E_e,Y_0Y_y)/K(y),\\
   c_e(x)&=\operatorname{Cov}_h(E_e,T_x)/M,\qquad
   D_e(y)=b_e(y)-c_e(0)-c_e(y).
 \end{aligned}
$$
$b_e,c_e$ 是只变这一条实际边时的对数导数。$y=n\mathbf e_1$，$n/R$ 属于固定正紧区间。写 $d_e=1+\min(|z|_\infty,|z-y|_\infty)$。

## 结论

有
$$
 \boxed{\qquad
         |D_e(y)|\le C_\epsilon R^{-1/2+\epsilon}
                        \big(\min(d_e,R)\big)^{-2}
            \qquad (\epsilon>0).
       \qquad}                                                      \tag{1}
$$
因此在两个端点半径 $R^{1/2-\delta}$ 的邻域内，$b$ 在绝对和意义下收敛到两份单点响应。更一般地，固定 $0<\delta<1/2$，从全部边删去任意一组 $S$，只要求
$$
  \# S\le R^{3/2-\delta},\qquad
     S\supset\{e:d_e\le L_R\},\qquad L_R\to\infty .
$$
那么
$$
 \boxed{\qquad
     \sum_{e\notin S} b_e(y)
        =-\partial_\beta\log\rho
          -\frac nR\,\partial_\beta\sqrt\lambda+o(1).
       \qquad}                                                      \tag{2}
$$
还可在左边只留 $d_e\le R^{1+\delta}$ 的边。$S$ 可以随场、温度和端点改变。与[横向桥终点 (3)](../thermal/endpoint.md#终点)的整图公式相比，删去两端后不再有 $2\partial_\beta\log m$。因而当扩散参数在端点附近变化时，可以在同一温度上测出一个符号相反的响应。下文给出不显含温度的正权测试。

## 一枚端点的 Fourier 主项

记 $Q(k)=\widehat K(k)$，$P(k)=R^2/(1+R|k|)^2$，频率都折回基本盒。对
$$
           L_v(z,y)=\operatorname{Cov}_h(E_{z,v},Y_0Y_y)
                       -K(y)c_{(z,v)}(0)
$$
用 $e^{\mathrm i(qz+ky)}$ 作双 Fourier 变换。则
$$
        |\widehat L_v(q,k)|
            \lesssim_\epsilon P(l)+
                      R^{1/2+\epsilon}\sqrt{P(k)P(l)},\qquad l=-q-k .
                                                                       \tag{3}
$$
这里必须在变换以前扣掉右式中本来会出现的一项 $P(k)$。

具体地，沿 $v$ 向格边改动 $t e^{\mathrm i q z}$。用[非齐次边的矩阵恒等式 (4)](../thermal/inhomogeneous.md#任意边强下的矩阵恒等式)，将右边梯度之间的边算子记作 $B$，场轴磁化对角阵记作 $\mathsf M$。在齐次点 $\mathsf M=M I$ 有
$$
 \dot Q=M^{-1}(\dot{\mathsf M} Q+Q\dot{\mathsf M})
       -M^{-2}Q(h\dot{\mathsf M}+\nabla^{\mathsf T}\dot B\nabla)Q .
$$
此处 $Q$ 也是横向矩阵。第一项中的 $M^{-1}\dot{\mathsf M}Q$ 在 $0,y$ 元恰好对应被扣的 $K(y)c_e(0)$。另一项取频率为 $l$ 的 $Q$，由[能量与纵轴的可和界 (1)](../thermal/mixed.md#结论)给 $C P(l)$。含 $h$ 的项亦然，因为 $h P(k)\le1$。最后一项用[非齐次热源的角流余项 (3) 及其显式导数](../thermal/inhomogeneous.md#对非齐次边求导)，两份归一梯度之间的 $\dot B$ 至多 $C_\epsilon R^{1/2+\epsilon}$，而 $Q(k)|\nabla(k)|\lesssim\sqrt{P(k)}$。零频所乘梯度直接为零。各式先在有限周期取格频率，用该文的体量规则送到正场全格。这就给出 (3)。

## 两处局部平均

固定 $z_1\le n/2$，先在 $y$ 处按三个格轴取带号光滑平均 $S_b$，宽度 $b=\lfloor R^{1-\theta}\rfloor$。再在 $z$ 处取同类型平均 $S_t$，$1\le t\le C R$。各方向可用[高阶差分平均](../thermal/endpoint.md#频率与空间)的
$$
              I-(I-w*)^j ,
$$
$w$ 是相应宽度的光滑紧支概率，$j$ 固定充分大。两乘子分别至多 $C_{j,a}(1+b|k|)^{-a},C_{j,a}(1+t|q|)^{-a}$，$a$ 任取。宽度有界时也可用恒等。固定 $k$ 时，
$$
 \int (1+t|q|)^{-6}P(-q-k)^{i/2}\,dq\lesssim t^{i-3}
                                        \qquad(i=1,2).
$$
在 $|q+k|\le1/t$ 上积分 $|q+k|^{-i}$，其外直接用 $t^i$。故由 (3)
$$
     |S_b^y S_t^z L_v(z,y)|
       \lesssim_\epsilon b^{-3}
                \left(t^{-1}+R^{3/2+\epsilon}t^{-2}\right).           \tag{4}
$$
此处两个上标只说明平均变量。没有先把混合余项放到原点频率。

## 用正转移去掉平均

说明所需的空间差分。以任一格轴为时间，若一个支撑厚度至多二的局部读数与其余读数的时间投影相隔至少 $D$，则沿任一坐标平移这一个读数的同向 $j$ 阶差分，对原场乘积均值至多付 $C_j D^{-j}$，读数均至多一，个数固定。此处允许其余读数分别在两侧。

确实对中间读数，两侧各留 $\lfloor D/3\rfloor$ 步正转移，得 $T^a B T^b$ 的矩阵元，$a,b\gtrsim D$。单层 $B$ 是有界乘子。跨层读数也给范数至多一的算子，在单步条件转移核中乘模至多一的函数，对两端用 Cauchy 即可。直接对全格的层 Markov 链作此分解，两侧条件独立由[整层拼接](../../../ising-to-o-n/work/continuity/glue.md)得到。时间移动改变两侧幂次，差分展开后用 $\|(1-T)^l T^a\|\le C_l a^{-l}$。切向移动共轭 $B$，按两侧分配差分，令 $U$ 是单步切向平移，有
$$
                     \|(1-U)^l T^a\|\lesssim_l a^{-l}.
$$
这是[联合谱锥 (1)](../erosion/cone.md)，正场仍有三类空间反射正性。这里谱锥只在全格上用。读数在最外侧时另一侧向量是真空，证明一样。这里转移算子 $T$ 与自旋场轴 $T$ 由上下文区分。

取 $d=\min(d_e,R)$。对 $y$ 的移动取第一格轴为时间，$E_{z,v}$ 与 $Y_0$ 均在间隙另一侧。对 $z$ 的移动，如果 $|z_1|$ 和 $|z_1-n|$ 都至少 $c d$，仍取第一轴。否则 $d$ 充分大时某个横坐标绝对值至少 $c d$，用该轴，因两个磁端同在这条轴的零层。这是选择轴向实际终点的原因。同样的界用于 $K(y)c_e(0)$，对 $z$ 的移动只需分开 $z$ 与 $0$。因此在半径分别为小固定倍 $R,d$ 的范围内，$L_v(z,y)$ 的两组同向 $j$ 阶差分分别为 $O_j(R^{-j})$、$O_j(d^{-j})$。去平均时先将 $z$ 变量在固定的原 $y$ 处平均，再将 $y$ 平均，故不要求 $y$ 移动整段以后仍有第二组间隙。

取 $t=\lfloor d R^{-\theta}\rfloor$，不到二时令 $t=1$ 并在该处取恒等。由上述差分两次去平均的误差至多 $C_j R^{-j\theta}$。由[正场横向桥 (1)](../thermal/endpoint.md#终点)，$K(y)\gtrsim_J R^{-1}$。以 $K(y)$ 除 (4)，其余误差一并除，得
$$
        |b_e(y)-c_e(0)|
         \lesssim R^{-1/2+\epsilon+5\theta}d^{-2}
                     +O_j(R^{1-j\theta}).
$$
$z_1\le n/2$ 时 $|c_e(y)|\lesssim R^{-3}$，故先取小 $\epsilon,\theta$ 再取大 $j$ 得 (1)。另一半交换两端，移动边的参考起点时只多一个格步。特别，(1) 控制任意逐边的正负选择，不只控制平滑热波。

## 从局部到漂移

由[实际桥温导 (1)](../thermal/endpoint.md)及[磁化微分](../thermal/smoothness.md)，
$$
 \begin{aligned}
 \sum_e b_e(y)&=2m'/m-\rho'/\rho-(n/R)(\sqrt\lambda)'
                                                      +o(1),\\
 \sum_e c_e(x)&=m'/m+o(1).
 \end{aligned}
$$
上述和为先固定正场后取无限体积的绝对收敛和。$d_e>R^{1+\delta}$ 的总绝对贡献小于任意负幂，由[正场互信息和位移尾](../thermal/cascade.md#体量与有限图)，$K(y)^{-1}$ 只付 $O(R)$。

给定 $s\le R$，(1) 在 $d_e\le s$ 的绝对和至多 $C_\epsilon R^{-1/2+\epsilon}s$。对一般 $S$，取 $s=(1+\# S)^{1/3}$，小距离付上式，更远每项付 $C_\epsilon R^{-1/2+\epsilon}s^{-2}$。故 $\sum_{e\in S}|D_e(y)|=o(1)$。而 $S$ 外单点项之和按[可和温导](../thermal/mixed.md)为 $O_J(L_R^{-1/4})$。这就得到 (2)。

## 同一批实际边的正权检验

令 $0<\epsilon<1$，取所有 $\epsilon R\le n\le R$，对每个 $n$ 以 $nK(n\mathbf e_1)$ 作权，归一后平均 (2) 的左边，记作 $B_{R,\epsilon}$。可固定删边规则为 $d_e\le R^{1/3}$，也可随各个 $n$ 按上面的大小条件选择。真实图的测度及边强始终未改，删去只指不计该边的热响应。令
$$
  U_\epsilon(\beta)=\frac1{\rho}
                    \int_\epsilon^1 e^{-t\sqrt{m/\rho}}\,dt .
$$
则在任意有序紧区间一致有
$$
       \lim_{R\to\infty}B_{R,\epsilon}
                =\partial_\beta\log U_\epsilon .
$$
这是正场横向桥渐近和 (2) 的 Riemann 和。尤其取 $a<b$ 在同一有序分支，
$$
 \boxed{\quad
  \lim_{\epsilon\downarrow0}\lim_{R\to\infty}
            \int_a^b B_{R,\epsilon}\,d\beta
        =\log\frac{U_0(b)}{U_0(a)},\qquad
       U_0=\frac{1-e^{-\sqrt{m/\rho}}}{\sqrt{m\rho}}
                       \asymp\frac1{\rho+\sqrt{m\rho}} .
       \quad}                                                       \tag{5}
$$
若该分支有有限右端，沿内侧令 $b$ 趋于该端，(5) 必为**正无穷**，用[零磁化与刚度同时消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)。在首次进入有序处从右向内积分则左端大值的对数被扣去。因而排除重入只须真实中段温导的单侧积分上界，不应要求该积分的绝对值在接近有序区两端时都可控。这里还没有得到所需上界。

## 每个温度只用一枚轴点

还有只读每个固定温度下**最有利场强子列**的检验。令
$$
       n_R=\left\lfloor\frac R{1+\sqrt{m/\rho}}\right\rfloor,
             \qquad y_R=n_R\mathbf e_1.
$$
在每个有序点，(2) 给
$$
       \lim_{R\to\infty}
          \sum_{d_e>R^{1/3}} b_e(y_R)
           =-\partial_\beta\log(\rho+\sqrt{m\rho}).                  \tag{6}
$$
这里先计算固定 $n$ 的响应，再选取位置，没有微分取整函数。考虑
$$
       H(\beta)=\liminf_{R\to\infty}\;
            \sup_{d_e>R^{1/3}}
               R d_e^2(1+d_e/R)^2 [b_e(y_R)]_+ ,
$$
$R$ 只走正整数。因
$\sum_e [R d_e^2(1+d_e/R)^2]^{-1}\le C$，故 (6) 的正部至多 $C H(\beta)$，不需要交换任何空间与温度积分。若分支有有限右端 $r$，其内任意 $a<r$ 均有
$$
                       \int_a^r H(\beta)\,d\beta=\infty .
$$
这个强度门槛还可放到扣过端点的 $D_e$ 上，此时 (6) 同样成立。

说明现有绝对界与所需单侧界的距离。对任意固定有序点和任意 $P<\infty$，(1) 可换成
$$
        |D_e(y_R)|\lesssim_{\beta,\epsilon,P}
                  R^{-1/2+\epsilon} d_e^{-2}(1+d_e/R)^{-P}.
$$
事实上在 $d_e\ge R$ 时另有粗界 $C R\exp[-c\log^2(2+d_e/R)]$，由正场互信息及位移尾。以充分小的固定正幂取粗界，其余幂取 (1)，再用对数平方压住任意尾幂即可。故扣过端点的绝对界已给 $O_{\beta,\epsilon}(R^{1/2+\epsilon})$ 的总量。若只作点态正部估计，仍需节省半幂并控制有序边缘的常数；直接估计 (6) 的有号和允许更多抵消。

还可在每个二进层 $l\le d_e<2l$ 各自删去至多
$\lfloor R^{1/2-\delta}l^2\rfloor$ 条任意边，$0<\delta<1/2$ 固定，(6) 与 $H$ 的必要发散仍然成立。对 $D_e$ 用刚证的带尾界，所删各层的总绝对量至多
$$
        C_{\beta,\epsilon,\delta} R^{-\delta+\epsilon}
          \sum_{l\ {\rm 二进}}(1+l/R)^{-2}=o(1).
$$
而在 (6) 保留区域上，两份 $c_e$ 的全部绝对和本来就趋于零。因此可以每层专删 $R d_e^2(1+d_e/R)^2[b_e]_+$ 最大的这些项，把 $H$ 的上确界换成每层下一名再取上确界。尺度 $l\asymp R$ 时可删 $R^{5/2-\delta}$ 阶的真实键。

## 只留下逆核中的刚度项

上面两端的读数还可扣得更彻底。令
$$
  A_e(y)=\frac{h}{M K(y)}
                 \sum_x K(x)K(y-x)c_e(x),\qquad
  B_e(y)=D_e(y)+A_e(y).
$$
由求导矩阵恒等式，$B_e$ 只来自 $-M^{-2}Q\nabla^{\mathsf T}\dot B\nabla Q$ 的 $0,y$ 元除以 $K(y)$，这次点表示**单条**边强的导数。$A_e$ 是压强的磁化温导经过两份横向核平均。令 $n/R\to u>0$。有
$$
 \begin{aligned}
     \sum_e A_e(y)&\longrightarrow
                 \tfrac12 u\sqrt\lambda\,\partial_\beta\log m,\\
     \sum_e B_e(y)&\longrightarrow
                (\tfrac12 u\sqrt\lambda-1)\partial_\beta\log\rho .
 \end{aligned}                                                      \tag{7}
$$
事实上 $\sum_e c_e(x)=\partial_\beta\log M$ 是常数，而 $R^{-1}(K*K)(y)$ 趋于
$(m^2/\rho)^2 e^{-u\sqrt\lambda}/(8\pi\sqrt\lambda)$。这是[横向位置核](../thermal/endpoint.md)的 Riemann 和，两个接触邻域用 $K(x)\lesssim (1+|x|)^{-1}$，远处用[位移尾 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/tail.md)，连续卷积对质量平方微分即可。于是 $h(K*K)(y)/(M K(y))\to u\sqrt\lambda/2$，给出 (7)。把 $c_e$ 换成其绝对值还得 $\sum_e|A_e(y)|\lesssim_\beta1$。

对 $d_e\le R$ 还有 $|A_e(y)|\lesssim_\beta R^{-2}d_e^{-1}$。用两端距离至少一项为 $cR$，再将 $c_e(x)$ 的可和点态上界与 $(1+|x|)^{-1}$ 及其关于 $y$ 的平移分别卷积即可。若 $d_e>R$，同法得到 $C_\beta R^{-2}d_e^{-1}$，在 $d_e\ge C R$ 再由[正场位移尾](../thermal/cascade.md#体量与有限图)吸收任意固定尾幂，允许多付 $R^\epsilon$。具体地，在 $|x-z|\le d_e/4$ 用 $K$ 的尾，其余用 $c_e(x)$ 的尾与可和点态界插值。故上述逐层删边估计也适用于 $B_e$。特别取 $u=1/\sqrt\lambda$ 时，(7) 末行只剩 $-\tfrac12\partial_\beta\log\rho$，有序退去仍强迫其积分为正无穷。剩下的是这个单条边逆核导数的单侧上界。
