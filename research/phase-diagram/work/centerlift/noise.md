# 三张平面只需一张平面高频的附加信息

**研究推导，待复核。** 用[只给定第一层模长的转移](../oneaxis/reduce.md)，把三平面判据归到一个单层观测。每次只观察一张平面在各块内扣除均值后的自旋，不同时观察两张。相对于普通高斯噪声的每点输出熵，在不带模长资料时有 $t^{3/2}$ 上界。带资料时只需稍弱的幂，譬如 $t^{1.495}$。下面的充分条件只要求额外互信息，或普通律下给定同一份资料的两份单层高频之间的增压。后者不同于[两份相位差的比较 (5)](../oneaxis/envelope.md#同模长双副本)，这里允许幂小于 $3/2$。

## 记录和块

三维最近邻零场单位球面模型，$N\ge5$，$m_*(\beta)=0$。用[原格二次读数 (1)](../oneaxis/reduce.md#所需的估计)的普通律 $\mu$，包含单时刻的辅助高斯变量，观察时刻参数记 $s\in(0,1]$。取第一层的模长记录 $R=x_A$，两张正交平面的原格复坐标记 $A,B$，均未除以模长。给定 $R$，$A,B$ 在 $\mu$ 下独立。记原格体积为 $V$。上极限均取该文的周期顺序，$s$ 可随图变化。给定另一概率 $\nu$，要求
$$
                   \limsup V^{-1}D(\nu\Vert\mu)\le d,\qquad 0<d<1.
$$

对 $0<t\ll1$，令 $\ell=\lfloor c_0 t^{-1/2}\rfloor$，$c_0>0$ 充分小且固定。各方向把周期分成长在 $\ell$ 到 $2\ell$ 的区间，直积得到长方块。$P$ 是取各块内均值的正交投影，$H=I-P$。可以再平移各轴的分割，使每对相邻点至少在一种分割中落在同块。每个方向用原分割和移一步的分割，共至多八种，$\ell\ge2$ 即可。以下估计分别用于这几种分割。取 $X=A$ 或 $B$，读
$$
        S=H X,\qquad Y_u=\sqrt u\,S+Z ,
$$
$Z$ 是独立标准实高斯，复坐标按两根实轴处理，各实轴方差一。用 $\mathbb E_\nu$ 也包含噪声。

取
$$
        \frac16<a<\frac{124}{642},\qquad e=\frac52a-3a^2 .
$$
若对某个 $0<\beta_0\le1/2$ 和 $0<\gamma<2/3$，在 $t=d^\gamma$ 时有
$$
   \limsup V^{-1} I_\nu(R;Y_{4t})\le C t^{1+\beta_0}                 \tag{1}
$$
对上述所有 $\nu$ 及两层选择、各分割一致成立，则
$$
 \boxed{\quad
    \limsup V^{-1}\mathbb E_\nu
       \sum_{i=j\ {\rm 或}\ i\sim j}
          |\mathbb E_\nu[A_i\overline B_j\mid R]|^2
        \le C\left(d^{3a\gamma}+d^{1-\gamma}
                                +d^{(e+7\gamma\beta_0)/8}\right).
       \quad}                                                       \tag{2}
$$
邻边包括两个方向。特别 $a=0.193,\ \gamma=0.665,\ \beta_0=0.495$ 时，右边三项的幂都严格大于 $1/3$。由[最优场的指数传递](../oneaxis/envelope.md#指数的双向传递)和[第一层转移 (2)、(3)](../oneaxis/reduce.md#所需的估计)，对 $N=6,7$，(1) 在这些参数下足以得到普通自由盒的固定中心全列收敛。一般地只要 $\beta_0>(8-3e)/14$，就可选 $\gamma$ 略小于 $2/3$，使 (2) 三项越过 $1/3$。当 $a$ 逼近上端时，这个 $\beta_0$ 门槛趋近 $0.49194$。

## 无附加记录的估计和同一记录的两份样本

以 $G$ 为标准高斯概率。**不用 (1)** 就有
$$
        \limsup V^{-1}D(\nu_{Y_{4t}}\Vert G)\le C(d+t^{3/2}).       \tag{3}
$$
给定 $R$ 从 $\mu$ 独立取两次 $X,X'$，设
$$
    L_H(v)=V^{-1}\log\mathbb E_{\mu_R}
              \mathbb E_{\mu(\cdot\mid R)^{\otimes2}}
                   \exp(v\, (H X,H X')),
$$
内积为实欧氏内积。则 (1) 可由下列普通律估计推出，
$$
                         \limsup L_H(4t)\le C t^{1+\beta_0}.        \tag{4}
$$
这是因为在输出与 $R$ 的联合空间令 $l$ 为 $\mu_{R,Y_{4t}}$ 相对于 $\mu_R\otimes G$ 的密度，熵变分给
$$
 \begin{aligned}
     D(\nu_{R,Y_{4t}}\Vert\mu_R\otimes G)
        &\le 2D(\nu_{R,Y_{4t}}\Vert\mu_{R,Y_{4t}})
                            +\log\int l^2\,d(\mu_R\otimes G)\\
        &\le 2D(\nu\Vert\mu)+ V L_H(4t).
 \end{aligned}
$$
高斯积分直接产生末项。左边至少为 (1) 中的互信息，且 $d=o(t^{3/2})$。不带 $R$ 时，同样计算只需两份完全独立的 $X$，下面证明此时的 $t^{3/2}$。

令 $L$ 为原周期格的正拉普拉斯，常数方向的逆取零。由[单轴的零和源界](../center/probe.md#球面单点幂)或普通红外高斯支配，
$$
     \log\mu\exp(b,H X)\le C (b,H L^{-1}H b) .
$$
两根实轴上重复同一个算子，亦可先用 Cauchy 分开。记 $K=H L^{-1}H$。对每块的普通 Poincaré 不等式给 $\|H g\|^2\le C\ell^2(g,Lg)$，故 $\|K\|\le C\ell^2$。又
$$
                     \operatorname{Tr} K^2\le C V\ell .
$$
确实正交压缩的降序特征值逐个不超过压缩前，故可将 $L^{-1}$ 的特征值各自截在 $C\ell^2$ 再作平方求和。三边长都至少 $\ell$ 后，对格频模长至多 $\ell^{-1}$ 的点数用 $CV/\ell^3$，其余按模长作二进壳和即得。

对独立的第二份样本先作一次零和源界，有
$$
      \mathbb E e^{v(HX,HX')}\le
                     \mathbb E e^{C v^2(HX,K H X)} .
$$
再引入标准实高斯向量，把右侧二次指数改写为线性源的平均，重用零和源界，得到对数上界 $C'v^2\operatorname{Tr} K^2$。这里用 $C''|v|\|K\|\le1/2$，在 $v=4t$ 时由 $c_0$ 的选择保证。故 (3) 成立。此段使用的是原自旋边缘，两份给定相同记录时没有引用逐记录的红外界。

由 (1)、(3) 及链式法则，$D(\nu_{R,Y_{4t}}\Vert\nu_R\otimes G)$ 除以体积的上极限至多 $C t^{1+\beta_0}$。按[高斯预测的密度比公式](../oneaxis/observe.md#固定图)，这份熵为
$$
       \frac12\int_0^{4t}\mathbb E_\nu
                         \|\mathbb E_\nu[S\mid R,Y_u]\|^2\,du .
$$
被积函数不减，因为可以从精度高的输出加独立噪声得到低精度输出。故
$$
   \limsup V^{-1}\sup_{0\le u\le2t}\mathbb E_\nu
                       \|\mathbb E_\nu[S\mid R,Y_u]\|^2
                           \le C t^{\beta_0}.                       \tag{5}
$$

## 未观察的一层有十六阶矩

设 $X=A$ 时 $D=B$，$X=B$ 时 $D=A$，$D$ 在本节只表示另一层复坐标。对上述任意 $u$，**不用 (1)**，
$$
     \limsup V^{-1}\mathbb E_\nu
                  \sum_i |\mathbb E_\nu[D_i\mid R,Y_u]|^{16}
                       \le C d^e .                                 \tag{6}
$$
上界也对逐图选择的精度成立。关键在于另一层的基准律在给定 $R$ 后再读 $Y_u$ 仍然不变。现可给定更多记录，读出[单时刻角图](../oneaxis/branch.md#给定记录的两层角图)的两层全部模长和两层外坐标，再读取 $Y_u$。记这份扩充记录为 $W$。给定 $W$ 后在普通律里，未观察层仍是一张零场铁磁圆周图，因为 $Y_u$ 只用另一张图。由条件 Jensen，只须在 $W$ 下证明 (6)。

记 $m_i=\mathbb E_\nu[D_i\mid W]$、$b_i=|m_i|^{15}$。在 $W$ 的 $\nu$ 边缘上，把普通条件律乘
$\exp(v\sum_i b_i\Re D_i)$ 归一，记所得律为 $\sigma$，$q_i=\mathbb E_\sigma[\Re D_i\mid W]$。这是各点带非负同向场的圆周图。记 $\rho_i=|D_i|$，由[整数荷弦矩下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，
$$
       q_i^{16}\le \rho_i^{16}\mathbb E_\sigma[\cos(4\arg D_i)\mid W]
                   \le \mathbb E_\sigma[\Re D_i^4\mid W] .
$$
由[四次谐波体增压](../response/entropy.md#四次谐波及定心参数)和熵变分，若 $\sigma$ 的熵密度上极限为 $d'$，则
$\limsup V^{-1}\mathbb E_\sigma\sum_i q_i^{16}\le C(d')^e$。这是因为忘掉高斯变量和观察后，普通原格边缘仍是零场自旋。

剩下的计算与[辅助角图选择系数](../oneaxis/free.md#用辅助角图选择系数)相同。取 $v=d^{1-e}$，用相位对准 $m_i$ 的测试，按 Fourier 系数非负性去掉所有相移，得到
$$
    P\le d/v+J,\qquad d'\le d+vJ,\qquad
    J\le (15P+Q)/16 ,
$$
其中 $P,Q,J$ 分别为 $|m_i|^{16},q_i^{16},b_i q_i$ 在 $W$ 上平均、再按点平均的上极限。第一式用条件熵，第二式用保留的记录边缘熵加上辅助角图条件熵，第三式用 Young。于是 $P\le16d^e+Q$，$d'\le C(d+v Q)$，代入 $Q\le C(d')^e$ 给 $Q\le C d^e$，从而 (6) 成立。

## 只观察一个高频表

取 $D^*=D$ 或 $P D$，亦可对结果作共轭。令
$$
   c_{ij}=\mathbb E_\nu[S_i D_j^*\mid R].
$$
本节允许取给定的有界重数配对表 $\mathcal E$，各位置作为第一或第二指标的出现次数都一致有界。由 (5)、(6) 有
$$
    \limsup V^{-1}\mathbb E_\nu\sum_{(i,j)\in\mathcal E}|c_{ij}|^2
               \le C(d/t+d^{e/8}t^{7\beta_0/8}).                   \tag{7}
$$
同样允许第一因子取共轭。

确实，给定 $R$，在普通律下 $S$ 与整份 $D$ 相互独立。故在真实律中 $I_\nu(D;S\mid R)\le D(\nu\Vert\mu)$。对于精度 $u$，用真正的预测
$$
       m=\mathbb E_\nu[S\mid R,Y_u],\qquad
       \widetilde m=\mathbb E_\nu[S\mid R,Y_u,D].
$$
再用高斯密度比或互信息微分，
$$
    \frac12\int_t^{2t} \mathbb E_\nu\|\widetilde m-m\|^2\,du
        \le I_\nu(D;Y_{2t}\mid R)\le D(\nu\Vert\mu).
$$
这是[两层高斯实验](../oneaxis/observe.md#固定图)中把第二层直接全读的单次微分。选该区间内一个精度使预测差平方和至多 $2D(\nu\Vert\mu)/t$。于是
$$
  c_{ij}=\mathbb E_\nu[(\widetilde m_i-m_i)D_j^*\mid R]
           +\mathbb E_\nu[m_i\mathbb E_\nu[D_j^*\mid R,Y_u]\mid R].
$$
第一项用 $|D_j^*|\le1$ 及 Jensen。第二项先用 Jensen，再对平方后的两个因子用 $8/7,8$ 次 Hölder。$|m_i|\le2$，故 $16/7$ 次矩由二次矩控制。$P$ 做块平均，不增十六次幂和。代入 (5)、(6)，使用有界重数即得 (7)。这里不需要假设真实律中两层独立。

## 恢复同点和近邻

令 $p_i=\mathbb E_\nu[A_i\overline B_i\mid R]$。因 $H=I-P$，逐点有
$$
   A_i\overline B_i
    =(HA)_i\overline B_i +(PA)_i\overline{(HB)_i}
                                +(PA)_i\overline{(PB)_i}.
$$
给定 $R$ 后前两项由 (7) 控制，最后一项本来在每块上是常量。因此 $(I-P)p$ 的平方均值由 (7) 控制。

剩下的低频表只须估计 $P p$，无需直接估计两个块磁化的乘积。令 $U_i=A_i\overline B_i$，有
$$
       \mathbb E_\nu\|P p\|^2\le\mathbb E_\nu\|P U\|^2 .
$$
实部与虚部都是两轴乘积的有限线性组合，转动后用[居中二次谐波](../centerstep/repeat.md#四次谐波)的体增压。按[低秩投影 (2)](../response/entropy.md#任意低秩投影)，右侧除以体积的上极限至多为 $C(d+C\ell^{-3})^{2a}\le C' d^{3a\gamma}$。这里棋盘以各点单点读数作，没有使投影依赖记录。

对相邻 $i,j$，选择使它们同块的一种分割。于是
$$
     A_i\overline B_j-A_i\overline B_i
           = A_i\big(\overline{(HB)_j}-\overline{(HB)_i}\big).
$$
有限个分割各用一次 (7) 即可。以上证明了 (2)。

尚未取得 (1) 或 (4)。特别地，(3) 的指数余量只在两份普通自旋相互独立时已经证明。即便高频投影固定，在相同模长记录下也不能直接把两份线性源的高斯支配连用。
