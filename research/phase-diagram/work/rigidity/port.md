# 两端整盒已给定时横向连接的相对响应

研究推导，待复核。沿用[真实横轴符号簇](cluster.md)的三维有序严格零场纯态 $\nu$、$Y\perp T$、$r_i=|Y_i|$、$W,U,C_{xy}$，逆温度在有序紧区间 $J$。$|x|,|y|,|x-y|\in[cR,CR]$。在 $x,y$ 各自周围选一个固定大小的格盒，端点不必在盒中心。记录每个盒内

* 垂直于 $Y$ 的所有实际自旋分量，这也给出每点 $r_i$，
* $Y$ 轴的全部盒内 FK 开边。

两盒的合并记录记为 $\mathcal A$，不读 $Y$ 符号和出盒边。记 $q(x)=x/|x|^3$。

## 结论

令 $0<t\le1/3$，$\nu^t$ 是纯态乘以 $(1+tU)/(1+t\nu U)$ 后的自旋律。联合开边律先取与之配套的 $d\mathbb P^t/d\mathbb P=(1+tW)/(1+t\nu U)$。它仅在中心星改变补开边核，以下另给完全不改核的式子。在 $\mathbb P(C_{xy}\mid\mathcal A)>0$ 的部分，几乎处处
$$
 \boxed{\quad
  \frac{\mathbb P^t(C_{xy}\mid\mathcal A)}
       {\mathbb P(C_{xy}\mid\mathcal A)}-1
     =-\frac{t}{1+t\nu U}\,
          \frac{\partial_\beta\log\rho}{4\pi}
          |x-y|\, q(x)\cdot q(y)+O(t R^{-3-\sigma}).
       \quad}                                                       \tag{1}
$$
误差对记录值一致，无需假定条件连接概率离开零。甚至可将 $\mathcal A$ 换成其任意子信息，包括先固定两端记录的任意联合事件。对仅给两份独立条件分解成立的公式，直接对一个联合事件重权一般不能推出相对响应仍相同。这里证明还控制条件分母。

在 $x=-l\mathbf e_1,y=l\mathbf e_1$ 时，(1) 主项为 $t\partial_\beta\log\rho/(2\pi(1+t\nu U)l^3)$。特别是 $\rho'<0$ 时，[远处局部序](order.md)给出两盒绝对值及内部开边的联合律严格上移，然而**给定每一份可通行的记录**，长连接的概率严格下降。下降的相对量不依赖两端的开放方式，且可保留全部垂直分量的记录。以下给出只在两盒之外重抽的单侧判据。

## 一盒的条件传递大小

只考虑一端。以 $B$ 表示盒，$o$ 为该端，$a$ 是其记录值，$\kappa(da)$ 为独立球面自旋先验配上同一补开边核的记录边缘。$D_o$ 是只用盒内开边从 $o$ 可达的点集。置
$$
      \tau(a)=\sum_{i\in D_o}\sum_{j\notin B:j\sim i} r_i .
$$
以下各恒等式可在相应先验几乎处处取版本。以记录 $a$ 的似然密度为一份局部测试 $F_a$，用 $F_a\sigma_o$ 表示再乘实际 $Y$ 符号的测试。具体地它们是将联合律按 $a$ 对 $\kappa$ 取密度后的局部插入，可先在 $B$ 作一次 Gibbs 更新。写
$$
        p_a(n)=\nu_n F_a,\qquad b_a(n)=\nu_n(F_a\sigma_o),
       \qquad k_a=\partial_Y b_a(T).
$$
$\partial_Y$ 取从 $T$ 朝 $Y$ 的单位大圆方向。存在只依赖盒及 $J,N$ 的正常数使
$$
 \boxed{\qquad
   c\le p_a(T)\le C,\quad b_a(T)=0,\quad
   \nabla_S b_a(T)=k_a Y,\qquad c\tau(a)\le k_a\le C\tau(a).
     \qquad}                                                       \tag{2}
$$
并且奇测试作一次 Gibbs 更新后，任意固定阶光滑范数至多为 $C_k\tau(a)$，偶测试的相应上界为 $C_k$。

先对外侧自旋固定。盒内原作用与开边核相乘后，$Y$ 符号只需在每个内部开簇上相同，闭边不再带符号。确实一闭边的合并因子为 $e^{-\beta r_i r_j}$，一开边为 $2\sinh(\beta r_i r_j)$ 乘同号指标。在先验 $\kappa$ 所来自的联合律里，未乘原作用，给定开闭记录后的这些簇号概率仍夹在两个正常数倍的均匀概率之间，常数只用盒的边数及 $J$。这是因为同号闭边还有因子 $e^{-2\beta r_i r_j}$，异号闭边因子为一，各开边给定同号后的系数与簇号无关。故上述合并后可用对所有簇号的独立公平平均，另乘一个夹在正常数之间的记录因子。

