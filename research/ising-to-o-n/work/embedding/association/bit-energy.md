# 交错二值报告保留的角流方差

设三维零场最近邻 XY 铁磁在 $\beta>0$ 的全对齐磁化为零，$\eta$ 是任意 Gibbs 态。按[交错报告](bit.md)，偶点读 $X$ 号、奇点读 $Y$ 号，各点独立地以任意 $0\le\epsilon_i\le 10^{-10}$ 的概率改报公平符号。沿用[二值 Ward 恒等式](bit-current.md)的角流 $j_{ij}=\beta\sin(\alpha_j-\alpha_i)$，报告律 $\lambda$ 及条件核 $P_y$。给有限支撑 $\phi:\mathbb Z^3\to\mathbb R$，写
$$
     T_\phi=\sum_{\{i,j\}}(\phi_i-\phi_j)j_{ij},\qquad
     U_\phi(y)=P_y T_\phi,\qquad
     E(\phi)=\sum_{\{i,j\}}(\phi_i-\phi_j)^2 .
$$

**定理。** 有常数 $c_\beta>0$，同时对上述所有态、误报率和测试成立
$$
 \boxed{\qquad
       c_\beta E(\phi)
        \le \operatorname{Var}_\lambda U_\phi
        \le \operatorname{Var}_\eta T_\phi - c_\beta E(\phi).
 \qquad}                                                             \tag{1}
$$
这里 $\operatorname{Var}_\eta T_\phi
=\beta\sum_{\{i,j\}}(\phi_i-\phi_j)^2\,\eta(s_i\cdot s_j)\le\beta E(\phi)$。因此报告保留的方差和丢失的方差都占固定正比例。定理限于梯度测试，未给出任意反对称边表的相同结论。它不假定 $\eta$ 平移不变，也没有推得任意 Gibbs 态唯一。

