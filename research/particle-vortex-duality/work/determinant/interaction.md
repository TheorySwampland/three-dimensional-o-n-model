# 正留数下互离带号源的精确交叉费用

**研究推导，待复核。** 用[任意带号源的自身归一](decompose.md)的 $T,A_T,J_T,C,W,\beta,\beta_0,U_\nu,\mathcal F_{T,\nu},c_{T,\nu}$，仍假设 $W=w_{t+}>0$。各团内部允许任意抵消和任意集中。保留每团的独立费用，因而可以跨越总表中局部能量无界的情形。

## 结论

固定有限个互离紧集 $K_i\subset\mathbb R^3$。$\nu_{i,T}$ 是支在 $K_i$ 内的实测度，总变差一致有界，弱星趋于 $\nu_i$。各团允许非中性，净荷甚至可以趋于零。记
$$
 \nu_T=\sum_i\nu_{i,T},\qquad \nu=\sum_i\nu_i,\qquad
 U_{i,T}=U_{\nu_{i,T}},\qquad
 \Delta_T(v_1,\ldots,v_k)=A_T\big(\textstyle\sum_i v_i\big)-\sum_i A_T(v_i).
$$
$K_i$ 没有形状条件。令
$$
   \mathcal D_T=
      c_{T,\nu_T}-\sum_i c_{T,\nu_{i,T}}
                    +\int\Delta_T(U_{1,T},\ldots,U_{k,T}).
$$
当各 $U_{i,T}\in L^2$ 时，$\mathcal D_T$ 就是总表的 $\int A_T$ 最优值减去各团在全空间各自的最优值。任意测度时各单独能量可能无穷，但 $\mathcal D_T$ 的定义仍有限。则
$$
 \boxed{\qquad
     \mathcal D_T\longrightarrow
       \frac1{4\pi C W}
              \sum_{i<j}\iint\frac{d\nu_i(x)\,d\nu_j(y)}{|x-y|}.
       \qquad}                                                      \tag{1}
$$

