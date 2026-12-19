# 横越右端再回到同一左标号

以下是[一格剩余力](../ising-ii/force.md)的另一种端点表示。只需同时取两个给定的右端场，不需从零到无穷积分右场。右端无场和右端正交分别给出同一组配对振幅的平方和、和的平方。两种表示的配分函数也不同。

## 两个平行场强

在任意有限铁磁 XY 图上给两组不交的点 $L,H$ 加场。左组的场均沿第一轴，写作 $h_i>0$。右组的场在两份模型中分别为 $v_j,w_j$，均沿第一轴，$v_j\ge |w_j|$。其余点无场。以 $+$ 和 $0$ 作为两模型下标，后者也允许 $w\ne0$。记 $m_i=\langle X_i\rangle$、$K_{ij}=\langle Y_iY_j\rangle$，其中 $X_i=\cos\theta_i,Y_i=\sin\theta_i$。在左组定义
$$
 A_i=m_{+,i}-m_{0,i},\qquad
 D_{ik}=h_i h_k(K_{0,ik}-K_{+,ik})+\mathbf1_{i=k}h_i A_i.
$$

构造两层配对图。展开每条原边的指数，次数 $l_e$ 在上下两层**相同**，外面的系数只有一份 $(2J_e)^{l_e}/l_e!$。每个 $i\in L$ 也在上下两层各加 $l_i$ 条外腿，外面系数 $(2h_i)^{l_i}/l_i!$。上下外腿按同一标号 $a=1,\ldots,l_i$ 对应。每个 $j\in H$ 在上下两个副本间加入 $b_j$ 条竖边，竖边有两种颜色 $X,Y$，权分别为 $v_j+w_j,v_j-w_j$，再乘 $1/b_j!$。各层的每个点都在全部半边上配对，度数 $2k$ 给分母 $2^k k!$，奇度权为零。沿配对得到的每条轨道只许一种颜色，所有未指定的左外腿用 $X$，没有指定色的闭迹对两色求和。无竖边的闭迹给权 $2$。各步都使用有标号边，不另计轨道方向。通常的配分权取所有左腿都是 $X$。

计算 $D_{ik}$ 时，对 $i$ 的一个上层标号与 $k$ 的一个下层标号，改指定这两条腿为 $Y$，其余左腿仍为 $X$。对所有这样的选择求和，并除以通常的配分权。这个读数恰等于 $D_{ik}$。若只收 $i=k$ 且上下标号相同的选择，则恰等于 $h_i A_i$。不同层的两条 $Y$ 腿必须由一条经过奇数条竖边的开迹相连。

**证明。** 令两份独立的角度为 $\theta=\alpha-\delta$、$\theta'=\alpha+\delta$。乘积 Haar 积分不变，指数变为
$$
 2\sum_e J_e\cos\nabla_e\alpha\cos\nabla_e\delta
 +2\sum_{i\in L}h_i\cos\alpha_i\cos\delta_i
 +\sum_{j\in H}\big[(v_j+w_j)\cos\alpha_j\cos\delta_j
                   +(v_j-w_j)\sin\alpha_j\sin\delta_j\big].          \tag{1}
$$
于是所列展开的总权为 $Z_+ Z_0$，单点偶矩给出配对分母。由于 $X_i-X_i'=2\sin\alpha_i\sin\delta_i$，在 $i$ 改一对相同标号的颜色并求和，权 $2h_i$ 乘以正弦插入，恰得 $h_i A_i$。改不同标号时，令 $B_i=\sin\alpha_i\cos\delta_i$、$C_i=\cos\alpha_i\sin\delta_i$，标记给 $4h_i h_k\langle B_i C_k\rangle$。两角层交换对称，且 $Y_i=B_i-C_i$、$Y_i'=B_i+C_i$，故这项正是 $h_i h_k(K_{0,ik}-K_{+,ik})$。$i=k$ 时先选两个互异的有序标号，下降阶乘给同样的系数。

