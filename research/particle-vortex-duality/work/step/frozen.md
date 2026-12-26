# 恒磁场开盒中的标量积分

**研究推导，待复核。** 将[内球比较](cell.md)改写成逐盒公式。给定的真空键只受主面窗口限制，磁能可以达到整个窗口的平方和。关键是对[开块回路](loop.md)按每一时长比较，保留确定磁场的大小。这样可对一般弱 $L^{3/2}$ 场的高值区积分。

## 盒和作用

固定充分大 $h$，用 $a=d5^{-h}$、$g=e\sqrt a$、$\ell=-\log g$、$s=a/\epsilon=5^{N-h}\ge5$。粗格立方 $Q$ 每边 $m$ 个站，$m\gg\ell$，其下方为完整的细格立方 $\widetilde Q$。实际角键 $U$ 给在 $Q$ 内，$gX$ 是真空主面，取
$$
       |X|\le C_0\ell^p,\qquad |Z|\le C_1\ell^2,\qquad
                          11/2\le p<6 ,                            \tag{1}
$$
$C_0,C_1>0$ 固定。也可把标量窗改为固定正倍的 $\ell^q$，$2\le q\le7$。主面自动闭。确定联络 $A$ 取无限细格的恒定实面
$$
             s^2\ast F=2\pi\theta,\qquad \theta\in\mathbb R^3 .
