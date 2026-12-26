# 带有限个固定端时的活动时间

**原格引理，研究推导待复核。** 沿用[任意剂量表](envelope.md)的三维最近邻零场自由 XY、$\beta_\chi$ 和径向权 $D(l),B(l)$。写
$$
  H=\sqrt{R^3 Y_R},\qquad b_*=\sqrt{Y_R/R^3},\qquad
  u_R=B(R)/b_*,\qquad
  q_x=\cos2\theta_x,\quad X_x=\cos\theta_x,\quad
  Q=H^{-1}\sum_{x\in Q_R}q_x .
$$
假定 $u_R\to0$。这不依赖于所取固定 $\rho>3/2$。确实 $l^{3/2}b_l\lesssim\sqrt{Y_l}$，因此在
$$
            u_R=\max_{1\le l\le R}
                (l/R)^{\rho-3/2} l^{3/2} b_l/\sqrt{Y_R}
$$
中，$l\le\epsilon R$ 的部分对每个这样的 $\rho$ 都一致趋小，其余固定比例区间的不同幂彼此可比。特别可用[二荷白噪声的矩收敛](../winding/white.md)。

## 目标

令 $P$ 为位置固定的普通端和双荷端的表，一共至多四个中心，至多两枚双荷。各标签取任意正负，乘积记 $Z_P$。位置可以随 $R$ 变化，甚至重合。使用下文的价格 $W(P)$。对某个固定 $C$，**同一个 $C$ 适用于所有固定 $j\ge0$**，有
$$
 \boxed{\quad
  \limsup_{R\to\infty}\ \sup_P
     \frac{\langle Z_P Q^j\rangle}{j!\, W(P)}
                   \le [t^j]\ C(1+t+t^2)e^{C t^2}.
 \quad}                                                             \tag{1}
$$
这里只在取上极限以前固定 $j$，有限图误差常数可以任意依赖于 $j$。这一步区别于仅在无固定端时的白噪声收敛。

## 平坦剂量的权和局部插入