对于 $w=0$，两种竖边颜色权相同。给定无色配对图，两条标记腿若连通，改色不影响权。因此此时是原配对概率下的计数期望。对 $0\le w\le v$，则要对所计开迹 $\gamma$ 的每次竖边穿越额外乘 $(v_j-w_j)/(v_j+w_j)$，权为零的竖边不出现。由此还可在一对固定的不同强度间表示 $D$，而不需要选择改变右场的顺序。

## 右端无场的回返公式

这里取 $w=0$。记 $N$ 为所有上层左腿与下层左腿之间的开迹数，$N_{=}$ 为其中两个外腿所在点、标号都相同者的条数。两条这样的迹不能共用一条上层腿。定义 $T=h^{\mathsf T}K_{+,LH}v$，由两份转角 Ward 恒等式及上面的计数，
$$
 \boxed{\quad \mathbb E N=T,\qquad
         \mathbb E N_{=}=\sum_i h_i(m_{+,i}-m_{0,i}).\quad}         \tag{2}
$$
特别地，在[剩余力的有限柱](../ising-ii/force.md#移动一层)中，令左场 $h_i=u$，右场 $v$ 在第 $n$ 层，先送 $v\to\infty$，再送右侧自由的额外层数趋于无穷。对固定横截面，
$$
 D_n-D_{n+1}=\int_\beta^\infty \lim\mathbb E N_{=}\,\frac{du}{u},
 \qquad T_n(u)=\lim\mathbb E N .                                   \tag{3}
$$
这里的极限均由有限图等式的右端自旋期望给出，在 $u$ 积分中只使用已有的磁化公式。因而不需构造发散度数的极限配对。比例 $\mathbb E N_{=}/\mathbb E N$ 是按所有穿越迹计数后，回到原标号的概率。

## 右端的颜色子集

保持 $w=0$。固定次数 $l,b$，称右端竖边的标号集合为 $B$。在**单层**上，把所有 $b$ 条竖边当成外腿。对 $S\subseteq B$，只把 $S$ 的右腿指定为 $Y$，其余右腿为 $X$。记全部左腿为 $X$ 时的单层配对权为 $U(S)$，把左腿 $a$ 改成 $Y$ 时的单层权为 $V_a(S)$。权中含各点配对分母和内部闭迹的 $2$，不含边场系数。于是 $U$ 只在偶集有支撑，$V_a$ 只在奇集有支撑。写
$$
 d\mu(l,b)=\prod_e\frac{(2J_e)^{l_e}}{l_e!}
     \prod_{i\in L}\frac{(2h_i)^{l_i}}{l_i!}
     \prod_{j\in H}\frac{v_j^{b_j}}{b_j!}
$$
乘以计数测度，约定 $a\in i$ 是左点 $i$ 处的外腿。按竖边颜色分组得
$$
 \begin{aligned}
 Z_+ Z_0&=\int\sum_S U(S)^2\,d\mu,\\
 Z_+ Z_0\, h_i A_i&=\int\sum_{a\in i}\sum_S V_a(S)^2\,d\mu,\\
 Z_+ Z_0\,D_{ik}&=\int\sum_S
                \left(\sum_{a\in i} V_a(S)\right)
                \left(\sum_{a\in k} V_a(S)\right)d\mu .               \tag{4}
 \end{aligned}
$$
这同时给出 $D$ 的非负 Gram 分解。注意不能逐个 $S$ 用 $U(S)$ 作分母。事实上在 $w=0$ 时每条标记开迹可反色，故只要 $V_a(S)>0$，反色就得到至少一个非零的 $U(S')$，但必有 $S'\ne S$。

## 右端转角与同一振幅

把第二份的右场换成与第一份同样大小的 $v$，但与第一轴成角 $\phi$，$0<\phi\le\pi/2$，记为下标 $\phi$。左端不变。取
$$
 \theta=\alpha-\delta,\qquad \theta'=\alpha+\delta.
$$
则 (1) 的右端项换成 $2\sum_jv_j\cos(\alpha_j-\phi/2)\cos(\delta_j-\phi/2)$。在同一 $d\mu$ 上记 $q=\tan(\phi/2)$，定义
$$
 U(q)=\sum_S U(S)q^{|S|},\qquad V_a(q)=\sum_S V_a(S)q^{|S|},
 \qquad d\mu_\phi=(1+\cos\phi)^{|B|}d\mu .
$$
于是与 (4) 同样的插入给
$$
 \begin{aligned}
 Z_+ Z_\phi &=\int U(q)^2\,d\mu_\phi,\\
 Z_+ Z_\phi\,h_i(m_{+,i}-m_{\phi,i})
 &=\int\sum_{a\in i}V_a(q)^2\,d\mu_\phi.                            \tag{5}
 \end{aligned}
$$
特别地 $\phi=\pi/2$ 时 $q=1$ 且 $\mu_\phi=\mu$。(4) 中对 $S$ 的平方和被换成和的平方，分母与分子都作这一替换。

以 $U(q)^2 d\mu_\phi/(Z_+ Z_\phi)$ 为概率律。给定次数，在单层按普通配对权取样，所有右腿的方向改成与第一轴成角 $\phi/2$，每条左右贯通迹乘 $\cos(\phi/2)$，其余开迹乘一。写 $p_a$ 为左腿 $a$ 的配对终点在右边的条件概率。改变这一左腿到 $Y$ 方向时，只有它原先接到右腿的配对有贡献，故 $V_a(q)/U(q)=q p_a$。对所有有贡献的次数，$U(q)>0$。定义 $\xi_i=q\sum_{a\in i}p_a$，则
$$
 \boxed{\begin{aligned}
 h_i(m_{+,i}-m_{\phi,i})&=q^2\,\mathbb E_\phi\sum_{a\in i}p_a^2,\\
 h_i\langle Y_i\rangle_\phi &=\mathbb E_\phi\xi_i,\\
 h_i h_k[\operatorname{Cov}_\phi(Y_i,Y_k)-K_{+,ik}]
 +\mathbf1_{i=k}h_i(m_{+,i}-m_{\phi,i})
 &=\operatorname{Cov}_\phi^{\rm 图}(\xi_i,\xi_k).
 \end{aligned}}                                                      \tag{6}
$$
第二行的单标记插入是 $2h_i B_i$，由两角层交换和 $Y_i'=B_i+C_i$ 得出。最后一行先用不同层的两标记和 (4) 同样推出未中心化的等式，再减去均值乘积。这是[相位 Hessian 上界](../continuity/cumulant.md#四阶张量)在一类真实偏移上的显式协方差。未中心化的左侧还逐项非负。

## 正交与无场的差

令 $F(c)$ 为两组场夹角余弦 $c$ 的配分函数，$T=(\log F)'(1)$。正交场的 $X$ 磁化不超过无右场时的 $X$ 磁化，这是[双分量幅度的正关联](../ising-ii/weak.md#对转角求导)。故
$$
 h_i A_i\le h_i(m_{+,i}-m_{\pi/2,i})
             =\mathbb E_{\pi/2}\sum_{a\in i}p_a^2.
$$
另一方面整体转角和 (6) 给
$$
 \mathbb E_{\pi/2}\sum_{i,a\in i}p_a=(\log F)'(0)\in[T,2T],
 \quad
 \operatorname{Var}_{\pi/2}\left(\sum_i\xi_i\right)=T+(\log F)''(0)
 \in[0,T].                                                           \tag{7}
$$
后式的二阶导数在左场共同旋转时读出，再用[相对角乘积](../lee/phase/angle.md)的对数凹性。右场正交时的条件端点质量因而有受控的总方差，未必有受控的局部平方和。

在 (3) 的端层平板上写
$$
 F_n^\perp=\log\frac{K^n(\mathbf0,\mathbf0)}
                     {K^n(\mathbf0,\boldsymbol{\pi/2})}.
$$
直接对 $u$ 从 $\beta$ 积分至无穷给
$$
 0\le D_n-D_{n+1}\le F_n^\perp-F_{n+1}^\perp
 =\int_\beta^\infty \lim\mathbb E_{\pi/2}\sum_{i,a\in i}p_a^2\,\frac{du}u . \tag{8}
$$
这里 $K$ 为平板传递核，$F_n^\perp$ 对固定横截面定义。直接把 (8) 右端当作剩余力的充分小量，会损失一个重要差别。事实上 $t_n\le F_n^\perp\le2\log(2)t_n$，且固定中层给 $2s_{2n}\le s_n$。故从 $n$ 到 $2n$ 的正交右端积分总和除以面积，在横向极限至少为 $(1-\log 2)s_n$。要在这个尺度上得到相对 $s_n$ 趋零的改进，需要用 (4) 与 (5) 的差别，或直接控制回返。本文没有证明所需的回返界。

## 按右腿逐个取随机符号

仍令 $w=0$。还有一个实变量插值，可以把 (4) 和 (5) 在 $\phi=\pi/2$ 的情形相连。对各条右腿 $c$ 先取独立符号 $\sigma_c$，均值为 $t_{j(c)}\in[-1,1]$，$j(c)$ 是这条腿所在的点。记
$$
 \widehat U(\sigma)=\sum_S U(S)\prod_{c\in S}\sigma_c,\qquad
 \widehat V_a(\sigma)=\sum_S V_a(S)\prod_{c\in S}\sigma_c .
$$
这相当于单层每个右腿用方向向量 $(1,\sigma_c)$。两条右腿彼此接通的权为 $1+\sigma_c\sigma_d$，接到普通左腿的权为一。故 $\widehat U\ge0$，$|\widehat V_a|\le\widehat U$。记 $r_a=\widehat V_a/\widehat U$，零分母时取零。它是单层给定次数、符号后，左腿 $a$ 的搭档若在右端则读其符号、否则取零的条件均值。

用 $d\mu$、符号的乘积律和额外权 $\widehat U^2$ 抽图，归一化后记期望为 $\mathcal E_t$。第二份模型右端改用 $v_j t_jY_j$，记新下标为 $tY$，左场照旧。则归一化常数和两种插入为
$$
 \begin{aligned}
 \int \mathbb E_{\rm 符号}\widehat U^2\,d\mu&=Z_+ Z_{tY},\\
 \mathcal E_t\sum_{a\in i}r_a^2&=h_i(m_{+,i}-m_{tY,i}),\\
 \mathcal E_t\sum_{a\in i}r_a&=h_i\langle Y_i\rangle_{tY}.
 \end{aligned}                                                       \tag{9}
$$
确实，两层同一右腿的乘积对符号平均后恰是
$$
 (\cos\alpha_j\cos\delta_j+\sin\alpha_j\sin\delta_j)
 +t_j(\sin\alpha_j\cos\delta_j+\cos\alpha_j\sin\delta_j)
 =X_j+t_jY'_j .
$$
其余按 (6) 插入。$t=0$ 的正交符号单项式给出 (4)，$t=\mathbf1$ 给出 (5) 的正交端。两种情形的图律已经随 $t$ 改变。

还有完整的符号和读取。令 $G_j=\sum_{c\in j}\sigma_c$，$R_i=\sum_{a\in i}r_a$。以 $Z_X(b)$、$Z_Y(b)$ 分别表示左场固定为 $h$、右端按 $b$ 加在第一、第二轴的配分。对任意实 $d=(d_j)_{j\in H}$，
$$
 \begin{aligned}
 \mathcal E_0 e^{d\cdot G}
   &=\frac{Z_X(v\cosh d)Z_Y(v\sinh d)}{Z_+ Z_0},\\
 \frac{\mathcal E_0(R_i e^{d\cdot G})}{\mathcal E_0 e^{d\cdot G}}
   &=h_i\langle Y_i\rangle_{Y(v\sinh d)} .                           \tag{10}
 \end{aligned}
$$
右边乘法按分量取。证明只须把每个符号的原始权改乘 $e^{d_j\sigma}$，上面的右腿乘积变成 $X_j\cosh d_j+Y'_j\sinh d_j$。从 (4)、(10) 得到一个明示的联合协方差
$$
 \operatorname{Cov}_{\mathcal E_0}(R,G)=
 \begin{pmatrix}
 D & H_L K_{0,LH}H_R\\
 H_R K_{0,HL} H_L & H_R K_{0,HH}H_R+\operatorname{diag}(v_j m_{+,j})
 \end{pmatrix},                                                     \tag{11}
$$
其中 $H_L=\operatorname{diag}(h),H_R=\operatorname{diag}(v)$。左侧表示拼接向量的协方差矩阵。分块作 Schur 补给出回返矩阵的下界。相应的上界不能仅由符号平均后的单腿均值推出。

## 两个端角配分之比

与[端角最大值原理](../embedding/cone.md)相接。仍在 $w=0$ 的图上，$Z_+(\theta)$ 表示左场的各个角是 $\theta_i$，右场为 $v$，$Z_0(\theta)$ 则右端无场。设 $0\le\theta_i\le s<\pi/2$。在上述两层配对图中，所有左外腿在上下两层都用角 $\theta_i/2$，每条开迹因而乘其两端夹角的余弦。按此权归一化记期望为 $\mathbb E_*$。对每条从上层 $i$ 到下层 $k$ 的开迹 $\gamma$，写 $d_\gamma=(\theta_i-\theta_k)/2$、$b_\gamma=(\theta_i+\theta_k)/2$。有
$$
 \begin{aligned}
 \log\frac{Z_0(\theta)Z_+(0)}{Z_0(0)Z_+(\theta)}
 &= -\log\mathbb E_*\prod_{\gamma}
           \frac{\cos b_\gamma}{\cos d_\gamma}\\
 &\le C_s\,\mathbb E_*\sum_{\gamma}\theta_i\theta_k .               \tag{12}
 \end{aligned}
$$
只计跨层开迹。确实原分子的两层角相同，分母把下层角改成负号。层内开迹无变化，跨层开迹给所列比值。对数 Jensen 后用 $\cos d_\gamma-\cos b_\gamma=2\sin(\theta_i/2)\sin(\theta_k/2)$ 及 $\cos b_\gamma\ge\cos s$。若令 $v$ 趋于无穷，左侧给出完全固定右层时的比较量，右侧先以有限强度解释。

当全部 $\theta_i=0$，从指定上层点 $i$ 出发的跨层开迹数均值正是 $h_i(K_{+,LH}v)_i$，由 (2) 的逐行形式得到。角度不齐时，不能直接把 (12) 的右侧均值换成零角均值。例如给上下两组角分别增加和减去 $t/2$，得到精确式
$$
 \mathbb E_*\prod_\gamma (\cos t-\tan d_\gamma\sin t)
       =Z_+(t\mathbf1)/Z_+(0).
$$
取纯虚 $t$ 时各项可有复相抵消，所以该式并不直接给出开迹数的指数矩上界。

还能读出逐点比较所差的协方差。对每条开迹任选两端的次序 $a,b$，层号 $\epsilon_a,\epsilon_b$ 在上下层分别为 $1,-1$。记
$$
 d_{ab}=(\theta_{i(a)}-\theta_{i(b)})/2,\qquad
 c_{ab}(f)=(\epsilon_a f_{i(a)}-\epsilon_b f_{i(b)})/2,
 \qquad L_f=\sum_{ab}\tan d_{ab}\, c_{ab}(f).
$$
这里求和包含同层开迹。把各腿的角度增量取为 $\epsilon_a f_{i(a)}/2$，仍只会改变 $Z_+$ 的左场角。对数配分在方向 $f,\mathbf1$ 作混合二阶微分，得到
$$
 \mathbb E_*\sum_{\gamma:i\to k}
       \frac{f_i+f_k}{2}\sec^2 d_\gamma
 =\sum_i f_i h_i(K_{+,LH}v)_i+
       \operatorname{Cov}_*(L_f,L_{\mathbf1}).
$$
左边只剩跨层开迹，因为同层的 $c_{ab}(\mathbf1)=0$。在 (12) 后取 $f_i=\theta_i^2$，因 $\theta_i\theta_k\le(f_i+f_k)/2$，若能把协方差从上方控制在同式的第一项以内或其固定倍数，就能得到按点的二次平均上界。