每个簇 $D$ 接到外部的 $Y$ 作用为簇号乘
$$
                L_D=\beta\sum_{i\in D}\sum_{j\notin B:j\sim i}r_iY_j .
$$
偶测试在各簇给 $\cosh L_D$，奇测试在 $D_o$ 改为 $\sinh L_{D_o}$。其余垂直分量的作用和 Gibbs 分母都在固定常数之间且各阶外点导数有界。于是得到光滑上界及 $p_a(T)$ 的比较。关于 $Y$ 反射的奇性给出 (2) 中 $b_a(T)$ 的值及梯度方向。

说明 $k_a$ 的下界。在磁化方向 $n_\theta=T\cos\theta+Y\sin\theta$、$0<\theta<\pi/2$ 的正场周期逼近上，先记录 $a$，再固定盒外垂直分量。余下是所有盒外 $Y$ 符号及各内部簇号的铁磁 Ising，场皆非负。对任一 $i\in D_o,j\notin B,j\sim i$，簇号均值至少为
$$
            \tanh(\beta r_i r_j) m_j^{\rm out}
                              \ge c r_i r_j m_j^{\rm out},
$$
其中 $m_j^{\rm out}$ 为只用盒外图、同一外表的 $Y$ 号均值。可先将该簇号只用这一枚边接到盒外并将其场置零，再用 Griffiths 增边增场。给定 $a$ 后外部垂直分量律与删盒图的相应边缘有一致的上下密度比，仍由有限作用得到。$r_j m_j^{\rm out}\ge0$，它在删盒图的均值正是盒外点 $Y_j$ 的均值，等于该处沿 $n_\theta$ 的磁化乘 $\sin\theta$。沿原正场撤场极限，后一个磁化有一致正下界，用[删盒后外点磁化](order.md#一条场路走遍固定盒)。以上各边的下界相加，只损失固定边数。故 $b_a(n_\theta)\ge c\sin\theta\,\tau(a)$。取可数角度趋零，用一次局部更新后的光滑性得到 (2)。此处先用正场再取定向极限，未给任意非平稳环境假设正磁化。

## 两个密度的比较

用 $a,b$ 记两端的记录值，分母为两份参考记录律的直积。未改权时记
$$
    Q(a,b)=\nu(F_{a,x} F_{b,y}),\qquad
    P(a,b)=\nu((F_a\sigma_o)_x(F_b\sigma_o)_y).
$$
它们分别是记录的密度及带 $C_{xy}$ 的记录密度。第二点用给定整张 $r$ 及开边后的簇号，按[横轴唯一性和自由 FK 极限](cluster.md#得分和桥的联合读取)，两号均值是连接指标。普通两点式和 (2) 给出
$$
  c\le Q(a,b)\le C,\qquad
  P(a,b)=\frac{k_a k_b}{4\pi\rho |x-y|}
         +O(\tau(a)\tau(b) R^{-1-\sigma}).
                                                                    \tag{3}
$$
第一式也可直接按两盒同时 Gibbs 更新。第二式用[一次项和余项](probe.md#两窗只留各自的一次项)及[零场横向二点](harmonic.md#零场四阶的幂余量)，如[普通二点 (5)](cluster.md#归一化不损失小半径)。若 $\tau(a)\tau(b)=0$，没有一条可出两盒的连接，$P=0$。否则大尺度上 (3) 正且与 $\tau(a)\tau(b)/R$ 可比。

令 $Q^t,P^t$ 为配套联合律的相应密度。因 $W$ 不读簇号，给定全部垂直分量及开边后的簇号律不变。又 $W\ge-3$ 且给定自旋后 $W$ 的均值为 $U$，这是[局部得分](cluster.md#得分和桥的联合读取)的定义。于是两份密度都可用相应的零号、两号插入和自旋改权 $1+tU$ 计算。得到
$$
 \begin{aligned}
      Q^t-Q &= O(t R^{-4}),\\
      P^t-P &= -\frac{t}{1+t\nu U}
               \frac{k_a k_b\rho'}{16\pi^2\rho^2}
                    q(x)\cdot q(y)+O(t\tau(a)\tau(b)R^{-4-\sigma}).
 \end{aligned}                                                       \tag{4}
$$
确实第一式用[单窗及双窗 (2)](probe.md#结论)，$p_a,p_b$ 仅需统一的两阶方向导数界。第二式用同处的中心化双窗，奇插入有 (2) 所给光滑因子。两端窗口不读中心星的开边。对 (4) 各式除以对应的 (3)，再取比得到 (1)。两份相对主项均与记录无关，因而在任何子信息下分别积分后再取比给同一结果。

## 保留原开边核与单侧条件

若改自旋律以后，连中心星也照原核补开边，将其联合律记作 $\mathbb P^{t,0}$。设 $A_{0j}$ 是 $0,j$ 位于不同簇而 $x,y$ 各与其中不同一个相连的事件。对 $\mathcal A$ 或其任一子信息 $\mathcal B$ 有
$$
 \boxed{\quad
 \mathbb P^t(C_{xy}\mid\mathcal B)-\mathbb P^{t,0}(C_{xy}\mid\mathcal B)
   =\frac{t}{2(1+t\mathbb E[U\mid\mathcal B])}
         \mathbb E\!\left[\sum_{j\sim0} r_0r_j\mathbf1_{A_{0j}}
                                 \,\middle|\,\mathcal B\right]\ge0 .
     \quad}                                                         \tag{5}
$$
确实在原联合律上，相同分母下前一项对应 $\mathbb E[(1+tU)\sigma_x\sigma_y\mid\mathcal B]$，后一项对应 $\mathbb E[(1+tU)\mathbf1_{C_{xy}}\mid\mathcal B]$。给定整张垂直表及全部开边，四号矩比 $\mathbf1_{C_{0j}}\mathbf1_{C_{xy}}$ 正好多两簇事件。故在 $\rho'<0$、$x=-y$ 的情形，即使用完全相同的原开边核，条件长连接也至少按 (1) 的相对量下降。

仍取 $x=-l\mathbf e_1,y=l\mathbf e_1$。令 $\mathcal R$ 读整张垂直分量表及两端盒内开边，$V=\mathbb E(W\mid\mathcal R)$。则
$$
  \boxed{\qquad
       \mathbb E(V\mid C_{xy},\mathcal B)-\mathbb E(V\mid\mathcal B)
               \le \frac{\partial_\beta\log\rho}{2\pi l^3}
                                         +O(l^{-3-\sigma}).
           \qquad}                                                  \tag{6}
$$
给定 $\mathcal R$ 后，中心星的开边与连接指标在条件 FK 图上仍非负相关。实际上固定图上将已读开边收缩、闭边删去就有格条件，在无限图用自由极限及有限记录的条件化即可。故
$$
   \mathbb E(W\mid C_{xy},\mathcal B)-\mathbb E(W\mid\mathcal B)
       \ge \mathbb E(V\mid C_{xy},\mathcal B)-\mathbb E(V\mid\mathcal B).
$$
左边用 (1) 在 $t\downarrow0$ 的差商即得 (6)，误差对 $t$ 一致。特别若有序分支有有限退序右端，可任取两盒及任何逐距离选择、有正条件连接概率的端口事件。按[积分检验 (3)](cluster.md#桥条件下的局部得分)，用这些事件条件下 $\mathbb E(V\mid\mathcal B)-\mathbb E(V\mid C_{xy},\mathcal B)$ 的正部代替原来的负项，仍要求归一化积分发散，逐温度选择时只需可测。尚未证明有一组端口使其有界。

## 另一端作任意完整钉点

在第一盒取[局部序](order.md#结论)中的任一种递增读数 $H$，包含纵轴版本和投影长度版本。第二盒可改读全部自旋及独立局部开边辅助变量，取其非负有界测试 $G$，$\nu G_y>0$。两盒仍宏观分离。则有
$$
 \boxed{\qquad
     \frac{\nu^t(H_xG_y)}{\nu^t G_y}-\frac{\nu(H_xG_y)}{\nu G_y}
       =-\frac{t\rho'}{32\pi^2\rho^2(1+t\nu U)|x|^4}\,
                     \Delta_S u_H(T)+O(t |H|_* R^{-4-\sigma}).
         \qquad}                                                    \tag{7}
$$
第二盒的测试不限单调性，误差对它一致。故在 (1) 的远窗顺序下，即使把另一处任意固定盒的全部实际自旋逐个钉住，第一盒的严格随机序方向仍然不变。对零测钉点用单次更新的连续版本。

先减掉 $H$ 的参考均值，并将 $G$ 归一到先验一阶范数一，开边核按给定自旋后的均值积分。于是 $\nu G_y$ 在两个正常数之间。由[纯态单窗、双窗](probe.md#结论)及 $\nabla_S u_H(T)=0$，
$$
      \nu([U] H_xG_y)
        =\nu G_y\, \nu([U] H_x)
                 +\nu H_x\,\nu([U]G_y)
                   +O(|H|_* R^{-4-\sigma}),\qquad [U]=U-\nu U .
$$
又 $\nu(H_xG_y)-\nu H_x\,\nu G_y=O(|H|_* R^{-1})$，只需[两点的一次项分解](probe.md#两窗只留各自的一次项)和高阶小窗平均。把分式差的分母写为 $\nu G_y[(1+t\nu U)\nu G_y+t\nu([U]G_y)]$，即得 (7)。该式对任意单一实际钉点同样成立，因为更新后先验点质量的光滑范数仍有统一界。两端都给定局部记录时的条件长连接则由 (1)、(5) 控制。
