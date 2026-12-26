# 内球标量行列式的回路与局部常场

**研究推导，待复核。** 使用[有界能量下的开块积分](cell.md)。对球内任意真空键表保留与它相应的细极小提升。先利用原确定软钉已付掉的回路权，再对剩余回路应用平方根比较。若对全长无质量回路直接作该比较，扰动的估计会额外损失 $\log s$，而层差并无上限。

## 结论

沿用 $a,g,\ell,\sigma,R,s,b,m,Q,\widetilde Q$ 和 $D_1=A U_Q^\uparrow,D_0=U_Q^\uparrow$。各 $Q$ 的 $U_Q^\uparrow$ 可以不同。$\tau=g^2$。置
$$
       \Lambda=\sum_Q\log
             \frac{\det_{\mathbb C}(K^Q_{D_1}+\tau I)}
                  {\det_{\mathbb C}(K^Q_{D_0}+\tau I)} .
$$
记 $v_b(y)=b y/(4\pi|y|^3)$。取[单荷积分 (1)](../determinant/excision.md#单荷积分)的
$$
   T(v)=\int_0^\infty\!
        [1-(1+t/2)e^{-t/2}]\,W_t(v)\,\frac{dt}{t}-p_\infty(v),
    \qquad \mathcal D_R(b)=\int_{|y|<R} T(v_b(y))\,dy .
$$
这里 $W_t$ 是[布朗桥面积密度](../determinant/field.md#结论)，$p_\infty$ 是[软钉局部修正](../determinant/pin.md#软钉修正的局部极限)。不用本页的 $T$ 表铺块边长，后者始终是 $\lceil L^{1/2}\rceil$。

在[内球窗 (1)](cell.md#记号与目标)且 $E(X)\le m\ell^4$ 时，对任意分块平移及真空表一致地有
$$
 \boxed{\quad
 \limsup_{L,N\to\infty}
      | L^{-3}\Lambda-\mathcal D_R(b)|
        \le C\big(\ell^{-5/2}+a^{1/4}\ell^C\big).
 \quad}                                                             \tag{1}
$$
先固定充分大 $h$，内极限仍允许 $N,L$ 任意联动。$\mathcal D_R(b)$ 本身有对数增长，误差是绝对误差。

## 开块上的精确分解

$D$ 为每个 $\widetilde Q$ 上指定的细圆周键，$0$ 指平坦键。用 $P_s=s^3p_s^*p_s$。在这些盒上均取磁 Laplace 的 Dirichlet 限制，即对越过壁的跳跃只留对角。令
$$
 \begin{aligned}
 B_l^Q(D)&=\sum_{x\in\widetilde Q}E_0\!\left[
       \mathbf1_{\{S_l=0,\ x+S[0,l]\subset\widetilde Q\}}
          (1-\cos\oint_{x+S}D)\right],\\
 p&=6/(6+s^{-2}),\qquad w_s(l)=(1+(1-p)l)p^l,\\
 \mathcal B(D)&=\sum_Q\sum_{l\ge1}\frac{1-w_s(l)}{l}\, B_l^Q(D).
 \end{aligned}
$$
$S$ 为最细格的简单随机游走，$\oint D$ 表圆周相位的幅角。令 $\mathcal P(D)$ 为各盒按[软钉分解 (8)](../determinant/pin.md#软钉修正的局部极限)计算的剩余项之和。明确地，$U_s=\alpha_sP_s-I$，$Q_v^D=(s^2\mathcal L_D^Q+I+v U_s)^{-1}$，每个 $s$ 块 $B\subset\widetilde Q$ 的贡献是
$$
 \begin{aligned}
 p_s^D(B)={}&\alpha_s\operatorname{Tr}_B[(Q_0^D-Q_0^0)P_s]\\
 &-\int_0^1 (1-v)\operatorname{Tr}_B
  [Q_v^D U_s Q_v^D U_s-Q_v^0 U_s Q_v^0 U_s]\,dv .
 \end{aligned}                                                       \tag{2}
$$
迹只算块内对角元，所有因子都在本盒内。则
$$
       \sum_Q\log\frac{\det(K_D^Q+\tau I)}{\det(K_0^Q+\tau I)}
             =\mathcal B(D)-\mathcal P(D)+O(\tau m).                \tag{3}
$$

**证明。** [两种软钉的消元 (3)](../localcost/gaussian.md#两份软钉)是有限矩阵恒等式。每盒的上式左边是 $L_Q(\nu)-L_Q(\alpha_s)$，其中
$$
   L_Q(u)=\log
       \frac{\det(s^2\mathcal L_D^Q+uP_s)}
            {\det(s^2\mathcal L_0^Q+uP_s)},\qquad
             \nu=\alpha_s\tau/(\alpha_s+\tau).
$$
从 $\nu$ 换到零只花 $C\tau |Q|$，因为 Dirichlet 无质量逆逐元受无限格 Green 核支配，对一枚归一化块向量 $s^{-3/2}\mathbf1_B$，$(s^2\mathcal L_D^Q)^{-1}$ 的二次读数至多 $C$。这里 $|Q|$ 数粗站。$L_Q(0)$ 展为 $\sum_l B_l^Q(D)/l$，有限盒中已绝对收敛。把 $L_Q(\alpha_s)$ 从单位质量 $I$ 展开到二阶积分余项，即得 (2) 的和，加上单位质量对数差和一阶恒等迹的两项。前者的闭路权是 $p^l/l$，后者是 $(1-p)p^l$。全程闭路只留在本盒内，边界无绕圈。合并给 (3)。$\square$

## 无真空扰动的极限

令 $t_l=l/(3s^2)$。在 $D=A$ 上分别有
$$
 \begin{aligned}
 L^{-3}\mathcal B(A)
   &\longrightarrow \int_{|y|<R}\!\!dy\int_0^\infty
           [1-(1+t/2)e^{-t/2}]\,W_t(v_b(y))\,\frac{dt}{t},\\
 L^{-3}\mathcal P(A)
   &\longrightarrow \int_{|y|<R} p_\infty(v_b(y))\,dy .           \tag{4}
 \end{aligned}
$$
特别地，$\limsup L^{-3}\mathcal B(A)\le C_b(1+\log(2+R))$，因为第一式被积密度至多 $C\min(1,|v_b|^{3/2})$。用 $1-(1+t/2)e^{-t/2}\le C\min(1,t^2)$ 及[常场积分](../determinant/field.md#时长减除换成空间减除)即可。

固定 $h$，有 $s\to\infty$。最细根点位置减球心再除以 $s L$ 个细格步，记为 $y$。若 $y$ 趋于球内非零点，则在任一固定粗格半径的下方
$$
          s^2\ast U_b^f\longrightarrow 2\pi v_b(y),\qquad
                   s^3|\nabla_{\rm lat}U_b^f|\le C_y/L .
$$
对偶面心与分块起点的错位在这个单位为 $O(1/L)$。因此当偶数步 $t_l\to t\in(0,\infty)$ 时，用[固定时长的局部常场证明](../determinant/field.md#固定时长只见局部常场)，有
$$
           (2L^3)^{-1}\sum_Q B_l^Q(A)
                          \longrightarrow\int_{|y|<R} W_t(v_b(y))\,dy .
$$
具体地，先只看距本块壁至少 $H s$ 个细格步的根。两半桥的最大位移尾使该根对应的逃出代价，乘 $s^3$ 后至多 $C_t/H^2$。其余根的比例在固定 $H$ 时趋零，因为粗格立方边长趋于无穷。紧时段中每根已有 $s^3\Pr(S_l=0)\le C_t$。可先去掉出盒限制，用单点局部极限和有界收敛，再让 $H$ 增大。$w_s(l)\to(1+t/2)e^{-t/2}$，偶长度网格的 $\Delta t_l/t_l=2/l$。

对时间两尾，只需 $0\le1-w_s(l)\le C\min\{1,l^2/s^4\}$。确实令 $q=1-p$，$w_s=(1+lq)(1-q)^l$ 的一次系数消去，$lq\le1$ 时作二阶估计，其余用 $w_s\le1$。于是每粗站的加权回路，在 $t_l<\eta$ 或 $t_l>D$ 的两段分别至多 $C\sqrt\eta$ 及 $C D^{-3/2}$，直接用 $C l^{-3/2}$ 回返界。固定 $h$ 时 $m/L^3$ 有界，足以给出 (4) 第一式。若没有 $1-w_s$，这个短时支配会失败。

对 (4) 第二式，用[软钉局部极限 (8a)–(9)](../determinant/pin.md#软钉修正的局部极限)。该处也允许先截固定粗格半径的 Dirichlet 立方。对本页的有限盒，截断至内立方用同一逆核交换子，只需保持完整 $s$ 块，代价指数小。每块的 (2) 有绝对常数界。为此对 $Q_v^D$ 用[加钉列的二阶范数](../convex/magnetic.md#跨层极小化)，或对 $s^2\mathcal L_D^Q+I$ 用热核取模再作一次预解展开，得每列二阶范数至多 $C s^{-3/2}$，块内平方和有界。第一项只读一枚向量，其余迹用两份块列平方和。在固定截断半径下，距边不足此半径的块仍只占趋零的比例。其它块在 $y\ne0$ 处有上述近常场极限，故先作有界收敛，再去截断即得第二式。此项的极限仅用于局部确定核，不假设真空角在粗格上常量。

## 真空回路的二阶界

令 $V$ 在每盒为 $U_Q^\uparrow$。对任意真空输入有
$$
      \sum_Q B_l^Q(V)
          \le C\min\left\{m s^3 l^{-3/2},\,
                    \sqrt l\,g^2 E(X)/s\right\}.                   \tag{5}
$$
第一项为回返界。对第二项，每盒的实面 $F_Q^v$ 在[反射周期](cell.md#反射后提升真空角)上恰当，可以用任一实原始势计算盒内闭路。圆周代表间可能有平坦部分，但不影响这类路。将根点放宽到一整份反射周期，闭路放宽到无限覆盖格上的所有同根桥，仍用周期实角。因 $1-\cos$ 非负，可作用[闭桥的面积界](../gauge/coulomb.md#闭游走的充分条件)及[周期读法](../localcost/gaussian.md#对根求和消去扰动的一次项)，所得至多为 $C\sqrt l$ 乘一周期的 $\sum|F_Q^v|^2$。由前页 (4) 再对 $Q$ 求和即得。即使 $s$ 很大，这一步也只用一份反射周期。

置 $\delta_2=g(E(X)/m)^{1/2}$。若 $\delta_2>0$，在 $l=s^2/\delta_2$ 处分割 (5)，乘 $1/l$ 求和得 $\mathcal B(V)\le C m\delta_2^{3/2}$。若为零则这份回路损失为零。于是对给定能量截断，
$$
        L^{-3}\mathcal B(V)\le C R^3(g\ell^2)^{3/2}
                      \le C'\ell^{-6} .                             \tag{6}
$$
只用 $\sup|X|\le\ell^6$ 时，右边会变成常数。

在同一批留盒回路上以相位减一的复数作二阶内积。因 $|e^{iu}-1|^2=2(1-\cos u)$ 并且各权非负，
$$
  |\mathcal B(A V)-\mathcal B(V)-\mathcal B(A)|
                      \le2\sqrt{\mathcal B(A)\mathcal B(V)}.
$$
结合 (4)、(6) 和 $\log R=O(\ell)$，左边除以 $L^3$ 的上极限至多 $C\ell^{-5/2}$。这一步不需要真空角逐站小于其均方根阶数。

## 软钉块迹的真空扰动

对 $A'=A$ 和平坦键 $A'=0$ 均有
$$
     |\mathcal P(A' V)-\mathcal P(A')|
            \le C L^3 a^{1/4}\ell^C+o_{L,N;h}(1)L^3 .              \tag{7}
$$
这里可以使用逐面真空上界。距 $Q$ 的壁不足 $C_0\ell$ 的块按上述绝对常数界，只花内极限小量。其余块使用带余量的半径 $C_0\ell$ Dirichlet 子盒，按 (4) 第二式证明中相同的截断，每块误差至多 $C g^J$，$J$ 可预定充分大。两端的统一隙来自[乘入真空提升后的块估计](cell.md#保留标量磁核)。

在这个子盒中以坐标累加给 $V$ 取一份 $s\|\cdot\|_\infty\le C\ell\, g\ell^6=:\eta$ 的实势 $c$，调树相位放入 $P_s$。对内核块保持 $A'$ 既定坐标，把 $c$ 改为 $\theta c$，$0\le\theta\le1$。投影改动是每个 $s$ 块内的对角酉共轭，角的导数由总树路长 $C s$ 保证为 $O(\eta)$。在 $s^2$ 磁动能加插值软钉的型范数下，分母一阶导数至多 $C\eta$。事实上 $s\nabla$ 的改动是 $O(\eta)$ 乘场，基底磁梯度及场值都由该型控制。在此小扰动内隙仍统一。因此每内核块的代价至多 $C\ell^C g$。

对正常块使用扩大后的确定小代表，$s\|\cdot\|_\infty\le C\ell u_x$，仍要求 $u_x<\ell^{-D_0}$，其余都列入例外。将确定小代表与 $c$ 从零同时插入。子盒的软钉迹是实数，对两角同时变号为偶，故在零处的一阶导数消失。沿两方向积分混合二阶导数，每块变化至多 $C\ell^C g(u_x+g)$。平坦端用 $u_x=0$ 即可。

说明导数估计不含 $s$ 的幂。对小方向 $\zeta=s\|\dot c\|_\infty$，$P_s$ 和 $U_s$ 的一阶导数分别为 $O(\zeta)$，二阶用两方向乘积。逆 $Q_v$ 在该盒的 Hilbert–Schmidt 范数至多 $C\ell^{3/2}$，因为每块列的平方和一致有界。其一、二阶导数形如 $Q_v^{1/2} W Q_v^{1/2}$，$W$ 范数分别至多 $C\zeta$ 及 $C\zeta\zeta'$，故 Hilbert–Schmidt 范数有同样的相对界。对 (2) 第一行用单块投影及其导数的有限秩，对第二行用两份 Hilbert–Schmidt 界，正如[远区软钉密度 (10)](../determinant/pin.md#远区的软钉密度)。这里 $\operatorname{Tr}_B(Q_v U_s Q_v U_s)$ 为实数，因 $U_s$ 保持各块，迹是两自伴压缩的乘积迹。于是可在正常块使用上述偶性。

内核和例外至多 $C L^3\ell^C$ 块，$\sum u_x\le C L^3\ell^C(1+R)$，故累计上界除以 $L^3$ 后为
$C\ell^C[g(1+R)+g^2 R^3]+o_{L,N;h}(1)$，给出 (7)。

最后用 (3) 比较 $D=A V$ 和 $D=V$，$\mathcal P(0)=0$，且 $\tau m/L^3\le C g^2 R^3$。代入 (4)、(6) 后的回路比较和 (7)，得到 (1)。$\square$
