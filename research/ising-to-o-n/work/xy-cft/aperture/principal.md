# 真边缘上的一荷主项与磁聚点的两份边界读数

**原格至极限推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，全格零场。用[两阶单位](kernel.md)的 $a_s,b_s,d_s=b_s/a_s^2$，$z_x=e^{\mathrm i\theta_x}$。以下将[两张壁上的秩一近似](../operator/wall.md#用实际的两枚磁腿作投影)和[真边缘荷系数](../risk/principal.md)的一荷情形写成真概率律上的平方根近似。只用实际尺度比，不假设 W、分离磁矩共形或共形径向空间。

## 两种真实预测

记 $A_s$ 为 $Q_s$ 内全部自旋，$Y_R$ 为 $\partial Q_R$ 及其以外全部自旋。二者按真实边缘分布。令
$$
          H_R=\frac{E[z_0\mid Y_R]}{a_R},\qquad
          B_s=\lim_{|y|\to\infty}
                      \frac{a_s E[z_y\mid A_s]}{G_\infty(0,y)} .
$$
后一个极限存在于 $L^2$，方向任意。两者都只读本盒边界，带正一荷。对 $R\ge C_0s$ 记
$$
                u=a_R/a_s,\qquad v=d_R/d_s.
$$
则
$$
 \boxed{\begin{aligned}
    \|B_s\|_\infty+\|H_s\|_\infty&\le C,\qquad
                      E[H_s\bar B_s]=1,\\
    \left\|\frac{a_s E[z_y\mid A_s]}{G_\infty(0,y)}-B_s\right\|_2
                  &\le C v\qquad (|y|_\infty\ge R).
 \end{aligned}}                                                     \tag{1}
$$
$B_s/a_s$ 在递增盒上是鞅，$a_R H_R$ 对递减外部是逆鞅。内盒的中心允许随嵌套平移。外部的逆鞅保留同一枚源点。

令 $P$ 为 $(A_s,Y_R)$ 的联合律，$Q$ 为真实边缘积。对每个固定 $1\le p<\infty$，
$$
 \boxed{\quad
    \left\|\mathsf H^2\left(\mathcal L(A_s\mid Y_R),
              \big(1+2u\Re(\bar B_s H_R)\big)\mathcal L(A_s)
                       \right)\right\|_{L^p(Y_R)}
                         \le C_p u^2v^2 .
 \quad}                                                             \tag{2}
$$
这里 $\mathsf H^2$ 是平方根密度差的二次积分，$C_0$ 取充分大保证主密度在 $[1/2,3/2]$ 内。特别，联合律同该近似律的总变差至多 $Cuv$，且 $v\lesssim(s/R)^\alpha$。两个因子的选择各自只依赖本端半径。

## 固定外端的因子

取[原格平方根核 (4)](kernel.md#内表的一项主积)的接线首荷 $h_s^R$。写 $\mu_s$ 为 $A_s$ 的全格边缘，$q$ 为给定 $Y_R$ 后相对 $\mu_s$ 的密度，按复数记号取
$$
          q'=1+2\Re(h_s^R\,g(Y_R)),\qquad |g|\le1 .
$$
$h_s^R$ 带负一荷，$\|h_s^R\|_\infty\lesssim u$。由所引用的核比较，$\|\mathsf H^2(q,q')\|_p\lesssim_p u^2v^2$，因 $b_R/b_s=u^2v$。

记 $m_R=E[z_0\mid \partial Q_R=0]\asymp a_R$，其中固定角度零。用 $Q_s$ 上的复磁平均 $M_s=|Q_s|^{-1}\sum_{x\in Q_s}z_x$。有
$$
 \begin{aligned}
     \|E[M_s-z_0\mid Y_R]\|_p&\lesssim_p (s/R)a_R,\\
     |E[M_s h_s^R]-m_R|&\lesssim(s/R)a_R .
 \end{aligned}                                                      \tag{3}
$$
首式由[完整外部下的一阶差分 (3)](kernel.md#完整外部预测)取支撑半径一、测试 $z_x$，逐步相加。次式的期望等于全正外壁时 $M_s$ 的均值减同条件下中心均值。先在半径 $l=\lfloor c R\rfloor$ 的中间壁上作首式，$c$ 足够小且固定。全正外壁下这张中间壁对其全格边缘有固定常数的密度上界。确实以 $Q_l,\partial Q_R$ 为两端，[锁角模板](../report/wire.md#正交固定只计二荷)的零频 $u_0$ 至多 $K\le 1+C\tau_2$，其余频率至多 $u_0\tau_j$，而由[接线两阶](kernel.md#两阶接线)有 $\tau_1\le1/4$ 及 $\tau_j\le\tau_1^j$。故中间壁的平均只付固定常数。给中间壁后的内核与原场相同，得次式。

对任意指定的外角，$E[|M_s|^2\mid Y_R]\lesssim a_s^2$。按[指定壁下的两腿](../fractal/buffer.md#真壁下的逐腿估计)，交叉项受普通二点及 $Ca_R^2$ 之和控制，利用 $X_s\lesssim s^3 a_s^2$。在 $q'$ 下同样成立，由有界密度即可。于是
$$
 \left\| E[M_s\mid Y_R]-E[M_s h_s^R]\,g(Y_R)\right\|_p
              \le C a_s\|\mathsf H(q,q')\|_p
              \lesssim_p a_R v .
$$
这里用 $q-q'=(\sqrt q-\sqrt{q'})(\sqrt q+\sqrt{q'})$ 作 Cauchy，$M_s$ 只配到负一荷。按[普通历史 (2)](../pole/history.md)，$s/R\lesssim v$，故 (3) 给
$$
                    \|m_R g(Y_R)-a_RH_R\|_p\lesssim_p a_R v .
$$
由 $H_R$ 的全正上界，主密度中可以用 $(a_R/m_R)H_R$ 替换 $g$，所得密度仍在 $[1/2,3/2]$ 内，变更的平方 Hellinger 距离在每个固定阶至多 $C_p u^2v^2$。从而以
$$
                  B_s^{(R)}=a_s\overline{h_s^R}/m_R
$$
替换 (2) 的 $B_s$ 时，(2) 已经成立。特别 $\|B_s^{(R)}\|_\infty\lesssim1$。

## 内端取无穷远

固定 $8R\le |y|_\infty\le 32R$，先设 $C_0$ 大。令 $G_y=E[z_y\mid\partial Q_R]$，则 $\|G_y\|_\infty\lesssim a_R$，只须先在 $y$ 周围半径 $R$ 条件化。对任意 $L^2(\mu_s)$ 测试 $f$，原律下 $E[f z_y]=E[fG_y]$。将后者按上节的近似联合律计算，得到
$$
 E_Q\!\left[fG_y\big(1+2u\Re(\overline{B_s^{(R)}}H_R)\big)\right]
                    =\frac{G_\infty(0,y)}{a_s}\, E[f B_s^{(R)}] .
$$
因为 $H_R$ 带一荷，$E[G_y\bar H_R]=G_\infty(0,y)/a_R$。两份联合律之差与 $fG_y$ 配对至多为 $C\|f\|_2a_Ruv$，由平方根比较及两份内边缘相同。用 $G_\infty(0,y)\asymp a_R^2$，即得
$$
             \left\|\frac{a_s E[z_y\mid A_s]}{G_\infty(0,y)}
                              -B_s^{(R)}\right\|_2\lesssim v .      \tag{4}
$$
在 $R\le R'\le2R$ 时，对两次比较取同一远点即可控制 $\|B_s^{(R)}-B_s^{(R')}\|_2$。由 $d_{2^jR}/d_R\lesssim 2^{-\alpha j}$ 相加，得全列极限 $B_s$，且 $\|B_s-B_s^{(R)}\|_2\lesssim v$。结合 (4) 并按固定倍数调整 $R$ 即得 (1) 的误差界。有界倍率的不足可增大 $C_0$。替换回 (2) 时，$H_R$ 有界且两主密度都有固定正下界，故平方根损失仍至多 $Cu^2v^2$，逐外表成立。

各 $B_s^{(R)}$ 都只读 $\partial Q_s$，因为给定此层后接线未改内部核。$E[z_0\overline{B_s^{(R)}}]=a_s$ 直接由定义。取极限得 (1) 的配对。鞅相容性由远腿的条件期望塔式给出。平移中心时对每个固定平移 $x$，$G_\infty(x,y)/G_\infty(0,y)\to1$。例如在两端各取相隔的半径 $\lfloor |y|_\infty/4\rfloor$ 盒，对第一端用 (3) 的差分估计，对第二端用全正比较，即得二点差 $O(|x|a_{|y|_\infty}^2/|y|_\infty)$。

## 任意两份私有报告

设 $U,V$ 分别为 $A_s,Y_R$ 的任意私有处理，噪声相互独立。扩充 $Q$ 使它包含同样的处理，令
$$
                L=2u\Re(\bar B_s H_R),\qquad
                     \Pi L=E_Q[L\mid U,V].
$$
有固定 $\xi>0$ 使
$$
 \boxed{\begin{aligned}
       I(U:V)&=\tfrac12\|\Pi L\|_{L^2(Q)}^2
                                      +O\big(u^2(s/R)^\xi\big),\\
       I(A_s:Y_R)&=u^2 E|B_s|^2 E|H_R|^2+O\big(u^2(s/R)^\xi\big).
 \end{aligned}}                                                     \tag{5}
$$
确实写 $P'=(1+L)Q$。由 H 及[真边缘矩 (2)](../../ising-ii/compact.md#真实边缘下的可积性)，$w=dP/dP'$ 在 $P'$ 下有一致 $3/2$ 阶矩。用
$$
          t\log t-t+1\lesssim (\sqrt t-1)^2(1+\log^+t)
$$
及 (2)，将 $w$ 截断在 $(uv)^{-8}$，上尾用 $w^{3/2}$ 矩，得
$$
        D_{\rm KL}(P\Vert P')\lesssim u^2v^2(1+|\log(uv)|).
$$
上界在私有处理后仍成立。处理后 $P'$ 对真实边缘积的密度为 $1+\Pi L$，其对数模至多 $Cu$。将该对数在 $P$ 下的积分改用 $P'$，由 (2) 只付 $Cu^2v$。最后对 $(1+\Pi L)\log(1+\Pi L)$ 用二阶 Taylor 公式，付 $O(u^3)$。按两侧幂及 $s/R\lesssim v$ 得 (5)。第二行只须取恒等处理，独立边缘上两份正荷的二次复矩为零。

## 任一磁聚点上的强极限

用格距 $1/R$、磁单位 $1/a_R$，沿[单盒预测](cube.md)的任意收敛列，$R$ 先取整数。则在磁耦合上，
$$
          H_R\longrightarrow H,\qquad B_R\longrightarrow B
                  \qquad\text{强于每个固定 } L^p,\quad p<\infty . \tag{6}
$$
两者属于 $\partial Q_1$ 的[共同边界记录](local.md#两侧磁记录之交)，$E[H\bar B]=1$。可按任意固定半径和中心同时使用，常数单位换成相应半径的轴值。定义由各自的磁场律决定。

为证 $H_R$，在 (3) 首行取 $s=\lfloor\epsilon R\rfloor$，用光滑概率窗代替均匀平均。$H_R$ 与该窗按磁单位归一后向外部的投影相差至多 $C_p\epsilon$。固定 $\epsilon$ 的投影按[开外部强投影 (1)](local.md#有隙的多个盒)收敛，非有界输入先用 Wick 截断。再令 $\epsilon\downarrow0$。对 $B_R$，在远处取宽度与距离均可比于 $MR$ 的光滑非负概率窗 $f$，$M$ 固定且大。将 (1) 的远点按 $f(y)G_\infty(0,y)$ 归一后平均，得
$$
             \left\|B_R-
                \frac{E[\sum_y f(y) z_y/a_R\mid A_R]}
                          {\sum_y f(y) G_\infty(0,y)/a_R^2}\right\|_2
                               \lesssim M^{-\alpha} .
$$
固定 $M$ 时分母由二点的分离收敛趋于严格正数，分子由内投影收敛。令 $M\to\infty$ 得二阶强收敛，一致有界性处理其它阶。两种逼近都只需本侧任意固定宽度的边界开层，由[单盒预测 (2)](cube.md#结论)即可。因此 $H,B$ 均属于 $\mathcal J_{\partial Q_1}$。固定倍率改变半径只更换两份收敛到正数的二点比。非整数半径也可先取整，格胞测试误差由磁窗二阶连续和分离核收敛控制。

(5) 与 (6) 给任一聚点中不同半径的真磁互信息的一荷展开，误差保留实际尺度比。这里没有得到高荷扇区的相应单重性。

## 一般形状与严格下界

令 $D$ 为含原点的固定有界 Lipschitz 开集，在原格取落入 $D$ 的格点，并在内沿记一层真边界 $S_{D,R}$。以 $Y_{D,R}$ 表内沿及整个外部，$A_{D,R}$ 表内部及内沿。取 $0<c<1<C$ 固定，使 $Q_{2c}\subset D\subset Q_{C/2}$。定义
$$
 \begin{aligned}
     H_{D,R}&=E[z_0\mid Y_{D,R}]/a_R,\\
     B_{D,R}&=\frac{a_R}{a_{\lceil CR\rceil}}\,
                          E[B_{\lceil CR\rceil}\mid A_{D,R}].
 \end{aligned}
$$
第一式可先在 $\partial Q_{\lfloor cR\rfloor}$ 上预测，再向 $Y_{D,R}$ 投影。第二式与 $C$ 无关，由鞅性也等于 (1) 的同一远腿在 $A_{D,R}$ 上的极限。两者都只读 $S_{D,R}$。由 (6) 及[Lipschitz 两侧投影](germ.md)，它们在任一上述聚点强收敛至 $H_D,B_D$，二者都属于 $\mathcal J_{\partial D}$。确实对任意固定薄层开邻域可用一对稍大、稍小的 Lipschitz 域分别读出该原格表，投影强收敛时先用固定柱函数逼近强收敛的源。也可直接用 $A_{D,R},Y_{D,R}$ 两侧都读出同一边界表，再取 (1) 的记录交。仍有 $E[H_D\bar B_D]=1$。

若 $\partial D$ 上到原点的欧氏距离不恒定，则存在仅依赖形状和模型的 $\delta_D>0$ 使
$$
                E|B_D|^2 E|H_D|^2\ge 1+\delta_D .                   \tag{7}
$$
特别这给立方体上[两种系数不成比例](../risk/exterior.md#两种系数并不成比例)的一荷版本，不用反演或共形。

在每个 $x\in S_{D,R}$ 上有
$$
       E[z_x\overline{B_{D,R}}]/a_R=1,\qquad
       E[z_x\overline{H_{D,R}}]/a_R=G_\infty(0,x)/g_R .
$$
首式由远点比趋一，次式由 $x$ 是已读点。由[空间正交不变性](../../os/field.md#结论和前提)，单位距归一的分离二点极限是径向函数 $G_*(r)$。它严格递减，且对两个固定正半径的降幅有一致正下界。事实上[轴向谱表示](../../infrared/scale.md)给对数凸性，$G_*(r)$ 在各固定半径有统一正下界，且由[两侧幂](kernel.md)在无穷远一致趋零。给 $0<r<t$，选固定 $M>t$ 使 $G_*(M)\le G_*(r)/2$，再在 $r,M$ 间对数凸插值即可。

故可固定两座小球，分别以距原点不同的两个边界点为心，使两球上 $G_*$ 的取值相隔一个固定正数。每球内均可在 $S_{D,R}$ 上选 $\gtrsim_D R^2$ 个点，选集在任一半径 $l$ 的格盒内至多 $C_D(l+1)^2$ 个。具体地，在局部图内选一个格轴方向严格落在内锥中，若无此格轴则取锥内的固定本原整数向量，对其平行格线各取一点。向量每走一步按固定的最近邻折线实现。过图内外两侧的格线可由一小片横截面取 $\asymp_D R^2$ 条，折线与各自直线的距离有固定上界，故取穿界时的内沿点、去掉固定重数即可。计数上界由把盒投影到横截面得到。由 $g_l/g_R\lesssim(R/l)^{3/2}$，沿两选集分别平均 $z_x/a_R$ 得到一致二阶有界的两份测试。两者之差同 $B_{D,R}$ 正交，与 $H_{D,R}$ 的配对模则在极限下有正下界。因而 $H_{D,R}$ 到 $B_{D,R}$ 张成直线的二阶距离有正下界。结合两者的统一上界、配对一及 (6) 的推广，得到 (7)。

对于球心为源点的欧氏球，这一证法的两个测试给出相同配对，未证明球面上的两个变量成比例。
