# 相距宏观距离的两个净一荷盒缝渐近独立

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送偶周期图热力学极限。假设 W，$R\to\infty$ 是[可积二荷牛顿纪录](../plateau/selector.md)，$G(x)=1/|x|$，$\alpha=1/\sqrt2$。写 $z=s^1+\mathrm i s^2$，$g_R=\langle z_0\bar z_{R e_1}\rangle$，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$。本页不要求 $R g_R$ 或 $b_R/g_R$ 有正下界。

## 结论

取中心在 $0$ 和 $Re_1$、半径均为 $o(R)$ 的两个格点盒，盒内分别放 $z_P,\bar z_Q$，$P,Q$ 为任意格点概率。沿每个盒的全部出盒边作[实横场割缝](../plateau/seamfield.md#平面副本与实高斯变量)。第一盒要在缝上配平一枚正腿，第二盒配平一枚负腿。以 $h,k$ 为两份各自的 $[0,1]$ 值可测筛选，允许依赖 $R$，可读整张缝的副本和横场。依[局部函数](../arrival/weight.md#读出盒缝的局部函数)把加筛选的缝作用除以原缝作用，记所得局部函数为 $L_h,L_k$。令
$$
       A=L_h z_P/\sqrt{g_R},\quad B=L_k\bar z_Q/\sqrt{g_R},
         \qquad Z(x)=z_{[Rx]}/\sqrt{g_R},\qquad a=0,\ b=e_1 .
$$
则
$$
 \boxed{\qquad
     \langle AB\rangle
         =\langle A\overline{Z(b)}\rangle\,\langle Z(a) B\rangle+o(1).
       \qquad}                                                       \tag{1}
$$
因此在加入 $z_P\bar z_Q$ 后按总质量归一的两缝正概率下，两套缝记录的任意两个事件的协方差一致趋零。这里指两个各自事件，不主张联合律和两边乘积律的总变差趋零。

## 局部筛选的正性

所有局部函数都可先在有限图上定义，再按[盒缝热力学极限](../arrival/weight.md#测度及热力学极限)使用。筛选在其它净荷上置零，每个 $L$ 有平面荷零，作用在盒与邻点上。以下使用三点。

1. 在各筛选盒外再放任意普通平面荷腿，所得矩非负，且至多为去掉全部筛选的矩。允许有多张不交盒缝，反射加共轭时交换相应正负副本即可。确实固定各点横向真实坐标 $(s^3,\ldots,s^N)$ 及各缝实高斯，平面角展开逐项非负。
2. 对于只读全部横向真实坐标的任意非负有界函数 $T$，$\langle AB T\rangle\ge0$，原因相同。尤其对只读横向坐标的实变量 $W$ 有
   $$
                     \langle AB W\rangle^2
                          \le\langle AB\rangle\langle AB W^2\rangle .
                                                                     \tag{2}
   $$
3. 普通平面荷矩可由[多标签交换](../../large-charge/labelexchange.md#多标签交换)反复取一张空表，上控为固定常数乘所有正负配对的二点积之和。因此分离紧区内，$A,B$ 和任意固定数目的 $Z,\bar Z$ 标签的矩一致有界。若整组标签反射到与原组有正距的一侧，对整组的反射范数也有同样的界。普通腿按固定光滑窗平均时，允许这些普通腿互相接近，因为任一配对积都是不同变量的二点乘积，普通二点在定标体积下可积且小对角质量一致消失。

取进一步子列，使下列三数和所需有限标签表的分离核弱星极限存在，
$$
       u=\lim\langle A\overline{Z(b)}\rangle,\qquad
       v=\lim\langle Z(a) B\rangle,\qquad
       w=\lim\langle AB\rangle .
$$
这三数都在 $[0,1]$ 中。单个普通标签在离开筛选盒的紧区上还可取逐位置的极限，因[跨空带微分](../../continuity/prediction.md#跨空带的微分)给等度连续。以下证明 $w=uv$。

## 普通腿分别调和

以 $H$ 表任一分离核的极限，允许有一枚、两枚筛选端或均无。若一个普通腿 $x$ 可由坐标面与其余全部点分开，则 $\Delta_x H=0$。确实给 $x$ 放光滑 $\Delta\phi$ 窗，在分离面上的反射平方趋于 $G(\Delta\phi,\Theta\Delta\phi)=0$。另一侧的反射范数由上段控制。

说明全部普通位置在离开重合处都可分别取调和延拓。以下取一根横轴如第二轴，先看 $x_2>0$，普通位置的第二坐标互不相同。两枚筛选端的第二坐标都是零。按第二坐标超过 $x_2$ 的普通腿数归纳。零根时已经成立。若有若干根，取最高者 $y$，固定 $x$ 与其它普通位置的充分小的分离测试盒。在包住这些盒及筛选端的最小闭直角盒以外，$y$ 可分离，故把 $x$ 的测试取 $\Delta\phi$ 并对其余变量积分后，所得是 $y$ 的调和函数。在这外部区域中有开集让 $y_2$ 低于 $x_2$ 且不与其它高度相近，另一根坐标充分远即可。在该开集上，超过 $x_2$ 的腿少一根，故函数为零。外部连通，唯一延拓给出原位置的结论。

负向和第三轴同理。对几乎所有固定的其它普通位置，其第二、第三坐标各自互异且非零。对该截面的 $x$，上面只遗漏同时在第二、第三轴遇到并列或零坐标的有限条直线。截面的分布调和可先在可数个分离小盒和可数稠密测试上用 Fubini 取得。由于在离开重合的小球内有局部有界性，这些直线可去。具体可用距直线 $\epsilon^2$ 至 $\epsilon$ 间的对数截断，其 Dirichlet 能量为 $O(1/|\log\epsilon|)$，结合有界调和函数的 Caccioppoli 估计，先得局部梯度平方可积再撤掉截断。故 $\Delta_x H=0$ 于整个分离域。对全部普通变量的 Laplace 求和，椭圆正则性给出联合实解析版本。

单普通腿时，配对上界在唯一筛选端的增长至多为逆距离，在无穷远趋零。因此
$$
       \lim\langle A\overline{Z(x)}\rangle=uG(x-a),\qquad
       \lim\langle Z(x)B\rangle=vG(x-b).
                                                                     \tag{3}
$$

## 两根靠拢时的系数

固定其余分离位置，把一个普通腿看成全空间的穿孔调和函数。按配对上界，只能在异号位置有单极，在无穷远趋零。靠近一个异号普通腿时，其单极系数等于去掉这两腿的核。靠近异号的 $A,B$ 时，则为去掉两者的核再分别乘 $u,v$。

先在这两腿可以作为一组与其余腿用坐标面隔开的开集上核对。设二者间距为 $\epsilon$，小组读数记为 $U$。在距小组中心为充分大固定倍 $\epsilon R$ 的六张面上，$U$ 的反射范数至多 $C/\epsilon$，常数指格距极限上界。这由四腿配对界得到，因原组内、镜组内及跨组的每个允许配对都有至少常数倍 $\epsilon$ 的定标距离。扣均值后亦然。按[近反射传远 (1)](../../continuity/prediction.md#结论)，在原来的固定间隙上，$U-\langle U\rangle$ 的反射范数至多 $C/\sqrt\epsilon$。另一组反射范数有常数界。因此乘 $\epsilon$ 后只剩小组均值乘其余腿的矩，(3) 和普通二点正给出所述系数。估计在足够小的分离位置盒中一致，故对弱星极限的连续版本成立。

这些系数对剩余普通位置及在移动的碰撞中心是实解析的。事实上可在碰撞中心外取局部固定小半径球，以法向导数的球积分读取系数。每个所需的隔开开集非空，普通对可放在全部其它点上方，碰到 $A$ 或 $B$ 时分别让其它普通点在右方或左方。分离位置域连通，故解析延拓给出全部系数。这样逐腿展开即得到全部矩。

具体地，令正负普通腿列表为 $I,J$，长度相同。用 $W(I,J)$ 记以 $G$ 为核的正负配对积之和，空表值为一。则
$$
 \boxed{\begin{aligned}
   \lim\left\langle AB\prod_{x\in I}Z(x)\prod_{y\in J}\overline{Z(y)}
         \right\rangle
     &= w W(I,J)\\
     &\quad+uv\sum_{x\in I,y\in J}
         G(a-y)G(x-b)W(I\setminus x,J\setminus y).
 \end{aligned}}                                                      \tag{4}
$$
这里的极限先按分离核的弱星意义，按普通光滑窗测试后由小对角的统一控制可去掉普通腿间的间隙。没有预设 $w=uv$。

## 纯平面平方可以在两端同侧换成横向真实读数

取光滑非负紧支 $l$，其支撑在 $x_2>0$。取光滑紧支近似单位 $\eta_{\epsilon,x}$，令 $Z_R(\eta_{\epsilon,x})$ 表归一磁窗，并写 $X_{j,R}$ 为以 $\sqrt2 s^j/\sqrt{g_R}$ 取的相应实磁窗。所有窗均按 $R^{-3}$ 求和。下式的方括号减去普通零场期望，
$$
     Q_\epsilon(l)=\int l(x)\big[|Z_R(\eta_{\epsilon,x})|^2\big]\,dx,\qquad
     P_\epsilon(l)=\frac1{N-2}\sum_{j=3}^N
              \int l(x)\big[X_{j,R}(\eta_{\epsilon,x})^2\big]\,dx .
$$
取
$$
     T=\operatorname{diag}(1,1,-2/(N-2),\ldots,-2/(N-2)),\qquad
     D(l)=\frac1{R^3 b_R}\sum_i l(i/R)s_i^{\mathsf T}T s_i .
$$
因为自旋长为一，$D(l)$ 也只读横向真实坐标。由[张量余核消失](../plateau/selector.md)和[实张量分解](../frequency/residual.md#等式)，
$$
        \lim_{\epsilon\downarrow0}\limsup_R
              \|Q_\epsilon(l)-P_\epsilon(l)-D(l)/\alpha\|_4=0.       \tag{5}
$$
确实二阶是 Wick 平方投影，固定平滑宽度下有联合矩收敛，连续高斯二次式去平滑在四阶也成立，真实张量用[固定高矩](../../large-charge/tensorhardy.md#结论)及普通磁窗固定高矩即可。$Q_\epsilon,P_\epsilon$ 的四阶范数在上述极限次序下有界。

关于隔开两盒与 $l$ 的同一张坐标面，$AB$ 的反射范数有界。因此 (5) 的替换在 $\langle AB Q_\epsilon\rangle,\langle AB Q_\epsilon^2\rangle$ 中均成立，后者用平方差的二阶范数。对 $P_\epsilon+D/\alpha$ 使用 (2)，即得
$$
       \left(\lim_{\epsilon\downarrow0}\lim_R
                            \langle AB Q_\epsilon(l)\rangle\right)^2
        \le w\lim_{\epsilon\downarrow0}\lim_R
                            \langle AB Q_\epsilon(l)^2\rangle .     \tag{6}
$$
此处并未把平面荷加权后的全部真实自旋当成正概率。

## 在一端附近取许多小壳

由 (4) 的两腿和四腿式，(6) 中两个极限依次为
$$
 \begin{aligned}
    &uv\int l(x)G(a-x)G(x-b)\,dx,\\
    &w\iint l(x)l(y)G(x-y)^2\,dx\,dy\\
    &\qquad+2uv\iint l(x)l(y)G(a-x)G(x-y)G(y-b)\,dx\,dy .
 \end{aligned}                                                      \tag{7}
$$
同一平滑窗内的配对由中心化消去。其余两份小窗之间的协方差至多 $C/(\epsilon+|x-y|)$，故可直接送 $\epsilon\downarrow0$。

取非负光滑 $\phi$，支于 $1<|x|<2,\ x_2>1/4$，使 $\int\phi G=1$。令 $d_i=4^{-i-1}$，
$$
                  l_n(x)=\frac1n\sum_{i=1}^n d_i^{-2}\phi(x/d_i).
$$
每个固定 $n$ 先用 (6) 和 (7)。第一式趋于 $uv$，因为各壳上的 $G(x-b)=1+O(d_i)$。真空双积分为 $O(1/n)$，因为按 $x,y$ 所在壳 $i,j$ 计，各项至多 $C4^{-|i-j|}$。最后的链双积分趋于 $1/2$。确实在 $i>j$ 时各项为 $1+O(d_i/d_j+d_j)$，在 $i<j$ 时为 $O(d_j/d_i)$，同壳项有界。故 (6) 给
$$
                         (uv)^2\le w\,uv,\qquad w\ge uv .
$$
若 $uv=0$ 用 $w\ge0$。最后对 $h,1-h$ 及 $k,1-k$ 取得四个组合。单端系数分别相加为一，四个 $w$ 之和也为一，故四条不等式全部取等。这证明 (1)。整个论证允许按半径任取筛选，因此也给出所述一致性。