取 $w_x=1/H$ 于 $Q_R$。在[位置权的构造](envelope.md#双荷的附加项)中相当于先把 $w$ 除一个固定常数以满足二范数要求。所得 $B_x(l),D_x(l)$ 一致可比于
$$
 \bar B(l)=B(l)+b_*,\qquad
 \bar D(l)=D(l)+d_*,\qquad
 d_*=\frac1H\sum_{y\in Q_R}D(r(0,y))\bar B(r(0,y)).                 \tag{2}
$$
事实上 $B_0(x)\asymp b_*$，上界由平方和，下界在从 $x$ 指向盒内的一份八分体上用 $\sum_{l\le R} l^2 b_l^2\asymp Y_R$。$M$ 在一致范数上不增加，$T$ 在平坦剂量下行和有界，在原构造中预选 $a$ 足够大，得 $u(x)\asymp b_*$。于是 $v_0(x)\asymp d_*$，只用径向递减和同一八分体比较。对极大平均求几何级数仍有 $v_*(x)\asymp d_*$。以 $\bar B,\bar D$ 作[整表计价](envelope.md#需要的两件事)得到 $W(P)$。对任意固定端数都可用
$$
             \sum_{y\in Q_R} H^{-1} W(P_y)\lesssim_n W(P),           \tag{3}
$$
其中 $P_y$ 增加一枚双荷，$n$ 为原中心数。原插入证明中只有最近旧中心的选择数及其余中心各损失固定倍数依赖于 $n$。

令 $D_0\subset Q_R$ 为边长至多 $C_0\epsilon R$ 的格盒与 $Q_R$ 的交，$0<\epsilon<1$，$R\ge1/\epsilon$。在 $D_0$ 内加双荷时，将剂量及两权改为
$$
    w'_y=\frac{\mathbf1_{D_0}(y)}{\epsilon^{3/2}H},\qquad
    B'(l)= B(l)+\epsilon^{-3/2} b_*,\qquad
    D'(l)= D(l)+\epsilon^{-3} d_* .
$$
(3) 对这组权仍成立，常数不依赖于 $\epsilon,R,D_0$。确实对任意 $x$，略去自变量 $r(x,y)$，
$$
 \sum_y w'_y B'\lesssim1,\qquad
 \sum_y w'_y B B'\lesssim\epsilon^{-3/2} b_*,\qquad
 \sum_y w'_y D B'\lesssim\epsilon^{-3} d_* .
$$
第一项用 Cauchy 及 $\#D_0\lesssim\epsilon^3 R^3$，第二项用 $B$ 的平方和及第一项，第三项直接用 (2)。代入最近中心的证明即可。这里仅用插入求和，不需要在这些新权下再选偶极。

因此对任意位置固定的 $m$ 个旧端表 $P_0$、固定的 $k$，增加 $k$ 枚双荷并按原剂量在 $D_0$ 上求和，有
$$
     H^{-k}\!\!\sum_{y_1,\ldots,y_k\in D_0}
               \langle Z_{P_0} z_{y_1}^{\pm2}\cdots z_{y_k}^{\pm2}\rangle
             \lesssim_{m,k}\epsilon^{3k/2-3m} W(P_0).               \tag{4}
$$
先用[零场分离多点](../../non-gaussianity/twoplane/envelope.md#分离多点)，再按新权迭代 (3)。旧端的权各至多增加 $\epsilon^{-3}$ 倍。这一粗略的损失只对固定的旧端数支付。

## 普通桥和已有固定标记的圈

把 $P$ 的每个普通端换成 $X_x$、双荷端换成 $q_x$，所得乘积为 $J_P$。由于所有荷矩非负，
$\langle Z_P Q^j\rangle\le 2^4\langle J_P Q^j\rangle$。普通端数奇时两式都为零。

先在有限自由图上用[实际时间中的实色标记](../winding/mass.md#沿圈的颜色)。读出全部普通端的开桥，普通端都选第一实色。把固定双荷标到这些桥和若干真空圈上，保留载有固定标记的所有圈。称这些桥与保留圈为活动对象。用 $\mathcal M$ 表示这样得到的非负测度，其中包含所有固定标记的时间积分，但**暂不**施加保留圈上固定标记数的偶性。具体地，按固定标记到开桥的分配以及其余标记在圈上的非空分组求和，每组读一枚不同的圈。全体开桥的两端颜色因子各为 $1/2$，圈上的实色因子留待下面计算。按[指定圈的配分比](../winding/soup.md#保留和删去的条件律)，读完后其余真空就是剩余平方半径上的条件真空。$\mathcal M$ 的对象数最多四个，圈可按最小固定标号编号。即使格点相同，每个标记也有自己的标签。

对活动对象 $\gamma$ 记
$$
      l_\gamma(D_0)=H^{-1}\sum_{x\in D_0}T_x^\gamma,\qquad
      l_\gamma=l_\gamma(Q_R),\qquad L(D_0)=\sum_\gamma l_\gamma(D_0),
                         \quad L=\sum_\gamma l_\gamma .
$$
$T_x^\gamma$ 是实际时间。记 $\mathcal O$ 为已有奇数个固定标记的活动圈集。实色矩阵是 $\operatorname{diag}(1,-1)$，每条开桥可以再放任意枚标记，每枚圈要求最后的总数为偶。于是按非负系数幂级数，
$$
 \langle J_P e^{t Q}\rangle
  =\int F_{\rm rem}(t)\!
       \prod_{\rm 桥} e^{t l_\gamma}
       \prod_{\rm 偶圈}\cosh(t l_\gamma)
       \prod_{\gamma\in\mathcal O}\sinh(t l_\gamma)\,d\mathcal M .    \tag{5}
$$
$F_{\rm rem}$ 用余真空的实际振幅求二荷矩母函数。按荷展开和 Ginibre，其每阶系数至多为全格 $F(t)=\langle e^{tQ}\rangle$ 的相应系数。该结论允许活动圈中含有零步圈。

## 预留奇圈的一枚标号

对 $a=0,1,2$ 记
$$
          d\nu_a=\mathbf1_{\{|\mathcal O|=a\}}
                       \prod_{\gamma\in\mathcal O} l_\gamma\,d\mathcal M .
$$
同时保留这 $a$ 个时间积分的位置，称为预留位置。以下断言对所有 $P$ 一致，
$$
        \int d\nu_a\lesssim W(P),\qquad
        \int L^j\,d\nu_a=o_j(W(P))\quad(j\ge1\text{ 固定}).          \tag{6}
$$
第一项只须在 $\langle J_P Q^a\rangle$ 中留每个奇圈各加一枚标号的项，再用 (3)。相同理由，对任意固定 $k\ge1$，
$$
 \begin{aligned}
   \int L(D_0)^{2k}\,d\nu_a
      &\le C_k\,\langle J_P Q^a
                         (H^{-1}\sum_{x\in D_0}q_x)^{2k}\rangle\\
      &\le C_k'\epsilon^{3k-18} W(P).                              \tag{7}
 \end{aligned}
$$
第一步把 $L(D_0)^{2k}$ 以各活动对象的 $2k$ 次方之和放大。将 $2k$ 枚新标签全加在同一对象上，所有圈的偶性都保持，故确是所列实色矩的非负部分。第二步先把预留位置当作旧端，合计最多六个，用 (4)，再用 (3) 将预留位置求和。这些矩的有限图读数可由全格读数上界。用整盒代替 $D_0$ 还得到所有固定阶 $O_k(W(P))$ 的矩界。

在 $Q_R$ 用边长约 $\epsilon R$ 的网格，记各格三倍放大后最大的 $L(D_0)$ 为 $L_*$。由 (7) 得
$$
             \int L_*^{2k}d\nu_a\lesssim_k
                                   \epsilon^{3k-21} W(P).
$$
固定 $k>7$。估计 $\int L^2 d\nu_a$ 时只须对各对象分别求两次时间积分。若两位置之间、或某一位置到固定端或预留位置之间有距离小于 $\epsilon R$，则这一部分至多 $C\int L_* L\,d\nu_a$，由 Hölder 在除以 $W(P)$ 后随 $\epsilon\downarrow0$ 一致趋零。这个估计允许预留位置随所读轨道变化。

剩下的两位置各离所有旧端及彼此至少 $\epsilon R$。在 $\langle J_P Q^{a+2}\rangle$ 中仍只留同一活动对象上的两枚标签。对每组位置先用零场分离多点的**原始径向权**。原有各端的距离至多缩小 $1/\epsilon$ 倍，因此它们的权用含附加项的 $W$ 计价，只付依赖 $\epsilon$ 的固定倍数。最后两枚各只需 $C_\epsilon B(R)$。求和后这部分至多
$$
           C_\epsilon (R^3 B(R)/H)^2 W(P)=C_\epsilon u_R^2 W(P),
$$
其中预留位置仍用 (3) 求和。先送 $R\to\infty$，再送 $\epsilon\downarrow0$，得 (6) 的二次情形。其余次数由已得的任意固定高矩和 Hölder 推出。

## 回到系数

在 (5) 中用 $\cosh x\preceq e^x,\ \sinh x\preceq x e^x$，偏序指逐系数。得到
$$
 \frac{\langle J_P e^{tQ}\rangle}{W(P)}
           \preceq F(t)\sum_{a=0}^2 t^a
                         \frac{\int e^{t L}d\nu_a}{W(P)} .
$$
有限图左侧可取全格自由极限。右侧的 (6) 对有限图一致，只须先在每个固定阶使用它。由[白噪声矩](../winding/white.md#开桥上的标记)，$F$ 的每一固定阶系数上极限受同一个 $e^{Ct^2}$ 逐系数控制。具体地，整盒权的二阶矩一致有界，各高阶除磁窗以外没有固定端，非 Wick 部分在每个固定阶趋零。因此只剩下 (6) 中的零次项，得到 (1)。
