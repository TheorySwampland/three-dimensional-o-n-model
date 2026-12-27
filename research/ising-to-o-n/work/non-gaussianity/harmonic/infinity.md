# 一枚远格点读出的局部有号测度

**研究推导，待复核。** 三维最近邻零场单位球面，任意固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取同温度周期热力学极限 $\pi$。设 W。记 $z=s^1+\mathrm i s^2$，$G(x)=\pi[z_0\bar z_x]$。下面的远点 $x$ 可沿任意方向、任意距离趋于无穷，不要求其距离是纪录。

## 结论

对每个实色轴 $e$，存在平移不变的局部实线性泛函 $\mathcal L_e$，对任意固定有限点集 $D$ 有
$$
 \boxed{\qquad
      \sup_{\substack{F=F(s_D)\ \text{可测}\\ |F|\le1}}
       \left|\frac{2\pi[s_x^e F]}{G(x)}-\mathcal L_e(F)\right|
                              \to0\qquad (|x|\to\infty).
           \qquad}                                                 \tag{1}
$$
收敛甚至对 $D$ 上相对于球面先验的密度成立，且在每个固定阶的连续微分范数中成立。$\mathcal L_e(1)=0$，$\mathcal L_e(s_j^e)=1$。对任意有限盒 $A$ 和任意有界局部 $F$ 有
$$
               \mathcal L_e(F)=\mathcal L_e(\gamma_A F)
$$
其中 $\gamma_A$ 是原 Gibbs 规格。因而在一盒上相对于 $\pi$ 边缘的密度只读最内边界层。这些局部有号测度彼此相容，**并非**整个配置空间上的有限有号测度，见末节。对[普通桥的有限前缀](infinite.md)，它们给出唯一的无穷远换端值。

## 一枚格点可以替代最远壳窗