$$
取[强磁场树规范](../determinant/pin.md#允许较强磁场的树规范)，作树选择时用主值。在计算 $Y$ 或正常判定时仍用实面 $F$。无需对 $Q$ 作通量量子化。记 $r_\theta=\min(1,|\theta|)$，$\delta=C_0g\ell^p$。

将 $Q$ 内距壁大于 $C_2\ell$ 的站列为内站 $Q^-$，$C_2$ 足够大。设
$$
 \begin{aligned}
    S_{\theta,Q}(Z,U)
       &=\sum_{x\in Q^-}\left\{
            \tfrac12 X(x)\cdot(\mathcal M X)(x)
                          +\widehat S^A_{h,x}(Z,U)\right\},\\
    S_{0,Q}(Z,U)
       &=\sum_{x\in Q^-}\left\{
            \tfrac12 X(x)\cdot(\mathcal M X)(x)
                          +\widehat S^0_{h,x}(Z,U)\right\},\\
   H_{N,h,Q}(\theta;U)
       &=-m^{-3}\log\frac{\int e^{-S_{\theta,Q}}\,dZ}
                            {\int e^{-S_{0,Q}}\,dZ} .
 \end{aligned}                                                       \tag{2}
$$
两积分均在 (1) 中按站取复 Lebesgue 体积，包含壁带标量。这里 $\mathcal M$ 是[真空折叠的面核](terminal.md#折叠与常面)，$\widehat S$ 是[实际采用的行 (6)](field.md#实际采用的行)，正常阈值可取 $c_h\ell^{-D_0}$，$1\le c_h\le2$。不在 (2) 中计入确定 Maxwell 平方、真空与确定面交叉项及外源。它们固定 $U$ 时均为标量常数。真空站能换到完整折叠读法的费用为每站 $O(g^J+\ell^C/m)$，用[无移除行的分配](terminal.md#无移除行的分配)。若一端有未扣的站常数，按[零数据值](cell.md#保留标量磁核)另付 $O(a^2)$。$J$ 可预定充分大。

## 比较式

令 $W_t$ 为[布朗桥面积密度](../determinant/field.md#结论)，$p_\infty$ 为[软钉块迹修正](../determinant/pin.md#软钉修正的局部极限)。定义
$$
 \boxed{\quad
 K_\infty(\theta)=\int_0^\infty
       [1-(1+t/2)e^{-t/2}]\,W_t(\theta)\,\frac{dt}{t}
                                          -p_\infty(\theta) .
 \quad}                                                              \tag{3}
$$
这是[开块回路的 $T$](loop.md#结论)，单位为每粗站的**复**标量负对数。它有界连续，$|K_\infty(\theta)|\le C r_\theta^{3/2}$。在 $\theta\to0$ 时有
$$
       K_\infty(\theta)
           =\lambda|\theta|^{3/2}
                    +O\big(|\theta|^2(1+|\log|\theta||)^C\big),
                 \qquad \lambda=\eta(3/2)/\sqrt{4\pi}.
$$
存在只依赖于 $\theta,s$ 和固定树规则的 $K_s(\theta)$，在每个紧集上一致趋于 $K_\infty(\theta)$。对所有 $s,m,\theta,U$，有
$$
 \boxed{\quad
    |H_{N,h,Q}(\theta;U)-K_s(\theta)|
       \le C\delta\, r_\theta^{1/2}
           +C\ell^C\big[g^2+g r_\theta+m^{-1}\big] .
 \quad}                                                              \tag{4}
$$
第一项的 $C$ 不带对数幂。有限 $s$ 时 $K_s$ 一致有界。若只需固定 $h$ 再送 $m,N\to\infty$，可直接在 (4) 用 $K_\infty$，右侧对有界 $\theta$ 加内极限小量。$\theta$ 超出任意紧集时仍可用常数界，或在取内极限前按给定的高值尾截去。实际站项若用固定 $h$ 的极限真空函数，先加[有限层替换误差](terminal.md#仅用球内数据的权重) $o_{N;h}(1)$ 每站。内核行中的磁核可一直使用给定 $s$。

## 盒内的高斯核

沿用[反射提升](cell.md#反射后提升真空角)，在 $Q$ 的端站面反射 $U$，在共同充分大周期上取 Maxwell 最小提升到细格，记为 $V$。每格细面为 $F^v$，在边长 $2s(m-1)$ 的反射周期上是实恰当面，且
$$
      s^2\|F^v\|_\infty\le C\delta,\qquad
      \sum_{\rm 周期}|F^v|^2\le C m^3\delta^2/s .
$$
这用[细面提升核 (1)](period.md#有周期的纯角能量)，与 $m,s$ 无关。反射只用来提升真空键。确定磁键及标量都不作反射。对 $D=AV,V,A,0$ 在 $\widetilde Q$ 取 Dirichlet 磁 Laplace 算子，$0$ 代表恒等联络。以 $K^Q_D$ 表[该盒的软钉消元核](cell.md#记号与目标)。$AV$ 采用 $A$ 和 $V$ 各自的块树坐标相乘，可因粗站常相位重新配平。逐块把 $V$ 换到乘 $s$ 后为 $O(\delta)$ 的实势中，其树相位改变 $O(\delta)$，故[带钉块隙](cell.md#保留标量磁核)在所有这些盒上一致。

由[保留全部标量磁核的逐站证明](cell.md#保留标量磁核)，在 (1) 中有
$$
 \begin{aligned}
    S_{\theta,Q}&=\mathscr B_Q(X)+\tfrac12(Z,K^Q_{AV} Z)
                  +O\left(m^3\ell^C[g^2+g r_\theta+m^{-1}]\right),\\
    S_{0,Q}&=\mathscr B_Q(X)+\tfrac12(Z,K^Q_V Z)
                  +O\left(m^3\ell^C[g^2+m^{-1}]\right).
 \end{aligned}                                                       \tag{5}
$$
$\mathscr B_Q$ 是 (2) 的共同纯角项。在内站的正常行，局部小势乘 $s$ 后分别至多 $C\ell r_\theta$ 和 $C\ell\delta$。确定实面余微分为零，故[局部极小提升 (4)](field.md#不乘荷数的远尾)中没有 $a^3/L$ 项，截断可先在局部球外进行。完整标量 Hessian 给所示磁核，纯角 $W$ 扣零后的差至多 $C\ell^C g(g+r_\theta)$。在内核行只改动真空势，$O(g\ell^C)$ 的局部比较已足，因为这时 $r_\theta\ge c\ell^{-D_0}$。故 (5) 的写法也容许阈值附近两种读法混用。边界 $O(m^2\ell)$ 个站在两种作用及二次型中分别用指数行和与 (1)。这一比较没有使用内球的径向对称或其中的一次项抵消。

令 $\tau=g^2$。按[圆盘积分 (6)](cell.md#给定真空键的标量积分)，(5) 给出
$$
       H_{N,h,Q}(\theta;U)
           =m^{-3}\log\frac{\det_{\mathbb C}(K^Q_{AV}+\tau I)}
                               {\det_{\mathbb C}(K^Q_V+\tau I)}
                  +O\left(\ell^C[g^2+g r_\theta+m^{-1}]\right).
                                                                    \tag{6}
$$
事实上在盘内加 $\tau I$ 每站只花 $C g^2\ell^{2q}$。两份逆的对角元一致有界，由细格 Dirichlet 逆受无场无限格 Green 核支配。去盘每站至多 $C e^{-c\ell^2}$，对固定正倍半径也足够。由此可保留相同真空键逐份比较两边的积分。


## 每个时长的比较

用[开块分解 (2)–(3)](loop.md#开块上的精确分解)，以 $\mathcal P_Q(D)$ 表整盒的剩余软钉修正。记 $S$ 为最细格简单随机游走，$\mathcal A_l$ 为它的有向面积，
$$
 \begin{aligned}
  B_l^Q(D)&=\sum_{x\in\widetilde Q} E_0[
       \mathbf1_{\{S_l=0,\ x+S[0,l]\subset\widetilde Q\}}
                           (1-\cos\oint_{x+S} D)],\\
  p_s^0&=6/(6+s^{-2}),\quad
         w_s(l)=(1+(1-p_s^0)l)(p_s^0)^l,\qquad
  \mathcal B_Q(D)=\sum_{l\ge1}\frac{1-w_s(l)}l B_l^Q(D).
 \end{aligned}
$$
则对 (6) 中的行列式差，有
$$
 \begin{aligned}
   \log\frac{\det(K^Q_{AV}+\tau I)}{\det(K^Q_V+\tau I)}
     =\mathcal B_Q(AV)-\mathcal B_Q(V)
      -\mathcal P_Q(AV)+\mathcal P_Q(V)+O(\tau m^3).
 \end{aligned}                                                       \tag{7}
$$
这里 $0\le1-w_s(l)\le C\min(1,l^2/s^4)$。由[软钉迹的局部扰动](loop.md#软钉块迹的真空扰动)，
$$
     |\mathcal P_Q(AV)-\mathcal P_Q(A)|+|\mathcal P_Q(V)|
          \le C m^3\ell^C[g^2+g r_\theta+m^{-1}].
$$
具体地，离壁 $C\ell$ 以内只用每块迹的一致界。内站截取 $C\ell$ 余量的子盒，在小确定势时由共轭偶性从二阶起算，得到 $C\ell^C g(g+r_\theta)$。较强确定场只需保持既定树规范，改变真空实势，给出 $C\ell^C g$。与 (5) 一样，后者适用区域满足 $r_\theta\ge c\ell^{-D_0}$。

对回路则逐时长有
$$
 \begin{aligned}
   m^{-3}B_l^Q(A)
       &\le C s^3 l^{-3/2}\min(1,l^2|\theta|^2/s^4),\\
   m^{-3}B_l^Q(V)
       &\le C s^3 l^{-3/2}\min(1,l^2\delta^2/s^4).
 \end{aligned}                                                       \tag{8}
$$
第一式把留盒约束去掉，闭桥相位为 $2\pi\theta\cdot\mathcal A_l/s^2$ 模 $2\pi$，由[两半桥的面积二阶矩](../localcost/gaussian.md#对根求和消去扰动的一次项)。第二式把根点放大到一份反射周期，按[真空回路 (5)](loop.md#真空回路的二阶界)在覆盖格上估算。两次放宽均用于非负量。

在原来的同一组留盒桥上，按复数相位减一的二阶内积，有
$$
   |B_l^Q(AV)-B_l^Q(V)-B_l^Q(A)|
                        \le 2\sqrt{B_l^Q(A)B_l^Q(V)} .
$$
令 $u_l=l/s^2$。取 (8) 真空端的第二个界。对确定端仍保留两界，加上权并除 $m^3$，误差至多
$$
      C\delta\sum_{l\ge1}\frac1l
         \min(1,u_l^2)\,u_l^{-1/2}\min(1,u_l|\theta|)
                \le C'\delta\, r_\theta^{1/2}.                      \tag{9}
$$
当 $0<|\theta|\le1$，在 $u_l=1$ 和 $|\theta|^{-1}$ 处分开，三段界分别为 $C|\theta|$、$C\sqrt{|\theta|}$、$C\sqrt{|\theta|}$，已除去 $\delta$。其余情形直接估算即可。若先把 $\theta$ 在所有盒上积分再用一次 Cauchy–Schwarz，弱 $L^{3/2}$ 端点会损失对数幂。

## 常场极限

对 $A$ 取无限格软钉修正[每块的迹 (8)](../determinant/pin.md#软钉修正的局部极限) $p_s(\theta)$。各块的读数相同，因为平移保持面及树规则，经相位配平后至多作块常相位变换。令
$$
 \begin{aligned}
    K_s(\theta)
      =s^3\sum_{l\ge1}\frac{1-w_s(l)}l
         E_0\!\left[\mathbf1_{\{S_l=0\}}
            (1-\cos(2\pi\theta\cdot\mathcal A_l/s^2))\right]
                                      -p_s(\theta) .
 \end{aligned}                                                       \tag{10}
$$
各项按每粗站一致有界。无限格修正换回 $\widetilde Q$ 的差按各块距壁的指数尾估计，故 $|m^{-3}\mathcal P_Q(A)-p_s(\theta)|\le C/m$。对回路，若闭步列最大位移为 $D$，则失去的根点比例至多 $C D/(sm)$。两半程的最大位移期望各为 $O(\sqrt l)$，另一半只付 $C l^{-3/2}$ 的转移概率。因此 $\mathbf1_{\{S_l=0\}}D$ 的期望至多 $C/l$。把留盒的 $\mathcal B_Q(A)/m^3$ 换成 (10) 的级数至多花
$$
           C\frac{s^2}m \sum_l l^{-2}\min(1,l^2/s^4)
                                              \le C'/m .
$$
与 (6)–(9) 合并给 (4)。

当 $s\to\infty$、$\theta_s\to\theta$，在常场上用[布朗桥面积的极限](../localcost/gaussian.md#常场的系数)。偶长度 $t_l=l/(3s^2)$，格宽除以 $t_l$ 恰为 $2/l$，$w_s(l)\to(1+t/2)e^{-t/2}$。在 $dt/t$ 下由 $C\min(1,t^2)t^{-3/2}$ 支配。软钉修正用[常场极限 (8a)](../determinant/pin.md#软钉修正的局部极限)，给 $p_s(\theta_s)\to p_\infty(\theta)$。上述论证对收敛参数列适用，极限连续且在紧集上一致。小 $\theta$ 时[软钉的远区估计 (10)](../determinant/pin.md#远区的软钉密度)给 $|p_\infty(\theta)|\le C|\theta|^2(1+|\log|\theta||)^C$。被去掉的短时部分 $\int (1+t/2)e^{-t/2}W_t(\theta)\,dt/t$ 至多 $C|\theta|^2$，因为 $W_t(\theta)\le C|\theta|^2\sqrt t$。完整积分为 $\lambda|\theta|^{3/2}$，遂有 (3) 后的展开。


## 弱端点的加总

令 $\mu$ 为高值区上按粗站计、除以 $L^3$ 的体积，或为宏观坐标下的 $a^{-3}dy$。设 $\theta=\theta(y)$，满足
$$
      \mu\{|\theta|>v\}\le C v^{-3/2},\qquad v>0 .
$$
例如 $G$ 在宏观坐标满足统一弱 $L^{3/2}$ 界，取 $\theta=a^2G$ 即可。设所选区域 $I$ 上
$$
                |\theta|\ge b_h=c g\ell^6,\qquad c>0
$$
或采用固定可比的阈值。则 (4) 中的非界面误差满足
$$
 \boxed{\quad
    \int_I [C\delta\,r_\theta^{1/2}
                  +C\ell^C(g^2+g r_\theta)]\,d\mu
       \le C'\ell^{p-6}+C'a^{1/4}\ell^{C'} .
 \quad}                                                              \tag{11}
$$
确实按 $|\theta|$ 倍增分段，$1,r_\theta^{1/2},r_\theta$ 的积分依次至多 $C b_h^{-3/2},C b_h^{-1},C b_h^{-1/2}$。代入即得。故可取 $p=23/4$，误差为 $O(\ell^{-1/4}+a^{1/4}\ell^C)$。这里未对高值区内真空磁能另作截断。固定 $h$ 先令 $m\to\infty$，则界面项也消失，因为 $\mu(I)$ 已有只依赖 $h$ 的上界。若有多种盒尺度，取最小边长即可。有限 $s$ 的 (10) 换成 (3) 时，先在给定紧集用一致收敛，余部用统一界及弱尾，故同样只花内极限小量。

这也适用于固定 $h$ 后先将 $G$ 作有限分区平均，再在高值盒用 (4)。事实上对任意集合 $E$ 有 $\int_E|\theta|d\mu\le C\mu(E)^{1/3}$，对平均场的超过 $v$ 的盒的并取 $E$ 即得同一弱界。若只在每个分区内对定值误差取极限，可以先对 (4) 的右端作有界收敛，再按真 $G$ 用 (11)。不需对 $K_s$ 的高值部分取导数。

若须保留跨越这些盒的站项，在 (1) 中删、补每一个折叠站或标量行只花 $C\ell^C$，所以可先把所用各盒的壁带全部计入误差，在固定真空键上按 (2) 独立积分盒内标量，再把分母的真空站项接回。若其余因子只依赖真空键、标量模窗及盒外变量，此为逐配置上下界。以上未把 $X\cdot Y$ 当成小量。使用[有界面系数](period.md#线性项和一步中心)的 $(v_h,X)$ 时，限制到 $I$ 只花每 $L^3$ 至多 $C(a^2/g)\ell^p b_h^{-3/2}=O(a^{3/4}\ell^{p-9})$。如使用[全域的一次项换算](terminal.md#完成-maxwell-平方)后的 $X\cdot Y$，则应在全域另作处理。