右端若换成对应的 $\nu_{i,T}$，误差对这些总变差有界的测度族一致趋零。因为独立测度在给定紧集上的有界球弱星紧，交叉核在各对支撑上连续。与[二次极限 (1)](decompose.md#归一和结论)相加，得到
$$
   \mathcal G_{T,\nu_T}(v)+\mathcal D_T
      \ \xrightarrow{\ \Gamma\ }\
       \beta\|v-U_\nu\|_2^2+
       \frac1{4\pi C W}
              \sum_{i<j}\iint\frac{d\nu_i(x)\,d\nu_j(y)}{|x-y|},
                                                                    \tag{2}
$$
仍要求余场平方可积且无散，实窗倾斜可保留。特别若各团缩到一点，(1) 右端只需各团的净荷。无需同号、同一团内不要求最小间隔。以每个 $T$ 的光滑逼近给交叉费用也取同一值，理由是[固定放大因子下的极小值连续性](decompose.md#固定放大因子)和支撑互离时 Coulomb 场的局部一次收敛。下面给出不依赖团内能量的证明。

## 无源球内的梯度上界

先证一个局部估计。令 $P$ 是三维向量上的径向凸函数，$P(0)=0$，满足
$$
       P(z)-\frac\gamma2 |z|^2\quad\text{凸},\qquad
       P(z)\le K |z|^2,\qquad \gamma>0 .
$$
若 $u\in H^1(B_{2r})$ 在给定边值下极小化 $\int P(\nabla u)$，则
$$
                  \|\nabla u\|_{L^\infty(B_r)}
                     \le C_{\gamma,K} r^{-3/2}
                                      \|\nabla u\|_{L^2(B_{2r})}.    \tag{3}
$$
这里不要求 $P$ 光滑，也不假设二阶导数有统一上界。

**光滑情形。** 先设 $P$ 光滑且 Hessian 有上界，所得常数不依赖这份上界。写 $P(z)=p(|z|)$，$s=|\nabla u|$，$e=\nabla u/s$，$L=\nabla^2P(\nabla u)$。由凸差商，
$$
             0\le p'(s)\le K' s,\qquad
           L=\frac{p'(s)}s I+
                     \left(p''(s)-\frac{p'(s)}s\right)e\otimes e.
$$
在 $s=0$ 用连续延拓的矩阵。每个 $u_i=\partial_i u$ 在内部属 $H^1$ 且满足 $\operatorname{div}(L\nabla u_i)=0$。确实先对 Euler 方程取差商，系数是两点梯度连线上的 Hessian 平均，以内部切口平方乘 $u$ 的差商作测试。用正下界和当前有限上界得到梯度差商的局部二阶范数界，取弱极限再用平均系数的有界收敛即可。

取非负光滑紧支切口 $\eta$、$f(s)=\min(s,M)^a$，其中 $a=0$ 时取一，其余只需 $a\ge1$。分别以 $\eta^2 f(s)u_i$ 测试并求和。此测试关于 $\nabla u$ Lipschitz。因 $f'\ge0$，
$$
       \gamma \int\eta^2 f(s)|D^2u|^2
                 \le -2\int\eta f(s)s\,\nabla\eta\cdot L\nabla s.
$$
右端矩阵的第一项至多贡献 $K'\int\eta f(s)s|\nabla\eta||D^2u|$ 乘常数。第二项设
$$
          H(s)=\int_0^s (t p''(t)-p'(t)) f(t)\,dt .
$$
由于 $p''\ge0$ 且 $p'(s)\le K's$，有 $|H(s)|\le 2 K's^2 f(s)$。

于是将 $\eta\nabla\eta\cdot(e\otimes e)\nabla H(s)$ 分部积分，利用 $|\nabla e|\le C|D^2u|/s$，第二项的绝对值至多
$$
       C\int f(s)
          \big[(|\nabla\eta|^2+\eta|D^2\eta|)s^2
                    +\eta|\nabla\eta|s |D^2u|\big].
$$
可先将 $e$ 换成 $\nabla u/\sqrt{s^2+\delta^2}$ 后分部积分。$M$ 和光滑密度固定，$|\nabla H(s)|$ 由常数乘 $s|D^2u|$ 控制，$H(0)=0$，对 $s>0$ 的导数估计有同一上界，故可送 $\delta\downarrow0$。这里的乘积积分也可先对 $H$ 截值再恢复，导数按同一可积界控制。

合并两项，以 Young 吸收，得
$$
        \int\eta^2 f(s)|D^2u|^2
             \le C_{\gamma,K}
                      \int(|\nabla\eta|^2+\eta|D^2\eta|)s^2 f(s).
$$
若外球上 $s\in L^q,\ q=a+2$，可送 $M\to\infty$，并对 $\eta s^{q/2}$ 用 Sobolev 不等式。选择从 $B_l$ 截到 $B_m$ 的切口，$r\le l<m\le2r$，得到
$$
      \left(\int_{B_l}s^{3q}\right)^{1/3}
                      \le\frac{C q^2}{(m-l)^2}\int_{B_m}s^q .
$$
取 $q=2\cdot3^j$，球半径从 $2r$ 沿 $r+2^{-j}r$ 下降，逐次开 $q$ 次方后乘积收敛，给 (3)。

**撤去光滑假设。** 先以 $\delta\downarrow0$ 取
$$
      P^\delta(z)=\inf_y\{P(y)+|z-y|^2/(2\delta)\}.
$$
它径向、上界不变且强凸常数至少 $\gamma/(1+\delta\gamma)$，后者在 $P(y)-\gamma |y|^2/2$ 上完成平方即可。它的梯度为 $(z-y_z)/\delta$，$y_z$ 是唯一极小点。由 $P$ 次梯度单调性，$y_z$ 及 $z-y_z$ 对 $z$ 都为一 Lipschitz，故其 Hessian 有有限上界。再用半径 $\delta$ 的径向光滑概率核卷积并减去零点值，得光滑密度 $P_\delta$。正下界保持，二次上界只放大固定倍。事实上在 $|z|\ge\delta$ 直接用原上界，在内球将卷积导数两次放到核上，Hessian 至多是 $C\delta^{-2}$ 乘半径 $2\delta$ 球上 $P^\delta$ 的上界。$P_\delta\to P$ 局部一致。

以 $u$ 为边值取光滑密度的极小场 $u_\delta$。二次下界及边值竞争给共同 $H^1$ 界。任一弱极限都极小化原密度，因为对固定场有支配收敛，下极限在 Fenchel 式中先用任意有界向量测试。由共同正二次下界，共轭函数也局部一致收敛，取测试的上确界即可。强凸性使弱极限唯一且梯度二阶强收敛，后者用 $u_\delta,u$ 的中点及费用收敛。因此 (3) 传给原密度。

## 极小场在源外

取[有弱三半次界的极小场 (5)](decompose.md#选择一个具有统一界的极小场) $m_{T,\sigma}$，$\sigma$ 为任意总变差有界的源。在无源球内，$h=\nabla A_T(m_{T,\sigma})=\nabla u$，$u\in H^1$，且 $m_{T,\sigma}\in\partial P(h)$，$P=A_T^*$。因 $\operatorname{div}m_{T,\sigma}=0$ 于该球，$u$ 极小化 $\int P(\nabla u)$。按[全域 Hessian 的对偶](../guard/physical.md#平行四边形)及缩放，$P$ 有共同正强凸常数和共同二次上界。因此在 $B_{6r}(x)$ 不遇源时，由 (3) 和该极小场的局部平方积分估计，
$$
             \|m_{T,\sigma}\|_{L^\infty(B_r(x))}\le K r^{-2}.
                                                                    \tag{4}
$$
用到了 $|h|$ 和 $|m_{T,\sigma}|$ 的两面比较。因而 $m_{i,T}=m_{T,\nu_{i,T}}$ 在距 $K_i$ 固定正距离处一致有界，在无穷远按 $K|x|^{-2}$ 一致衰减。

在 $\mathbb R^3\setminus K_i$ 上还有
$$
           m_{i,T}\longrightarrow U_{\nu_i}
                      \quad\text{于各个局部 }L^p,\quad p<\infty.     \tag{5}
$$
按[强分布收敛 (6)](decompose.md#选择一个具有统一界的极小场)只需加强局部二阶收敛。固定无源小球，记 $h_{i,T}=\nabla A_T(m_{i,T})$。由 (4) 及[局部一致极限 (3)](decompose.md#固定放大因子)，$h_{i,T}-2\beta m_{i,T}$ 一致趋零。在该球将 $h_{i,T}-2\beta U_{\nu_i}$ 写成 $\nabla u_T$ 并令 $u_T$ 的均值为零。
由局部梯度有界及梯度弱极限为零，$u_T\to0$ 于 $L^2$。对球内任一非负光滑紧支 $\eta$，用无散性，
$$
   2\beta\int\eta |m_{i,T}-U_{\nu_i}|^2
          =-\int u_T\nabla\eta\cdot(m_{i,T}-U_{\nu_i})+o(1).
$$
右端趋零，(4) 再给其余 $p$。

## 各自极小场的叠加

写 $M_T=\sum_i m_{i,T}$，$m_T=m_{T,\nu_T}$。由 (4) 及固定的团距，在每一点至多一份 $m_{i,T}$ 可以没有共同上界。设
$$
          R_T=\nabla A_T(M_T)-\sum_i \nabla A_T(m_{i,T}).
$$
则
$$
                \|R_T\|_\infty\le K,\qquad \|R_T\|_2\to0.           \tag{6}
$$
确实梯度有共同 Lipschitz 常数，可以减去那一份可能大项，其余各项就给共同上界。无穷远还可取 $K|x|^{-2}$。有界球上，所有场模不超过 $B$ 时 $R_T\to0$ 一致，因为梯度局部一致趋于线性。剩余集合体积至多 $K B^{-3/2}$，由弱三半次界。先送 $T$ 再送 $B$ 得 (6)。

令 $w_T=m_T-M_T$，它是平方可积无散场，且由 (5) 所引用的全空间弱三半次界有 $|\{|w_T|>s\}|\le K s^{-3/2}$。在 $M_T$ 处用 $\mathcal F_{T,\nu_T}$ 的支撑面。由[无散方向的梯度 (4)](decompose.md#固定放大因子)及各自的极小性，相对 $w_T$ 的配对中只留下 $R_T$，故
$$
 0\le\mathcal F_{T,\nu_T}(M_T)-c_{T,\nu_T}
       \le \left|\int R_T\cdot w_T\right|
       \le K\left(B^{1/4}\|R_T\|_2+B^{-1/2}\|R_T\|_\infty\right).
$$
末项在 $|w_T|\le B$ 用二阶，在其余部分用一次积分。代入 (6)，再送 $B\to\infty$，可把总表的极小场换成各团极小场之和，代价趋于零。

## 交叉积分

由 (4) 和库仑场的同一外界，每对不同指标的交叉乘积绝对可积。并且
$$
       \int U_{i,T}\cdot(m_{j,T}-U_{j,T})=0
                                              \qquad(i\ne j).        \tag{7}
$$
将 $\nu_{i,T}$ 在自身紧集的固定邻域内光滑卷积，得到全空间平方可积梯度，故与括号内无散场正交。在此邻域，括号项有界，梯度以一次积分收敛。其外梯度按平方收敛，因此 (7) 成立。展开 $\mathcal F_{T,\nu_T}(M_T)$，用 (7) 消去交叉项中一端取 Coulomb 场、另一端取无散修正的部分，得
$$
             \mathcal D_T=\int\Delta_T(m_{1,T},\ldots,m_{k,T})
                                                      +o(1).         \tag{8}
$$
这只对不同团作交叉内积，没有把每一团的库仑平方积分从无穷中分出。

由梯度 Lipschitz，
$$
                 |\Delta_T(v_1,\ldots,v_k)|
                        \le 2\beta\sum_{i<j}|v_i|\,|v_j|.
$$
在 (8) 中可将 $\Delta_T$ 换为 $\beta|\sum_i v_i|^2-\beta\sum_i|v_i|^2$，其中两份平方仍按差读。
确实有界球内至少二者之一有共同上界，所有场在固定有界范围时用局部一致收敛，其余部分用弱三半次的一次尾积分。无穷远用 $K|x|^{-4}$ 控制全部交叉项。

对 $i\ne j$，在 $K_i$ 的固定小邻域内，$m_{i,T}$ 以局部 $L^{4/3}$ 弱收敛到 $U_{\nu_i}$，$m_{j,T}$ 则由 (5) 以局部 $L^4$ 强收敛到 $U_{\nu_j}$。交换两个紧集同理，其余位置直接用强收敛及远尾。因此
$$
        \lim_T\int m_{i,T}\cdot m_{j,T}
         =\int U_{\nu_i}\cdot U_{\nu_j}
         =\iint\frac{d\nu_i(x)\,d\nu_j(y)}{4\pi|x-y|}.
$$
末式可先光滑化再分部积分，按 (7) 的同一理由撤去光滑化。代入 (8) 证明 (1)。

## 逐点费用的读法

若各团在每个 $T$ 都是有限点表，物理第一重坐标取 $Tx$。用[绝对减除 (1)](absolute.md#结论)分别定义每一非中性团的连续费用，这里只作变分读数。因 $W>0$，无穷远的球外积分收敛，有限域仍为 Coulomb 场加平方可积无散场，由[单点减除判准](../match/part.md#单点减除)的局部证明即可。将总表和各团分别在自己的 Coulomb 场处取值，从各自的最小值减去该值后乘 $T$，正得 $c_{T,\nu_T}$ 及 $c_{T,\nu_{i,T}}$。取总表 Coulomb 场费用减去各团 Coulomb 场费用，点乘子的常数逐项抵消，乘 $T$ 即得定义中的交叉积分。

特别，若每团只有一个点，则每个单球层都由纯径向场取等，故一枚 $b$ 荷的独立常数是[绝对远距式 (1)](amplitude.md#单荷常数与壳费用)的 $\Psi_t(b)$。于是 (1)–(2) 在此给出[多点 Coulomb 交叉公式](../dilution/residue.md#结论)的绝对版本。一般团的独立常数应取全团的实际变分极小值，不能预先只算净荷的 $\Psi_t$。
