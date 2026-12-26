# 两张圆周的近点估计与任意历史下的时间切口

**研究推导，待复核。** [一根符号轴的切口](../duplicate/cut.md)允许第一枚标记以前的任意历史，但二荷的平方可积性在其两个范数中都出现。这里在两端分别多放一根空轴，把两份实符号预报换成圆周预报。平方时可各付一次双角比较，将短距代价从 $2\rho$ 降到 $3\rho/2$。因此对所有 $N\ge5$ 只需要 $\rho<2$。

## 结论

三维零场最近邻铁磁单位球面，固定有限整数 $N\ge5$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取[该温度的周期热力学极限](../../continuity/sphere.md)，假定 W。沿[宽二荷纪录的磁链子列](../tensor/apply.md#结论)，设 $3/2<\rho<2$，即
$$
       b_l\le C(R/l)^\rho b_R\quad(1\le l\le R),\qquad
       b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle,\quad
                    z=s^1+\mathrm i s^2 .
$$
位置除以 $R$，实际时间除以 $m_R=R^3 b_R$。实磁端用 $\sqrt2\,s^a$，磁窗格点单位 $R^{-3}/\sqrt{g_R}$，$g_R=\langle z_0\bar z_{Re_1}\rangle$。取固定光滑紧支实窗 $w,h,\phi,\psi$，其中 $w\ge0$，$p_h=G*h$。在 $w\to h$ 的未归一真桥上用 $I_s$ 表定标位置，$T$ 为时长。对每个时刻 $s<T$ 按此前格步和已付停留给出任意 $|J_s|\le1$，可随格距改变，不读剩余停留和真实终点。有
$$
  \boxed{\begin{split}
       &\int d\mu_{w,h}\int_0^T\phi(I_s)J_s\int_s^T\psi(I_u)\,du\,ds\\
       &\qquad=\alpha\int d\mu_{w,\psi p_h}
                            \int_0^T\phi(I_s)J_s\,ds+o(1).
  \end{split}}                                                       \tag{1}
$$
误差对 $J$ 一致。因而[任意停时以后的可见续路](../duplicate/visible.md#结论)在这组条件下也成立，可见过程允许有跳。这样的纪录总能取到，因[初末角表](../returnpath/midpoint.md)等给 $p\ge9/8$，可以选 $15/8<\rho<2$。此处没有要求 $b_R/g_R$ 有正下界。

## 分开两个条件方向

先取 $w,h,\phi,\psi$ 非负，非零。在原有限图加 $\lambda Y(h)$ 实场，$\lambda>0$ 固定，期望记为 $\mathbb E_\lambda$。取五根实轴
$$
          X,\quad Z,Z',\quad Y,Y'
$$
均为自旋的 $\sqrt2$ 倍。给定两平面的平方半径及其余各轴的绝对值。两平面方向和 $X$ 符号此时彼此独立。第一平面无场，第二平面场沿 $Y$，两张都是铁磁圆周，$X$ 是无场铁磁符号图。写 $\widehat{\phantom{M}}$ 表各自的条件平均。记
$$
        A_i=\widehat{Z_i Z(w)},\qquad
        M_i=\widehat{Y_i},\qquad K_{ik}=\widehat{X_i X_k}.
$$
全部非负。令 $A_i(J)$ 是只在第一平面上按[普通桥](../traceaxis/color.md#一份公共的底层测度)积分 $J_s$，从 $w$ 走到 $i$，包含终止停留，$s$ 是这条桥的时长。取实际平面半径，归一化使 $A_i(1)=A_i$。

写 $\phi_i=\phi(i/R)$，$\psi_i=\psi(i/R)$，$\bar p_i=p_h(i/R)$，定义
$$
        U_J=\sum_i \frac{\phi_i}{m_R} X_i A_i(J),\qquad
        W_\psi=\sum_j\psi_j X_j
              \left(\frac{M_j}{\lambda m_R}-
                      \frac{\alpha\bar p_j}{R^3\sqrt{g_R}}\right).
$$
则 $\mathbb E_\lambda[U_J W_\psi]$ 正是 (1) 中左式减右主项，用[带场桥](../duplicate/cut.md#固定实场下的读法)代替两条零场桥。确实可以先将 $M_j$ 换回 $Y_j$，因为第一平面的积分及 $X$ 不读第二平面方向。再沿[同一点的拼接](../duplicate/cut.md#固定实场下的读法)在 $i$ 接上 $X$ 臂，到 $j$ 以后接 $Y$ 场腿。给定第一平面半径的路径积分按同一方式恢复当前全图，区别只在前段使用二维角图，仍按一步扣一次实际时间。故保留 $J_s$ 时也无改动。两切口可以在同一点乃至同一次停留内，按顺序分割此停留即可。

将证
$$
       \limsup_R\mathbb E_\lambda |U_J|^2\le C,\qquad
          \lim_{\lambda\to\infty}\limsup_R\mathbb E_\lambda |W_\psi|^2=0 .
                                                                     \tag{2}
$$
其中第一式常数与 $\lambda$ 无关。所有格距上极限含先取有限图的热力学上极限。

## 两枚近点只付一半的闭圈费用

设 $P=Z+\mathrm i Z'$，$Q=Y+\mathrm i Y'$，两者均带上述 $\sqrt2$。给定两平面半径。由[双角 Gram 等式 (3)](../../infrared/sharpness/flow.md#平方恒等式)，
$$
 \begin{aligned}
       4 A_i A_k
         &\le\left(\widehat{P_iP_k\overline{P(w)}^2}\,
                    \widehat{P_i\bar P_k|P(w)|^2}\right)^{1/2},\\
          M_i M_k
         &\le\left(\widehat{Q_i Q_k}\,
                         \widehat{Q_i\bar Q_k}\right)^{1/2}.          \tag{3}
 \end{aligned}
$$
第一行先对两枚磁端 $u,v$ 取荷 $i+k-u-v$ 与 $i-k-u+v$，乘各自的实际长度，再对两磁端的正权求和用 Cauchy。左侧两份条件实二点是相应复二点的一半。第二行把同向场实现为公共辅助角，两个末端都放在那里。所有右侧角矩均为非负实数。两式均允许 $i=k$。

取定标直径 $O(1)$ 的固定大盒。对 $r\in[1/R,1]$ 的二进距离档 $rR/2<|i-k|_\infty\le rR$ 作和，最小档并入剩下的近对和同点。记
$$
             [F]_r=\frac1{m_R^2}\sum_{i,k\ {\rm 在此档}}
                                   \mathbb E_\lambda[K_{ik}F_{ik}].
$$
在 (3) 的每行分别用这个正权的 Cauchy。每一行开根内第一项乘 $K_{ik}$ 以后，取平均得到的是
$$
  \mathbb E_\lambda[X_iX_k P_iP_k\overline{P(w)}^2]
          \qquad\text{或}\qquad
  \mathbb E_\lambda[X_iX_k Q_i Q_k].
$$
由于 $P\cdot P=Q\cdot Q=0$（指颜色向量的双线性内积），这里没有只围住 $i,k$ 的圈。具体地，以 $T_i$ 记原格点总停留时间，$\mu^\lambda$ 含完整桥末图上的同一 $\lambda Y(h)$ 配分比，则
$$
 \begin{aligned}
   \mathbb E_\lambda[X_i X_k P_iP_k\overline{P(w)}^2]
                    &=4\int T_i T_k\,d\mu^\lambda_{w,w},\\
   \mathbb E_\lambda[X_i X_k Q_i Q_k]
                    &=\frac{\lambda^2}{2}
                                  \int T_i T_k\,d\mu^\lambda_{h,h}.    \tag{4}
 \end{aligned}
$$
两枚 $X$ 互接，$P_i,P_k$ 只能各接一枚 $\bar P$ 端，$Q_i,Q_k$ 只能各接一枚纵场腿。外端两种分派合起来给两标记的全部次序。第一行每条外臂的颜色内积为二，第二行各为一，场指数选两枚无序腿付 $\lambda^2/2$。余下的纵腿在整桥末图读。$i=k$ 时三段是三条分别编号的桥，拼成一条桥按两个指定时间点的顺序读取；同一次停留可按三个连续长度分开，两标记同格点的一种次序给 $T_i^2/2$。所以 (4) 也在此处精确成立。

对任意 $\epsilon>0$，(4) 两行在上述档上求和、除 $m_R^2$，至多
$$
                         C_{\lambda,\epsilon}r^{3-\rho-\epsilon}.     \tag{5}
$$
确实分为 $rR$ 级胞后，两次标记的总时间只需付紧盒总时间乘同一条桥的最大加厚胞时间。由[真实时间高矩 (2)](../offdiagonal/separate.md#真实时间的高阶界)，后者的 $k$ 次矩为 $O_k(r^{k(3-\rho)-3})$。这里用该文[固定桥数及场强的递推 (5)](../offdiagonal/separate.md#先处理固定桥数和纵场)，在格点一直迭代至胞宽为常数，故允许 $r$ 随 $R$ 变化。可只用零场一条桥，固定 $\lambda$ 的末表配分比用 Hölder 即可移入。该比有统一的任意固定阶矩，由条件 Jensen、正磁配对放开整桥端对及原图磁指数界得到。取 $k>3/\epsilon$ 充分大即得 (5)。

两行开根内第二项的相应档和至多
$$
                            C_{\lambda} r^{3-2\rho}.                  \tag{6}
$$
事实上用 $K_{ik}$ 乘后复原实际自旋，第二项分别为
$\mathbb E_\lambda[X_i X_k P_i\bar P_k |P(w)|^2]$ 和
$\mathbb E_\lambda[X_i X_k Q_i\bar Q_k]$。当 $i\ne k$ 时二者均至多 $C_\lambda B(|i-k|)^2$，其中
$B(l)=\max_{1\le a\le l}(a/l)^\rho b_a$，超过 $R$ 用 $B(R)$。为看清颜色，在实场展开中取实部，各项有两处异色二次腿 $X_i V_i,X_k V_k$，$V$ 可为 $Z,Z',Y,Y'$。配对后将所有普通磁腿统一换到 $(X+V)/\sqrt2$，不减少允许的收缩总量。具体地，含两个异色二次腿的圈给正迹，两腿在同一条开链上要求磁端同色，在不同开链上则各链两端原要异色。统一换方向后每条过一枚的开链的颜色系数变成一，其余也不减。这就得到[分离磁窗的实场上界](../offdiagonal/window.md#实场与格距极限)中的同轴版本，因为二次矩阵在旋转基上是两平方之差。$i=k$ 时直接用局部有界及磁窗指数界，也有常数上界。每档点对数至多 $C R^6 r^3$，结合 $B(rR)\lesssim b_R r^{-\rho}$ 即得 (6)。

由 (3)–(6) 及逐档 Cauchy，
$$
       [A_i A_k]_r+[M_i M_k]_r
                  \le C_{\lambda,\epsilon} r^{3-3\rho/2-\epsilon}.    \tag{7}
$$
这里重新取了 $\epsilon$。选使指数严格为正的一份。这样就能在**每个固定场强**下先去掉全部近对。

## 远对用磁链

$|A_i(J)|\le A_i$，而 $K_{ik}\ge0$，故第一份平方由 $J=1$ 支配。在每个固定距离档，(3) 第一行开根内两项乘 $K_{ik}$ 后的档和极限都与 $\lambda$ 无关。确实仅有与场轴正交的磁腿和二次腿，按[分离的混色磁链](../duplicate/mixed.md#混色的分离极限)及上述磁源截尾，场腿全部彼此直连，正好消去配分。固定档的边界按体积零测及 (6) 中的逐点上界处理，光滑磁腿与二次位置的碰撞用[分离的磁窗](../offdiagonal/window.md#实场与格距极限)去掉。故在格距上极限后，对 $A_i A_k$ 的逐档 Cauchy 乘积可用 $\lambda=0$ 的 (5)、(6)。超过单位长度的点对并为一档，同样有界。先以 (7) 对固定 $\lambda$ 求和，再用这一逐档事实，得与场强无关的第一式。

在第二份平方中须保留减项。先说明
$$
         \lambda^{-2}\limsup_R [M_i M_k]_r
                      \le C_\epsilon r^{3-3\rho/2-\epsilon}
                      \qquad(\lambda\ge1)                            \tag{8}
$$
对固定档成立。仍用 (3)，将两根号内项的档和分别除 $\lambda^2$。前者按 (4)、[末表撤场](../saturation/center.md#结论)给零场的二访极限乘 $1/2$。后者与前者相差
$$
         \frac2{\lambda^2 m_R^2}\sum_{i,k\ {\rm 在此档}}
                         \mathbb E_\lambda[X_iX_kY'_iY'_k],
$$
其格距极限由无场同一项乘 $2/\lambda^2$ 得到，因为两轴都与场垂直。于是仍用 (5)、(6) 的零场上界。对每个固定 $\lambda$ 先由 (7) 保证档求和与上极限的交换，故 (8) 对 $\lambda\ge1$ 有一致可和尾。

在距离至少 $\delta>0$ 的点对上，用第二平面的同向场圆周 Ginibre 得
$$
                  M_i M_k\le \widehat{Y_iY_k}.
$$
这里同向场用公共辅助角，两个读数都是与辅助角的余弦。因此 $W_\psi$ 平方在远对上的总和至多等于将所有 $M_j$ 换回 $Y_j$ 后的远对和。混合项中只有一个 $M_j$，换回时精确相等。

按[切口撤场的平移](../duplicate/cut.md#从场中撤去最后一枚标记)逐对计算格距极限。这里仅用互离的张量，故平移直接由分离磁链给出，
$$
                 D_{XY}(\psi)\ \mapsto\
                 D_{XY}(\psi)+\lambda\alpha X(\psi p_h).
$$
具体地，一枚 $X_iY_i$ 的 $Y$ 腿接场时给 $\lambda\alpha\bar p_i$ 和一枚 $X$ 磁腿，恰被减项抵消。两张量之间的无场项不变。固定 $\delta$ 时所得远对上界因此为 $O_\delta(\lambda^{-2})$。

对于距离小于 $\delta$ 的剩余点对，混合项非正，直接舍去。第一项按 (8) 的档尾，第二份纯磁项在格距极限由 $\alpha^2\psi p_h$ 与 $\psi p_h$ 对 $G$ 的近对积分上界，因 $X$ 与场正交，紧区上 $G$ 可积。于是先取格距上极限、再送 $\lambda\to\infty$、最后撤 $\delta$，得 (2) 第二式。

## 回到任意历史

由 (2) 与 Cauchy，$\mathbb E_\lambda U_J W_\psi$ 按上述次序趋零。对固定 $\lambda$，前述两份带场桥积分都可用[完整桥后的磁矩集中](../saturation/center.md#结论)换成零场积分。真实时间的两次权和任意历史测试用无筛选的紧区高矩及 $|J_s|\le1$ 即可控制，故误差一致。换回零场后结果已不依赖 $\lambda$，得 (1)。有号窗按非负光滑分解。最后所引[可见续路的证明](../duplicate/visible.md)只需 (1)、[可见代表](visible.md)及宽纪录已有的时间矩，故可直接使用。

本证明需要两个平面互相正交，另留 $X$ 作传递，尚未把这个宽纪录结论降至三、四分量。
