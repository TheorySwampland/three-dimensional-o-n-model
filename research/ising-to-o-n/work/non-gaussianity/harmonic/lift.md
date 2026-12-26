# 两块分割迫使零场二荷在小窗上复制两份 Wick 平方

**研究推导，待复核。** 取[余图一访行](../continuation/link/response.md)和[分块投影](../continuation/link/copies.md)的全部假设。这里 $N=3,4$，三维最近邻零场单位球面，固定[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先取该温度的偶周期热力学极限，再在磁四点 Wick 反设 W 下沿可积二荷纪录取共同极限。纪录指数记作 $1<\rho_0<3/2$。下文的分割可以依赖全部旧场桥和实际时间。我们把分块投影放到**初图零场**的一个横向平面上，从而可以求出小窗的联合律。

## 结论

沿用主磁窗 $U=F_R$、宏观立方体 $\mathcal D$、场轴第一色和余图律 $\mathcal B_s$。强度为 $\sqrt{s/\tau}$，其中 $\tau$ 是主窗方差单位四阶亏损的平方根，$s$ 在任意固定正紧区间内。写 $\mathcal F$ 为旧桥资料，$a$ 为实际余表，$\gamma$ 为在 $a$ 上新抽一条 $U\to U$ 桥的端点联合概率，$\pi$ 为其边缘。假设存在 $\epsilon,\eta>0$ 和一列 $\delta_R\to0$，使下列事件 $A_R$ 的概率至少为 $\eta$，
$$
 \exists\,S_1\sqcup S_2=\mathcal D_R,\qquad
        \min_j\pi(S_j)\ge\epsilon,\qquad
           \gamma(S_1,S_2)+\gamma(S_2,S_1)\le\delta_R .
$$
这包括把 $s$ 在上述区间中任意抽样的情形。格盒记作 $\mathcal D_R$。如有需要，先沿进一步子列取极限。

取垂直于场轴的一张固定颜色平面，物理复自旋为 $Z=s^2+\mathrm i s^3$。写 $D(w)$ 为初图零场
$$
     Q_R(w)=\sum_i \frac{w(i/R)}{R^3b_R}\,Z_i^2
$$
的共同极限。磁核为 $G$，单份平方的系数为 $\alpha$，见[磁链 (2)–(3)](../tensor/apply.md#结论)。取两份独立的标准圆复高斯场 $\mathcal Z_1,\mathcal Z_2$，各自共轭协方差为 $G$。置
$$
   Y(w)=\alpha\sum_{j=1}^2:\mathcal Z_j^2:(w),\qquad
   \sigma(w)^2=2\alpha^2\int w(x)G(x-y)^2w(y)\,dx\,dy .
$$
因 $G^2$ 局部可积，平方可在二阶范数下由平滑定义。给定任意有限族光滑紧支非负非零函数 $\phi_l$，写 $w_{l,r}(x)=r^{-3}\phi_l(x/r)$，$\sigma_{l,r}=\sigma(w_{l,r})$。则对每个有界 Lipschitz 函数 $F$，
$$
 \boxed{\quad
   \mathbb E F\!\left(\big(D(w_{l,r})/\sigma_{l,r}\big)_l\right)
    -\mathbb E F\!\left(\big(Y(w_{l,r})/\sigma_{l,r}\big)_l\right)
                        \longrightarrow 0\qquad(r\downarrow0).
       \quad}                                                       \tag{1}
$$
所有固定阶联合矩之差也趋零。允许用一对分居镜面两侧的窗。结论只涉及初图零场极限律，已经去掉 $A_R$ 的筛选。对下文的 (6)，另可用[固定阶矩下界](../duplicate/window.md)和[匹配平方的比较](../duplicate/square.md)得出，免去振幅耦合。

## 把所有磁矩和一枚二荷的混合矩搬回初图

在充分大的有限偶周期图上作[振幅耦合 (7)–(8)](../continuation/link/density.md#同时耦合二点和同号四点)。给定 $\mathcal F$，在余图上抽横向平面平方振幅 $p_-$，再耦合初图零场的平面平方振幅 $p\ge p_-$。最后按 $p$ 上的 XY 条件律独立新抽角度。记联合期望为 $\mathbb E$，给定 $\mathcal F$ 后在新抽出的初图平面上取期望记作 $\langle\cdot\rangle_\uparrow$。不加条件时这个平面的**整个自旋边缘**恰是初图零场相应边缘。旧桥可以和它相关。

令 $Z_f=\sum_i f_i Z_i$，用格点权。对每个固定 $k\ge1$ 和固定非负光滑内支 $w$，有
$$
 \begin{aligned}
 &\mathbb E\sup_{|f_i|,|h_i|\le U}
 \left|(\langle\cdot\rangle_\uparrow-\langle\cdot\rangle_a)
               \left(\prod_{i=1}^k Z_{f_i}\bar Z_{h_i}\right)\right|\to0,\\
 &\mathbb E\sup_{|f|,|h|\le U}
 \left|(\langle\cdot\rangle_\uparrow-\langle\cdot\rangle_a)
                  \left(Q_R(w)\bar Z_f\bar Z_h\right)\right|\to0 .
 \end{aligned}                                                       \tag{2}
$$
上确界内各窗可依赖 $\mathcal F$。确实，固定位置后两类读数的条件角平均均为非负、随振幅逐坐标不减的量，包括重合点的全部振幅因子。这里用整荷余弦的 Ginibre 不等式。对 $p_-$ 按 $\mathcal F$ 条件平均便是 $\langle\cdot\rangle_a$，故相减后每个系数非负。两行的上确界均由全部磁窗取 $U$ 达到。

第一行的初图总量趋于 $k!$，用 $V_0(U,U)=1$、W 和[指定配对 (1)](../arrival/linear.md#结论)。余图由[主窗集中](../continuation/hidden/flow.md#结论)有 $V_a(U,U)\to1$、$d_a\to0$ 依概率，归一后用同一配对界得总量依概率也趋于 $k!$。因非负，均值下极限至少为 $k!$，由比较得等。第二行的两份总量分别为 $2B_0(U,U)$ 和 $2\mathbb E B_a(U,U)$，差趋零见[一访的平均值](../continuation/link/response.md#读一条新桥的平均值)。这就证明 (2)。不需要逐份角图的磁方差集中，也没有从二荷二点的单调性推断纯二荷高阶矩的差。

此处所用磁矩的有界性也可由 [D’Ambrosio，推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2) 对固定余表直接得到，把实际半径吸收到非负耦合和非负窗内即可。[Qiu，注 7.3](https://arxiv.org/pdf/2612.26587v1#page=31)的二次倾斜允许这种非负块权，但没有给出随 $\mathcal F$ 选择位置后的混合矩等式。这里用 (2) 处理这个问题。[D’Ambrosio 的正场强定理 1.4](https://hexagonmath.org/pdf/2612.07484v1#page=3)要求三维盒方差除以 $L^5$ 的极限为正，所选态的该极限[为零](../onset/block.md)，不能在这里指定 $G$ 为牛顿核。

## 筛选时的初图磁变量

在 $A_R$ 上可测地选择一份见证分割，置 $\lambda_{j,R}=\pi(S_j)$。实际使用的连续窗 $f$ 取格点权 $f(i/R)/(R^3\sqrt{g_R})$，各自绝对值由固定倍 $U$ 控制。在新抽出的初图平面上定义
$$
     W_{j,R}(f)=Z_{f\mathbf1_{S_j}}/\sqrt{\lambda_{j,R}} .
$$
记 $\mathbb E_A$ 为条件于 $A_R$ 的联合期望。则
$$
 \begin{aligned}
       (W_{1,R},W_{2,R}) &\ \Longrightarrow\
                     (\mathcal Z_1,\mathcal Z_2),\\
 \mathbb E_A Q_R(w)
               \overline{W_{j,R}(f)W_{j,R}(h)}
       &\longrightarrow 2\alpha\int w\,(Gf)(Gh).
 \end{aligned}                                                       \tag{3}
$$
第一行在任意有限组实连续窗上成立，包括全部固定阶矩。第二行同样用实窗。

说明分母的选择。依[每块的二点型](../continuation/link/copies.md#每块的二点型)，在 $A_R$ 上对每一对固定窗，按 $\mathcal B_s$ 条件概率有
$$
 \begin{aligned}
 V_a(f\mathbf1_{S_j},h\mathbf1_{S_k})
        &=\mathbf1_{\{j=k\}}\lambda_{j,R}G(f,h)+o_{\Pr}(1),\\
 B_a(f\mathbf1_{S_j},h\mathbf1_{S_j})
        &=\lambda_{j,R}\alpha\int w\,(Gf)(Gh)+o_{\Pr}(1).
 \end{aligned}
$$
确实，沿任一取到确定极限的好表列，每块核是 $G$ 的常数倍。该常数就是 $\lambda_{j,R}$ 的极限，因 $U$ 的连续单位收敛到 $F_0$，$G(F_0,F_0)=1$。这里 $F_0$ 表主特征函数。用有界连续窗逼近 $U$ 时，误差的余图二点型按期望受初图同一绝对误差的二点型控制，来自 (2) 的逐项方向。初图用算子范数和[主窗的二阶收敛](../continuation/weight/apply.md#主窗的收敛)即可。跨块误差用 $\delta_R$，筛选的代价至多 $\eta^{-1}$。若以上任一概率收敛失败，在失败集合内沿可数稠密测试和主窗逼近对角抽表，便与该确定列结论矛盾。

在余图上，第一行二点及指定配对估计给分块磁矩的 Wick 极限。非平衡词都为零。再用 (2) 传给 $\langle\cdot\rangle_\uparrow$，包括第二行的一访。可在 $A_R$ 上取均值，因为相应的初图条件矩一致可积。具体地，任一固定次的分块磁矩的绝对值由常数倍 $\langle|Z_U|^{2k}\rangle_\uparrow$ 控制。一访由常数倍 $\langle |Q_R(w)||Z_U|^2\rangle_\uparrow$ 控制，先对条件矩的荷表用非负性放大端窗，再在平均内取绝对值。常数只多用 $\lambda_{j,R}\ge\epsilon$。两界均有一致二阶矩，应用条件 Jensen、初图磁矩与[初图张量矩](../polar/uniform.md#平滑张量的矩)。高斯律由矩确定，得 (3)。

## 平移平均与二次投影

固定整数 $m$，取 $\mathcal D$ 内 $m$ 个互异点 $z_b$。对充分小的固定 $r>0$，把各个 $w_{l,r}$ 成组平移到 $z_b$，记为 $w_{bl}$，全都内支。置
$$
     R_{bl}=Q_R(w_{bl})/\sigma_{l,r},\qquad
     Y_{bl}=Y(w_{bl})/\sigma_{l,r}.
$$
在初图无条件下有
$$
    \lim_R\mathbb E|R_{bl}|^2\le2,\qquad
    \limsup_R\mathbb E|R_{bl}|^4\le C
$$
且 $C$ 与 $m,r,b,l$ 无关。第一式用 $K\le4\alpha^2G^2$。第二式先固定 $r$ 取矩极限，再用[二荷阶乘界 (2)](../frequency/residual.md#阶乘增长)，其中 Hilbert–Schmidt 范数恰是 $\sigma_{l,r}/(\sqrt2\alpha)$。

以下对 $H_b=|R_{bl}|^2$ 或 $H_b=F((R_{bl})_l)$ 都有
$$
 \limsup_{r\downarrow0}\limsup_R
 \left|\mathbb E_A\frac1m\sum_b H_b
              -\mathbb E\frac1m\sum_b H_b\right|
                   \le C_F(\eta m)^{-1/2}.                         \tag{4}
$$
这是因为去掉条件后的自旋边缘为初图零场。[选态](../../continuity/sphere.md#定理)的尾平凡性给平移混合，坐标面及面对角反射正性见[整层接合](../../continuity/glue.md)。可在热力学极限后用[任意块最大相关 (1)](../../continuity/maximal.md)，两个不同中心的读数间协方差至多 $C_F r/|z_b-z_c|$，对角项有界。格盒中心取整时可将支撑半径再加二。先固定 $m$ 取此上限再送 $r\downarrow0$，平均的方差上极限至多 $C_F^2/m$。用 $\Pr(A_R)\ge\eta$ 和 Cauchy 即得 (4)。这里对有限图的无条件局部量先取热力学极限，或按[有限体积对角列](../continuation/trace/posterior.md#单层实验)使其误差趋零，不对有限环面使用斜面反射。

对固定 $m,r$，各取 $\mathcal Z_j(f)\mathcal Z_j(h)$ 的有限线性组合 $P_{bl}$，使
$$
             \mathbb E|Y_{bl}-P_{bl}|^2\le t^2 .
$$
只用各自小窗邻域内的实连续磁窗。可按[分块投影的平方逼近](../continuation/link/copies.md#分别投影)先平滑再求积。在 $P_{bl}$ 中将各磁读数换成对应的 $W_{j,R}$ 得 $P_{bl,R}$。由 (3)，
$$
 \mathbb E_A |R_{bl}-P_{bl,R}|^2
     =\mathbb E_A|R_{bl}|^2-2+\mathbb E|Y_{bl}-P_{bl}|^2+o_R(1).
                                                                    \tag{5}
$$
确实，交叉项正好由一访给出，且 $\mathbb E|Y_{bl}|^2=2$。用 (4) 控制所有中心的首项平均，得到
$$
  \limsup_{r\downarrow0}\limsup_R
     \mathbb E_A\frac1m\sum_b |R_{bl}-P_{bl,R}|^2
       \le C(\eta m)^{-1/2}+t^2 .
$$
逼近可以依赖 $r$，因格距总在其后选择。由 (3) 及有界连续性，$\mathbb E_A F((P_{bl,R})_l)\to\mathbb E F((P_{bl})_l)$。对 $F$ 的经验平均先用 (4) 加上筛选，再按上述二阶误差换成高斯多项式。去掉两端的平移平均只用各自无条件极限的平移不变性。因此 (1) 左边绝对值上极限至多
$$
       C_{F,\eta}\big(m^{-1/4}+t\big).
$$
先令 $t\downarrow0$，再令 $m\to\infty$。归一化后的各固定阶高矩由同一二荷阶乘界及高斯二次型矩界一致控制，故截断可把 (1) 换成各固定阶联合矩。此处无需假定同一确定角图上纯二荷二阶差控制所有高阶差。

## 短距再定标

取 $\rho_0<\rho<3/2$。由二荷纪录的轴值估计及 $2\alpha^2 G^2\le K$，有 $G(te_1)\lesssim t^{-\rho_0}$ 于 $0<t\le1$。故 $t^\rho G(te_1)$ 在零点连续延拓为零。在每个 $[0,1/n]$ 取其正最大点 $r_n$，记 $g_n=G(r_ne_1)$，$G_n(x)=G(r_nx)/g_n$。由径向性和单调性，
$$
        G_n(x)\le\max(1,|x|^{-\rho}),\qquad G_n(e_1)=1 .
$$
每个 $G_n(x)$ 形如 $|x|^{-1}\int e^{-q|x|}\,dM_n(q)$，$M_n$ 非负。对每个 $a>0$，$\int e^{-aq}dM_n(q)$ 有界，故可取对角子列使 $G_n$ 在正距紧集上一致收敛到正 Yukawa 混合 $G_*$，且 $G_*(e_1)=1$。具体地，可先取 $e^{-q}dM_n$ 的概率弱极限，更小正指数的界给紧性、全部所需的尾控制和局部等度连续性。另有 $G_n\to G_*$ 于 $L^2_{\rm loc}$。

记 $\mathcal Z_{*,1},\mathcal Z_{*,2}$ 为核 $G_*$ 的独立圆复高斯场。于是
$$
  \boxed{\quad
    \left(\frac{D(w_{l,r_n})}{g_n}\right)_l
     \ \Longrightarrow\
     \left(\alpha\sum_{j=1}^2:\mathcal Z_{*,j}^2:(\phi_l)\right)_l .
         \quad}                                                     \tag{6}
$$
同样有各固定阶矩收敛。事实上 $\sigma_{l,r_n}/g_n$ 收敛到核 $G_*$ 下的单份平方范数，严格正且有限。对定标后的高斯平方，任何固定阶矩是以 $G_n$ 为边核的有限圈积之和。每圈至少两条边，限制到包含全部支撑的紧盒以后，由 Hilbert–Schmidt 范数收敛即得迹收敛。固定有限族的高斯二次型有零附近的指数矩，故可用矩确定律。结合 (1) 即得 (6)。

特别取实部，任意两根正交实色 $a,n$ 上的 $D_{aa}-D_{nn}$ 在此定标下有两份独立的 $\alpha(:X_a^2:-:X_n^2:)/2$ 之和的有限维律。这里用零场内部旋转。由[独立剩余张量 (1)](../frequency/residual.md#等式)，去掉原来的磁平方后，剩余对角差本身收敛到一份这样的独立平方差。可逐阶相减联合累积量，再用矩确定性，避免对可能为零的特征函数作除法。

## 排除两块与全耦合压力

取分别严格支在正负半空间的非负非零光滑紧支窗。由[反侧指数倾斜及伸缩](../onset/reflection.md#反侧的指数倾斜)，(6) 不可能成立。具体地，在 (6) 使用的再定标下，独立余张量的对角差若有上述一份平方差的两窗联合律，则负侧正倾斜在顶特征值的倒数处使正侧均值发散。反射不等式给此均值与剂量无关的有限上界。将反射不等式传给切极限只用有界非负测试、跨面核连续收敛、磁核的局部平方收敛及二次读数的一致二阶界，这些条件都由上节及 (1) 满足。无需在发散点附近交换极限和格点指数矩。

因此在本页的 W 及可积二荷纪录下，每个 $\epsilon>0$ 都有
$$
 \boxed{\quad
  \lim_{\delta\downarrow0}\limsup_R\sup_{s\in J}
     \Pr_{\mathcal B_s}\!\left\{
        \exists S,\quad \epsilon\le\pi(S)\le1-\epsilon,\quad
                  \gamma(S,S^c)\le\delta
                         \right\}=0 ,
      \quad}                                                        \tag{7}
$$
其中 $J$ 是任意固定正紧区间。反之可逐个 $R$ 选 $s$ 并取子列得到开头的 $A_R$，用 $\gamma$ 的对称性即可。

[余图端点对的密度紧性 (1)](../overlap/density.md#结论及压力推论)和 (7) 一起满足[端点转移的第二组检验](../continuation/hidden/mix.md#两个检验)。二点平方尾在这里[自动成立](../continuation/space/read.md)。于是 $N=3,4$ 全耦合均有精确压力。换用[双层极点的记号](../continuation/planes/pressure.md#矩阵极限)，沿任一取到单层零点剖面 $F$ 的共同子列，
$$
 \boxed{\quad
 \frac{\eta^N}{D^N}\,
   \mathbb E[e^W f(T_R)]
      \longrightarrow (2\pi)^{-N/2}
        \int_{\mathbb R^N}F(|u|^2)f(uu^{\mathsf T})\,du
       \quad}                                                       \tag{8}
$$
对任意有界连续 $f$ 成立。此式中 $\eta=d^{1/4}$，$D$ 是次特征值的谱乘积，$W$ 是双层重叠，均按引文使用。特别是四分量没有剩余的秩二质量。这一步尚未给出该压力与 W 的矛盾，也未保证存在无穷多个可积二荷纪录。