由[定量空间旋转 (1)](../../../../phase-diagram/work/neutrality/rotation.md#结论)及[切面下界](../../periodic-threshold/chord.md#一轴向读数和标签链)，$G(x)$ 在 $R=|x|_2$ 上等于轴向正谱插值 $g(R)$ 加 $O(R^{-5/2}\log^7(2R))$，且 $g(R)\gtrsim R^{-2}$。这里已将单轴插值按两实轴之和取相同倍数，端点二点不可和由[选态](../../continuity/endpoint.md#定理)给出。对数凸性和 $g(R/2)=O(1)$ 给
$$
         |(\log g)'(R)|\le 2R^{-1}\log[g(R/2)/g(R)]
                                     \lesssim R^{-1}\log(2R).
$$
故任一 $s$ 满足 $s\log R/R\to0$ 时，
$$
     G(x-y)/G(x)\to1\quad (|y|\le Cs\text{ 一致，任意固定 }C).
                                                                    \tag{2}
$$

比较两列远点 $x,x'$。取同一个趋于无穷的宽二荷纪录 $s$，$3/2<\rho<2$，使 (2) 对两列都成立。[二荷上指数下界](../returnpath/midpoint.md)给 $p\ge9/8$，故可取 $15/8<\rho<2$ 及充分慢的纪录列。按[经过中层](relay.md#中层单位和一条实段)用 $g_s=G(se_1)$、$K=G/g_s$、$S_i=z_i/\sqrt{g_s}$，外腿取
$$
             w=\frac{g_s}{G(x)}\delta_x,\qquad X=-\mathrm i\bar S_w .
$$
则 $K(w,i)\to1$ 在中层每个固定盒一致。另一远点同理。以下取中层磁核的共同子列即可。

## 任意固定局部色场

在 $D$ 上取实参数 $p_i,q_i>0$ 和实向量 $v_i\in\mathbb R^{N-2}$，满足 $4p_i q_i>|v_i|^2$。同时令 $\sum_i p_i=1$，最后可整体缩放恢复。写 $s_i^\perp=(s_i^3,\ldots,s_i^N)$，对任意 $a>0$ 置
$$
   T_a=\sum_{i\in D}
          [-\mathrm i(a p_i z_i+a^{-1}q_i\bar z_i)+v_i\cdot s_i^\perp],
   \qquad \Lambda=g_s^{-1/2},\qquad Y=\Lambda T_a .
$$
$Y$ 是[实锥方向](../blocktilt/boost.md#实锥)。按第一平面的总荷配平，$\pi e^{u T_a}$ 与 $a$ 无关，在某个固定 $|u|\le 2c$ 没有零点。对 $j$ 在 $D$ 之外，记
$$
  L_j(u)=\frac{\mathrm i\,\pi[\bar z_j e^{u T_1}]}
                       {u\,G(j)\pi e^{u T_1}},\qquad
  \widetilde L_j(u)=\frac{\mathrm i\,\pi[z_j e^{u T_1}]}
                       {u\,G(j)\pi e^{u T_1}} .
$$
零位按连续定义。记 $\pi_u=e^{u T_a}\pi/(\pi e^{u T_a})$。仍在中层固定穿孔紧盒上取
$U_j=(-\mathrm i S_j,-\mathrm i\bar S_j)/\sqrt n$，$n=s^3$。则
$$
   \pi_u X=-au\,L_x(u)/\Lambda,\qquad
   \pi_u U_j=-\frac{u K(j,0)}{\Lambda\sqrt n}
                   \big(a^{-1}\widetilde L_j(u),a L_j(u)\big).
                                                                    \tag{3}
$$
$L_j(0)=\sum_i p_i G(j-i)/G(j)\to1$，$\widetilde L_j(0)\to\sum_i q_i$。两函数在复盘 $|u|\le c$ 统一有界。确实 $u L_j(u)$ 及 $u\widetilde L_j(u)$ 有非负虚部的一元表示，来自沿 $T_1$ 的[相邻商留数](../forecast/factor.md#一张有限表)。在稳定逼近中各极点均在 $[-2c,2c]$ 外，零位值为零，故盘内的模至多为 $2|u|$ 乘零位斜率。先固定 $j$ 过逼近即可。这也统一控制略小盘上的导数。

核对[实段传递 (1)](pass.md#设定)的其余条件。$X$ 的单腿初值只需中层普通行趋一，见[磁矩阵的初始界](relay.md#磁矩阵的初始界)。涉及 $Y$ 的导数用 (3)。对 $J_i=-\mathrm i S_i,-\mathrm i\bar S_i$ 或 $X$，以及报告格点的 $J_j$，仍有
$$
            |\kappa(Y,Y,J_i,J_j)|
                       \lesssim_{a,D,T_1}1+\Lambda\sqrt{K_{ij}} ,
$$
$i$ 表 $X$ 时以 $w$ 作格点权。具体地，把两个 $Y$ 展开到 $D$ 的两点 $l,m$，按[三个配对的分解](../summable/average.md#两对变量的正性)只需估计 $B_S(l,m;i,j)$ 与 $B_S(l,i;m,j)$ 及交换 $i,j$ 的式子。首项由第一对 Cauchy 及 $K(l,i),K(m,j)$ 等均有界即得。另一项的平方至多
$$
      B_S(l,l;m,j)B_S(i,i;m,j)
             \lesssim \Lambda^2 K_{ij},
$$
因为 $K(l,m)=O(\Lambda^2)$。沿线单腿的 $l_i=O(1)$，$q_i=O(\Lambda^2)$ 也可由 (3) 对应的导数直接读出。故同[中层的 (3)](relay.md#磁矩阵的初始界)用两份实平方即可。沿线四阶只用 $T_1$，所以 $c$ 可与 $a$ 无关。

## 两个远点取同一极限

按[一份报告中的两条响应](relay.md#一份报告中的两条响应)用中层的向内扇面，参考行为 $(\mathcal G,1)$。传递式除以 $a$ 并在每份固定报告下先送格距再令 $a\to\infty$。因 (3)，$\widetilde L_j$ 只出现在带 $a^{-2}$ 的项中。该文 (4) 对这里的
$$
  E_x(u)=L_x(u)-\frac1{2n}
          \left\langle c^+ K(w,\cdot),\Gamma^{-1}
                                 c^- K(0,\cdot)L_\cdot(u)\right\rangle
$$
原样成立。$L_j(0)\to1$ 与 $L_x(0)\to1$ 的误差在固定扇面上先消失。增加球数后 $E_x(0)$ 趋零。两列远点的内积之差已在每个固定扇面上趋零，因为 $K(w,\cdot)$ 都趋一。于是所有 $0<|u|\le c/2$ 有 $L_x(u)-L_{x'}(u)\to0$。这对原序列成立，因任一子列可再取所需磁核极限。

由统一复盘界，此差的每个固定阶系数也趋零。乘回 $u\pi e^{uT_1}$，得到
$\pi[\bar z_x T_1^k]/G(x)$ 有唯一极限。对所有实开锥内的 $T_1$ 成立，归一 $\sum p_i=1$ 用齐次性去掉。因此有限次多项式插值确定每个实色坐标单项式的极限。取实部、虚部再旋转轴，(1) 对多项式得证。

## 从多项式到实密度

记 $\partial^+D$ 为盒外邻点。给定外部全部自旋，$D$ 的规格密度为
$$
  P_D(v;s_{\partial^+D})
   =\frac1{Z_D(s_{\partial^+D})}\exp\left\{
       \beta_*\sum_{\langle i,j\rangle\subset D}v_i\cdot v_j+
       \beta_*\sum_{\substack{i\in D,\ j\notin D\\i\sim j}}
                                                 v_i\cdot s_j\right\}.
$$
$v$ 在球面的固定邻域内，所有 $v$ 导数及其对外部变量的一次导数都一致有界，常数可依赖 $D$ 和阶数，分母有严格正底。$x$ 在盒外时，(1) 左端测试前的有号密度就是 $2\pi[s_x^e P_D(v;s_{\partial^+D})]/G(x)$。

对外邻点上任一 Lipschitz 函数 $J$ 有
$$
   |\pi[s_x^e J]|\le\operatorname{Lip}(J)
                     \sum_{j\in\partial^+D}\pi[s_x^e s_j^e] .
$$
先在有限周期图上给定横轴和 $|s^e|$，沿[一色的符号簇](../reconnect/sign.md#两轴的独立符号)只反转 $x$ 所在整簇的符号。由反转前后求差再除二，右端各项即 $|s_x^e s_j^e|$ 乘同簇指示的平均。再送体积即可。用此式于 $P_D$ 各阶导数，(2) 给出归一密度的逐阶一致界。由紧性和多项式的稠密性，每个固定微分范数下都有唯一极限。这证明 (1)。

平移不变性由 (2) 给出，有限规格的相容性直接由 $x$ 终在盒外得到。在盒 $D$ 内只保留最内边界层，其余位置可按给边界的原规格积分，对 $\pi$ 及极限有号测度都成立。因此两者的密度比只读那一层。

## 总变差必须发散

令 $f_R$ 为 $Q_R$ 上均匀概率窗，$V_R=G(f_R,f_R)$。取 $u=c_1/\sqrt{V_R}$，其中 $c_1>0$ 为充分小的绝对常数。则
$$
        \mathcal L_e\big(\sin(2u s^e_{f_R})\big)
                             \gtrsim 1/\sqrt{V_R}.                  \tag{4}
$$
事实上 $\pi\cos(2u s^e_{f_R})\ge1-u^2 V_R$。单窗的根表一次和为 $V_R$，各根模倒数至多 $V_R$。沿 $2\mathrm i u s^e_{f_R}$ 的单腿留数式每个分母为 $1-u^2\gamma$，介于 $1-c_1^2$ 与一之间。因此
$$
   \pi[s_x^e\sin(2u s^e_{f_R})]\ge
        (1-c_1^2) u\,G(x,f_R).
$$
先送 $|x|\to\infty$ 即得 (4)。又 $V_R\to0$ 由[端点上界](../../continuity/endpoint.md#定理)。故不存在总变差有限的全格有号测度以这些局部有号测度为边缘。
