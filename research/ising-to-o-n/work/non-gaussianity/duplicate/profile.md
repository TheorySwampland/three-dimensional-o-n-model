# 固定强场振幅后改变纵窗的横向协方差

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取偶周期热力学极限。假设 W，沿[可积二荷纪录与共同子列](../continuation/weight/README.md)工作。以下以[极点预测](../blocktilt/pole.md#临界应用)和[实场累积量](../continuation/response/ising.md#单层与实场)为输入。只取第一、第二轴平面的平方振幅表。条件图是固定半径的铁磁 XY 图。抽表时用一个主磁窗，固定这张表以后可以改用空间形状不同的磁窗。

## 归一和结论

沿用[主磁窗的收敛](../continuation/weight/apply.md#主窗的收敛)的两种取法，窗 $f_i$ 已含格点单位，极限密度为 $F$。下标 $R$ 及每次先取充分大偶周期图的逼近略去。取包含窗的固定紧盒 $D$。以 $h=h(x)$ 等表示 $D$ 上的连续实函数，写
$$
 \begin{gathered}
 X_h=\sqrt2\sum_i f_i h(i/R)s_i^1,\quad
 Y_h=\sqrt2\sum_i f_i h(i/R)s_i^2,\quad
 K_R(h,k)=\mathbb E X_h X_k,\quad K_R(1,1)=1,\\
 p=G F,\qquad \pi(dx)=p(x) F(x)\,dx,\qquad
 K(h,k)=G(hF,kF)=\langle h,P k\rangle_\pi,\qquad
              P h=G(hF)/p .
 \end{gathered}
$$
$G$ 是普通核的连续极限。$\pi$ 是概率，$P$ 是 $L^2(\pi)$ 上半正定的自伴 Markov 算子。因 $p$ 在紧盒上有正下界，以上表达式无须在 $F$ 的零集除以 $F$。取 $t\to\infty$，$t d^{1/4}=O(1)$，其中 $d=1-\mathbb E X_1^4/3$。先按物理律乘 $e^{t X_1}$ 归一后取整张表 $a_i=(s_i^1)^2+(s_i^2)^2$，记表的律为 $\Pi_t$。给定表后的**零场**期望写为 $\mathbb E_a$，置
$$
    A(g,h)=t^{-2}\log \mathbb E_a e^{t(X_g+Y_h)},\qquad
    T_{R,g}(h,k)=\partial_2^2 A(g,0)[h,k].
$$
后式正是在该表上加 $t X_g$ 时的横向协方差。以下把二次型与算子都按 $\pi$ 配对。用 $M_w$ 表乘以 $w$。

在任意固定有限组实窗上，$A$ 在 $\Re g>|\Im h|$ 内按全纯紧收敛拓扑依律紧。可在同一可数稠密窗族取极限，以下对任一所取随机极限 $A_*$ 几乎处处成立。$g$ 在实结论中下界严格为正。写 $T_g=\partial_2^2 A_*(g,0)$。则
$$
 \boxed{\qquad
     A_*(g,0)=\int g\,d\pi,\qquad
     0\preceq T_g\preceq M_{1/g},\qquad
     T_g g=1,\qquad T_1=P .
       \qquad}                                                       \tag{1}
$$
$A_*$ 在 $g$ 上的线性不限于把原场乘常数。$T_g$ 的核非负。以下 $B_g(w;h,k)=-\partial_w T_g(h,k)$ 的导数只对纵窗取。任取 $w\ge0$，有
$$
 \boxed{\qquad
     T_g M_w T_g\preceq B_g(w;\cdot,\cdot)
                     \preceq \|w/g\|_\infty T_g.
        \qquad}                                                      \tag{2}
$$
因此增加任意非负纵窗有一侧的预解式比较，
$$
 \boxed{\qquad
   \frac{T_g}{1+\|w/g\|_\infty}\ \preceq\
   T_{g+w}\ \preceq\
   T_g^{1/2}(I+T_g^{1/2}M_w T_g^{1/2})^{-1}T_g^{1/2}.
         \qquad}                                                     \tag{3}
$$
例如起点取 $g=1$，两端全由普通核决定。这里允许两枚横窗带号，(2)、(3) 用半正定序。尚未证明 (3) 的上界总取等。

## 条件压强的正规性

令 $J=1+\partial_1 A(1,0)[1]=1+t^{-1}\mathbb E_{a,t}X_1$，下标 $a,t$ 表条件图乘 $e^{tX_1}$ 归一。$J\ge1$，关于 $\Pi_t$ 有所有固定正指数矩的一致上界。事实上在实场 $t$ 下，$X_1-t$ 的所有固定实指数矩一致有界，由单窗次高斯上界和 $t^2/2-\log\mathbb E e^{tX_1}=O(t^4d)$ 得到，再用条件 Jensen。

对任意 $b\ge0$，$0\le A(b,0)\le C(1+\|b\|_\infty)^2 J$。先由正系数按常数窗上控，再由单窗 Lee–Yang 乘积中 $\log(1+u x)$ 在 $x\ge0$ 上的凹性及 $A(1,0)\le J$ 得到。在复窗上，先对指数取模，再把每点的实向量场转到相同正向只会增加配分。逐边与场腿展开时开路两端内积至多为两模相乘，即得此比较。因此
$$
       \Re A(g,h)\le A(\Re g,\Re h)
               \le C(1+\|g\|_\infty+\|h\|_\infty)^2 J .
$$
在所说锥内原配分由[实场锥定理](../../continuity/cone-source.md#实铁磁图)无零，取在实侧为实的对数。窗外为零的系数以正小尾逼近。由凸性 $A(g,h)\ge0$ 于实窗。以 $(1,0)$ 为基点，沿锥内有限圆盘链用实部上界控制对数，给出每个紧集上一切固定阶导数被 $C J$ 控制。只涉及有限窗族，仅取包含常数的空间。以上估计也给定实基点邻域内导数的多线性范数界，因为每次只须添加固定多个单位上确界方向。故可对子列取所述依律极限，连同 $J$ 共同取极限后，实窗及导数可按一致范数从可数稠密族延拓。

## 纵向线性和横向确定性

[极点预测 (8)](../blocktilt/pole.md#临界应用)对第一、第二轴平面投影减去 $2I/N$ 使用，给
$$
       \mathbb E_{\Pi_t}\operatorname{Var}_{a,t} X_1\to0 .
$$
在固定平面表上由余弦 Ginibre，正向纵场下纵向两点协方差逐项非负。场腿也可接同一个额外顶点，作整体旋转后固定额外顶点角为零。故 $\operatorname{Var}_{a,t} X_h\le\|h\|_\infty^2\operatorname{Var}_{a,t} X_1$。这就给出 $\partial_1^2 A_*(1,0)=0$。同时
$$
        \partial_1 A_*(1,0)[h]=\int h\,d\pi .
$$
事实上物理场下 $t^{-1}X_h$ 依二次均值趋于 $K(1,h)$，再作条件期望。这里和下文用[实场混合累积量 (1)](../continuation/response/ising.md#单层与实场)，对于一般非负主窗其证明的行列式只需磁探针受主窗支配。将权重本身吸入自旋或按该文取任意共同正单位即可。主特征向量条件只用在该文把线性预报 $t K_R(1,h)$ 写为欧氏投影时。

对任一实窗 $k$，$z\mapsto A_*(1+z k,0)$ 在零正则，实轴凸，实部不超过在 $\Re z$ 的值。减去仿射项以后，若首个非零系数次数为 $m$，必有 $m\ge4$ 偶且该系数为正。在 $z=r\exp(2\pi\mathrm i/m)$ 即违反实部上界，见[一维条件谱律的刚性论证](../continuation/weight/law.md#一个由复源模界得到的刚性引理)。由解析延拓，整个正纵窗锥上仿射。沿常数 $b\downarrow0$ 用 $0\le A(b,0)\le bA(1,0)$ 去掉截距，得 (1) 首式。

转动两轴给有限图等式 $T_{R,g}(g,h)=\partial_1 A(g,0)[h]$。由空轴符号的铁磁性，$T_{R,g}$ 核非负，且是协方差，故极限核非负并有 $T_g g=1$。利用两点处
$$
     2h(x)h(y)\le g(x)g(y)
         \left(\frac{h(x)^2}{g(x)^2}+\frac{h(y)^2}{g(y)^2}\right)
$$
得到上界 $T_g\preceq M_{1/g}$。也可直接先在格点上作此比较再取极限。

最后固定横向测试 $h$。有限图逐表的四阶累积量为 $t^{-2}\partial_2^4 A(1,0)[h,h,h,h]$，在表律的一次均值为 $O(t^{-2})$。条件磁均值为零，故
$$
 3\operatorname{Var}_{\Pi_t} T_{R,1}(h,h)
       =\kappa_t(Y_h,Y_h,Y_h,Y_h)
                         -\mathbb E_{\Pi_t}\kappa_{a,t}(Y_h,Y_h,Y_h,Y_h).
$$
物理四阶项为 $O(d)$，物理二阶为 $K_R(h,h)+O(t^2 d)$。因此 $T_1=P$ 几乎必然。事实上在任意固定多个横窗上，给定这张表的磁读数按条件律趋于同一中心高斯，所有固定矩依表概率收敛。因为 $m\ge3$ 次条件累积量为 $O_m(t^{2-m}J)$。

## 纵窗的正导数

设 $g,w$ 实，$g>0,w\ge0$。对实 $h$，将
$$
 \Re A_*(g+\mathrm i y w,u h)\le A_*(g,u h)
$$
在实 $u=0$ 展开。常数项已由 (1) 首式延拓取等，一次项由横向反号为零。故
$\Re T_{g+\mathrm i y w}(h,h)\le T_g(h,h)$。再对 $y$ 在零处展开，给出 $\partial_w^2 T_g(h,h)\ge0$。因此 $s\mapsto T_{g+s w}(h,h)$ 在 $s\ge0$ 凸，且由 (1) 从上有界，必不增。这给 $B_g(w)\succeq0$。这一步不需有号横窗的有限图导数有符号。

另一方面，有限图的凸性给
$$
       \left.\partial_s A(s g,s u h)\right|_{s=1}
                                    -A(g,u h)\ge0 .
$$
取极限并在实 $u=0$ 展开，常数项因纵向线性为零。二次项给 $T_g(h,h)-B_g(g;h,h)\ge0$。由 $B_g$ 对 $w$ 的正性，得 (2) 上界。

为得下界，对 $T_g g=1$ 求导，有
$$
       B_g(w;g,h)=T_g(w,h),\qquad
       B_g(w;g,g)=\int w\,d\pi .
$$
用非负连续单位分拆 $\psi_i$ 将 $w$ 拆为 $\sum_i\psi_i w$，对每份以 $h-c_i g$ 用半正定性并相加，得到
$$
 B_g(w;h,h)\ge
        2T_g\left(\sum_i c_i\psi_i w,h\right)
             -\int\sum_i c_i^2\psi_i w\,d\pi .
$$
让 $\sum_i c_i\psi_i$ 及 $\sum_i c_i^2\psi_i$ 一致逼近任意连续函数与其平方，再在 $L^2(\pi)$ 逼近 $T_g h$。这就给 (2) 下界。

沿 $g+s w$ 以 $\|w/(g+s w)\|_\infty\le b/(1+s b)$ 积分，$b=\|w/g\|_\infty$，即 (3) 下界。上界不需 $T_g$ 有有界逆。对于连续实窗 $h,u$，写 $z_s=h-(1-s)M_w u$，由 (2)
$$
 \begin{aligned}
 \partial_s T_{g+s w}(z_s,z_s)
  &\le -\|M_w^{1/2}T_{g+s w}z_s\|_2^2
                +2\langle M_w u,T_{g+s w}z_s\rangle_\pi\\
  &\le \langle u,M_w u\rangle_\pi .
 \end{aligned}
$$
故 $T_{g+w}(h,h)\le\inf_u\{T_g(h-M_wu,h-M_wu)+\langle u,M_wu\rangle_\pi\}$。以 $M_w^{1/2}u$ 为变元配方，即得 (3) 右端。该变元在 $\ker(M_w)^\perp$ 中稠密，正交补不影响极小值。

## 三个位置的正测度

上述平面条件图还有 $B_g(w;h,k)\ge0$ 对 $w,h,k\ge0$。为此，在 XY 内再给定各点纵向分量平方。横、纵两组符号分别为独立的 Ising 图，纵向磁均值随纵向平方表不减，横向两点随它不增。此表在非负纵场仍有[两块平方振幅的格条件](../../os/vector/cluster.md#振幅单调差与正链权)，纵场可接共同的场端使用 Griffiths。故横向二点与纵向磁窗的协方差非正，即有限图中所需的符号。取极限即可。

特别在 $g=1$，$B_1(w;h,k)$ 可写成一份概率下的 $\mathbb E[w(Z)h(U)k(V)]$。正三线性型的表示也可由上述有限图正测度取弱极限。第一位置的边缘为 $\pi$，给定它时第二、三位置的边缘同为 $P(Z,\cdot)$。由 (2) 还有
$$
 \begin{aligned}
 \mathbb E[h(U)h(V)\mid Z]&\ge (P h)(Z)^2,\\
 \mathbb E[h(U)h(V)]&\le \langle h,P h\rangle_\pi .
 \end{aligned}
$$
首式把 (2) 用所有非负 $w$ 测试即可。这里的概率由极限条件压强决定，可能仍随表而变。并未把第二、三位置给定第一位置后的联合律直接换成独立。下一步的[协方差涨落](response.md)保留了这个三线性型的随机性。