上界和原方差等式已由[条件方差和二阶响应 (5)–(6)](bit-current.md#二阶响应)给出。证明下界时，只须处理恒定误报率 $\epsilon=10^{-10}$。事实上已有误报可再经一次独立通道，以概率 $(\epsilon-\epsilon_i)/(1-\epsilon_i)$ 重新读公平符号，得到这一恒定误报率。再加噪声只能降低条件均值的方差。

## 单点改变的 Fourier 系数

写 $(\tau_x y)_z=y_{x+z}$，$s(x)=(-1)^{x_1+x_2+x_3}$，$p_*=(\pi,\pi,\pi)$。定义
$$
         K_a(y)=J_{0,e_a}(y),\qquad
         D(y)=\sum_{j\sim0}J_{0j}(y),\qquad J_{ij}(y)=P_y j_{ij}.
$$
平移奇数步要交换两根坐标轴，因而改变角流的符号。由后验唯一性，
$$
 J_{x,x+e_a}(y)=s(x)K_a(\tau_x y),\qquad
 D(y)=\sum_{a=1}^3(K_a(y)+K_a(\tau_{-e_a}y)),\qquad
 U_\phi(y)=\sum_x s(x)\phi_x D(\tau_x y).
                                                                    \tag{2}
$$
这些函数都指数局部，即保持 $Q_r=[-r,r]^3$ 中的报告不变时，改动其它报告只能使函数值改变至多 $C e^{-cr}$。

用 $\Delta_i F$ 记把报告 $i$ 设为正或负的两次读数之差。对指数局部 $F$，定义
$$
        M_F(q,y)=\sum_x e^{\mathrm i q\cdot x}
                      \Delta_0(F\circ\tau_x)(y),\qquad q\in\mathbb T^3 .
$$
因一致指数衰减，此函数连续。由 (2)，
$$
     M_D(q,y)=\sum_a(1+e^{\mathrm i q_a})M_{K_a}(q,y),\qquad
     w(q)=\sum_a|1+e^{\mathrm i q_a}|^2.
$$

下面证明存在有限多份确定的报告 $y^1,\ldots,y^m$ 和 $c>0$，使
$$
 \boxed{\qquad
     \sum_{\ell=1}^m|M_D(q,y^\ell)|^2\ge c\,w(q)
                       \qquad(q\in\mathbb T^3).
 \qquad}                                                             \tag{3}
$$
这里利用一个平移不变参考态排除普通频率上的公共零点。在此之后，(3) 和点态的有限能量便能给出任意 Gibbs 态的下界。

## 公共零点与平移差

固定指数局部 $F$，允许复值。若 $M_F(q,\cdot)$ 恒为零，则有指数局部函数 $H_z$ 满足
$$
  F-F(+)=\sum_{z\in\mathbb Z^3}
            (H_z\circ\tau_z-e^{-\mathrm i q\cdot z}H_z),
 \qquad
  \|H_z\|_\infty+\sup_{r\ge0}e^{c r}\operatorname{osc}_r H_z
                \le C e^{-c|z|}.                                   \tag{4}
$$
这里 $+$ 为全正报告，$\operatorname{osc}_r$ 只比较在 $Q_r$ 内相同的两份报告。

证明取平移不变的字典序，以 $I y$ 表示保留原点及其过去报告、以后的都改成正。置
$$
      H_z(y)=-\mathbf1_{\{y_0=-1\}}\,
                       \Delta_0(F\circ\tau_{-z})(I y).
$$
在全正报告上按字典序写入 $y_z$ 时，第 $z$ 项的改变量恰是 $H_z(\tau_z y)$。先写有限支撑的负报告，这给出 $\sum_z H_z\circ\tau_z=F-F(+)$，再以一致可和性取极限。另一方面，$\sum_z e^{-\mathrm i q\cdot z}H_z$ 就是 $-\mathbf1_{\{y_0=-1\}}M_F(q,I y)$。上确界以 $C e^{-c_0|z|}$ 控制，半径 $r>|z|$ 时变差还以 $C e^{-c_0(r-|z|)}$ 控制，合并即得 (4) 中的某个 $c>0$。

特别地，若 $q=0$ 或 $q=p_*$，则 (4) 使 $F-F(+)$ 在任意周期为四的报告上满足
$$
          \sum_{x\in\{0,1,2,3\}^3} e^{\mathrm i q\cdot x}
                   (F(\tau_x y)-F(+))=0 .                            \tag{5}
$$

## 两个特殊频率

先取 $q=0$。全正报告满足 $D(+)>0$。事实上在有限自由盒删去原点，在剩余报告条件律下设 $H=\beta\sum_{j\sim0} Y_j$，$Y_j=\sin\alpha_j$。由[出口公式 (1)](bit-current.md#角流与翻转率)，把原点放回后两率的差为
$$
        \frac{1-\epsilon}{2\pi}\,
                \frac{\mathbb E[e^H-e^{-H}]}{\mathbb E Z_0(+)}.
$$
给定全部坐标的绝对值，$Y$ 符号在奇点受到同号场 $\operatorname{arctanh}(1-\epsilon)$，偶点无场，耦合非负。故 $H$ 的全部奇次矩非负，且每个邻点 $j$ 有 $\mathbb E Y_j\ge(1-\epsilon)\mathbb E|Y_j|$，由 Ising 第一、第二 Griffiths 不等式。最后一项由单点条件密度一致下界严格离零。分母有一致上界，送盒趋于全格即证 $D(+)>0$。把偶点报告全改成负相当于反射第一轴，$D$ 变号，平移奇数步后则对应反射第二轴，$D$ 同样变号。因而 (5) 对 $F=D$ 不成立，$M_D(0,\cdot)$ 不恒零。

再取 $q=p_*$。若 $F=\sum_a v_a K_a$ 满足 $M_F(p_*,\cdot)=0$，则在[螺旋报告](bit-helix.md)上由 (2) 和 (5) 得 $v\cdot\kappa=0$，因为 $K_a(\tau_x y)=s(x)\beta v_* \kappa_a$，$v_*>0$。八个 $\kappa$ 张成全空间，所以 $v=0$。于是可取三份报告，使 $M_{K_a}(p_*,y^\ell)$ 组成可逆矩阵。由连续性和 $M_D$ 的表达式，(3) 在 $p_*$ 的邻域成立。

## 参考报告律的普通频率

选取自由平移不变态 $\nu$ 为参考，自旋律的混合性和反射正性可用[平移不变态分类](../../continuity/state.md)和[反射与混合](../../continuity/ergodic.md#二反射与混合)。其报告律 $\lambda_0$ 在所有平移下不变，因为 $\nu$ 也在交换 $X,Y$ 之下不变。下面在 $\lambda_0$ 下取平移协方差谱，采用
$$
      \operatorname{Cov}(F\circ\tau_x,G)=
          \int e^{-\mathrm i p\cdot x} f_{F,G}(p)\frac{dp}{(2\pi)^3}
$$
的约定，第二个变量取复共轭。记 $f_F=f_{F,F}$。

给出所需的谱界。若 $F$ 为 $Q_r$ 的报告读数，则其谱有密度，且对任意与 $0,p_*$ 不交的紧集 $B$，
$$
       \mathop{\rm ess\,sup}_{p\in B} f_F(p)
                    \le C_B(1+r)^3\|F\|_\infty^2 .                   \tag{6}
$$
先看 $\nu$ 中的自旋读数 $A$。由[任意块的谱估计 (6)](../../continuity/maximal.md#无标量假设的离轴估计)，在步长 $l=8(r+1)$ 及 $l+1$ 的两个子格上，密度各由 $C\operatorname{Var}_\nu A/|p|^2$ 控制。该证明只需步长至少为 $8(r+1)$，同样用于 $l+1$。原谱在 $p\mapsto lp$ 下的推前绝对连续，所以原谱也绝对连续，且在 $p$ 的密度最多为子格在 $lp$ 的密度乘 $l^3$。在两个步长中至少一个满足 $|lp|\ge|p|/2$ 或 $|(l+1)p|\ge |p|/2$，这里用环面距离。因此原谱密度至多为 $C(1+r)^3\operatorname{Var}_\nu A/|p|^2$。

对报告读数先给定原自旋取条件均值。第 $x$ 个平移所得是 $A\circ\tau_x+s(x)A'\circ\tau_x$，其中 $A,A'$ 为把读数按两套交错坐标轴取条件均值后的半和、半差。交换两根轴使 $A'$ 变号而保持 $A$，故两族正交。相应谱为原谱与移到 $p_*$ 的谱之和。余下的误报波动在平移支撑不交时协方差为零，谱密度至多为 $C(1+r)^3\|F\|_\infty^2$，得 (6)。

若 $H_z$ 如 (4)，按半径逐层保留报告、其余改为正，增量是上确界至多 $C e^{-c(r+|z|)}$ 的 $Q_r$ 读数。由 (6) 和谱密度平方根的三角不等式，
$$
      \mathop{\rm ess\,sup}_{p\in B}\sqrt{f_{H_z}(p)}
                                     \le C_B e^{-c|z|}.
$$
三角不等式来自联合谱矩阵的半正定性，一致收敛的和可先取有限部分，再对任意谱投影取极限。特别地，若 $q\ne0,p_*$ 且 (4) 成立，在 $q$ 附近几乎处处有
$$
       \sqrt{f_F(p)}
        \le C\sum_z |e^{-\mathrm i p\cdot z}-e^{-\mathrm i q\cdot z}|
                         e^{-c|z|}
        \le C'|p-q| .                                                \tag{7}
$$

## 局部翻转检测每个普通频率

固定 $e=e_a$，用 $G(y)=y_0y_e$。在参考律下有
$$
       \lambda_0\big[(D\circ\tau_x)G\big]
          =c_0(\mathbf1_{\{x=0\}}+\mathbf1_{\{x=e\}}),\qquad c_0>0 .   \tag{8}
$$
除两端以外，由[局部 Ward 恒等式 (2)](bit-current.md#角流与翻转率)为零。对原点，保持其余点不变，单独转动原点角度，所得 $G$ 期望的一阶导数为 $-\lambda_0(DG)$，这是对 $\alpha_0$ 的条件密度作变量替换。又由符号在 $\pi/2,3\pi/2$ 的两个跳变及原点角的均匀性，
$$
       c_0=\lambda_0(DG)
         =\frac{2(1-\epsilon)^2}{\pi}\,
                \mathbb E_\nu[\operatorname{sgn}Y_e\mid\alpha_0=\pi/2].
$$
这里取由转动给出的连续条件均值版本。其正性可在自由盒中先把原点钉在 $\pi/2$。给定各分量的绝对值，$Y$ 符号在邻点 $e$ 的磁化至少是 $\tanh(\beta|Y_e|)$，其均值由单点有限能量严格离零。钉点后的读数传到极限只需将整份构形旋转至该钉值，投影为零的间断集概率为零。两个端点的原角流散度对 $G$ 的关联相反，由同时旋转两端不改变 $G$ 的期望。换成 $D\circ\tau_e$ 时再乘 $s(e)=-1$，得 (8)。

若 $M_D(q,\cdot)$ 在普通频率恒为零，(7) 和 (6) 给 $|f_{D,G}(p)|\le C|p-q|$ 于 $q$ 附近几乎处处。但 (8) 给出连续代表 $c_0(1+e^{\mathrm i p\cdot e})$，故 $1+e^{\mathrm i q\cdot e}=0$。对三个方向均成立会迫使 $q=p_*$，矛盾。这就证明了所有普通频率都有某份报告使 $M_D$ 非零。结合两个特殊频率的结论，取有限子覆盖即得 (3)。

## 从确定报告到任意 Gibbs 态

对 (3) 选出的每份报告，在 $z$ 周围强制这一份局部图案，再读原点的两种符号。确切地，令 $\psi_x=s(x)\phi_x$，定义
$$
       L_{z,\ell}=\sum_x \psi_x
               \Delta_0(D\circ\tau_{x-z})(y^\ell).
$$
这是将报告置为 $\tau_{-z}y^\ell$ 时 $\Delta_z U_\phi$ 的值。取 $\widehat\psi(q)=\sum_x e^{-\mathrm i q\cdot x}\psi_x$，由 Plancherel 和 (3)，
$$
       \sum_{z,\ell}|L_{z,\ell}|^2
          \ge c\int w(q)|\widehat\psi(q)|^2\frac{dq}{(2\pi)^3}
          =c E(\phi).                                                \tag{9}
$$

现在只用实际报告律 $\lambda$。记 $Q_B$ 为[二态条件概率 (2)](bit-dual.md#二态规格)。对固定半径 $R$ 令 $B=z+Q_R$，$a^\pm$ 为 $\tau_{-z}y^\ell$ 在该块上的图案，中心分别改成 $\pm$。置
$$
   H_{z,\ell}(y)=
     \frac{\mathbf1_{\{y_B=a^+\}}}{Q_B(a^+\mid y_{B^c})}
       -\frac{\mathbf1_{\{y_B=a^-\}}}{Q_B(a^-\mid y_{B^c})}.
$$
给定 $B$ 外数据时此读数均值为零。给定除 $z$ 外的全部数据时它也均值为零，因为两图案只差中心，单点概率比为两图案的条件概率比。对固定 $R$，这些读数上确界有统一界，且以 $z$ 为中心指数局部，所用常数可依赖 $R$。这是由 $Q_B$ 的正下界和后验比较得到的。相距很远的两份读数，先使第二份不读第一份的中心，利用上述条件均值为零，得
$$
         |\lambda(H_{z,\ell} H_{z',\ell'})|
                       \le C_R e^{-c|z-z'|}.
$$
因此 Gram 矩阵在 $\ell^2$ 上有界，取对偶得
$$
      \sum_{z,\ell} |\lambda(H_{z,\ell} U_\phi)|^2
                         \le C_R\operatorname{Var}_\lambda U_\phi .  \tag{10}
$$

最后，$\lambda(H_{z,\ell} U_\phi)$ 等于在 $B$ 内强制图案后的中心改变对外部数据取平均。它与 $L_{z,\ell}$ 的误差可按边控制。对从 $x$ 出发的一条正向边，若 $|x-z|_\infty\le R/2$，两份中心改变之差为 $O(e^{-cR})$，由 $J$ 的指数局部性。对更远的边，中心改变本身为 $O(e^{-c|x-z|})$。适当减小 $c$，合得
$$
 |\lambda(H_{z,\ell} U_\phi)-L_{z,\ell}|
    \le C e^{-cR}\sum_{x,a} e^{-c|x-z|}\,|\phi_x-\phi_{x+e_a}|.
$$
此处直接对 (2) 的边表示取差，避免产生 $\|\phi\|_2$。由卷积不等式，误差在 $z,\ell$ 上的二范数至多为 $C e^{-cR}\sqrt{E(\phi)}$，常数与 $R$ 无关。先选一个固定的 $R$ 使它至多为 (9) 所给二范数下界的一半，再用 (10) 即得 (1)。

本证明中反射正性只用于一份参考态的排零。确定报告在给定态中的整格概率可以为零，最后一步只用固定大小的块和严格正的条件概率。
