# 以独立 Poisson 点对补齐同一真空的双标圈

**研究推导，待复核。** 在[单圈末尺度矩](mass.md)的三维最近邻临界自由 XY，先取任意有限自由子图及任意边强削弱。给定非负的有序点对表 $h_{xy}$，支于 $F\times F$，$\|h\|_\infty\le1$。无须对称，可以含对角。用 $m=m_s$，$s=\lceil|F|^{1/3}\rceil$，初始平方半径表为 $q$。记
$$
  w_\gamma=\sum_{x,y} h_{xy} T_x^\gamma T_y^\gamma,\qquad
  M_q=\mathbb E^\circ_q\sum_\gamma w_\gamma
                 =\tfrac12\sum_{x,y} h_{xy}K_q(x,y).
$$
取 $\tau\ge0$，$\lambda=\tau/m^2$。同时考虑以下两份带标记的表。

* 参考表 $\mathcal P$ 是各点对独立的 Poisson 计数，均值 $\lambda h_{xy}K_q(x,y)/2$。
* 在同一真空中，先按 $\prod_\gamma(1+\lambda w_\gamma)$ 改权并归一。给定改权后的真空，每枚圈独立以概率 $\lambda w_\gamma/(1+\lambda w_\gamma)$ 取一对标记 $(x,y)$，条件位置权为 $h_{xy}T_x^\gamma T_y^\gamma$。$w_\gamma=0$ 的圈直接跳过。合成的计数表记为 $\mathcal A$。

有仅依赖于模型的 $C$，可耦合两份计数表使
$$
 \boxed{\qquad
        \mathcal A\le\mathcal P\ \text{逐点对},\qquad
        \mathbb E\sum_{x,y}(\mathcal P-\mathcal A)_{xy}
                              \le C\tau^2 e^{C\tau^2}.
        \qquad}                                                     \tag{1}
$$
当 $F=Q_R$、$h$ 全一，图穷竭到原全格时，参考表的平均总数与 $\tau/u_R^2$ 同阶，$u_R=V_R/\sqrt{Y_R}$。因而[白噪声列](white.md)上可在总数趋于无穷时只补入期望有界个点对。先行改权本身的正反两个相对熵有 $C\tau^2$ 上界。

## 配分、似然及一个复参数

记 $S=\sum_\gamma w_\gamma$，$P_\lambda=\prod_\gamma(1+\lambda w_\gamma)$，$Z_\lambda=\mathbb E^\circ_q P_\lambda$，$\rho_\lambda=P_\lambda/Z_\lambda$。由[不同圈的费用](mass.md#不同圈的费用)，
$$
           \operatorname{Var}_q S\le\mathbb E^\circ_q\sum_\gamma w_\gamma^2
                              \le C m^4 .
$$
对第一式只须注意 $w_\gamma$ 的不同圈乘积，先读一圈后 $M$ 由 Ginibre 只减。故对实非负 $\tau$，
$$
    -C\tau^2\le \log Z_\lambda-\lambda M_q\le0,\qquad
             \mathbb E^\circ_q\rho_\lambda^2\le e^{C\tau^2}.          \tag{2}
$$
下界用 Jensen 及 $\log(1+t)\ge t-t^2/2$。上界将 $P_\lambda$ 和 $P_\lambda^2$ 按圈展开，分别使用线性项或线性与二次项。前者至多 $e^{\lambda M_q}$，后者至多 $e^{2\lambda M_q+C\lambda^2 m^4}$。于是两个方向的相对熵分别由 $\log\mathbb E^\circ_q \rho_\lambda^2$ 和 $\log Z_\lambda-\mathbb E^\circ_q\log P_\lambda$ 控制。

同一计算在 $\Re\lambda\ge0$、任意固定 $p\ge1$ 给
$$
     \mathbb E^\circ_q\left|e^{-\lambda M_q}P_\lambda\right|^p
                \le \exp\!\left(C_p\sum_{j=2}^{2\lceil p\rceil}
                                     |\lambda m^2|^j\right).
                                                                    \tag{3}
$$
先对偶整数次展开 $(1+2\Re\lambda\,w+|\lambda|^2w^2)^l$，一次项正好被指数抵消，高次项在每个余表上用 (1) 的[单圈矩](mass.md)。其它阶用更大的偶整数阶。特别这些扣除线性项的配分在开右半平面构成解析正规族。

## 点对计数的单调密度

固定一张计数表 $\eta$，把其中的 $n$ 个点对写成带标号的 $(x_j,y_j)$。对于 $K_q(x_j,y_j)>0$ 的表，其密度为
$$
       \frac{d\mathcal L(\mathcal A)}
            {d\mathcal L(\mathcal P)}(\eta)
       =\frac{e^{\lambda M_q}}{Z_\lambda}
        \frac{\displaystyle\mathbb E^\circ_q
              \sum_{\gamma_1,\ldots,\gamma_n\ \text{互异}}
                      \prod_j T_{x_j}^{\gamma_j}T_{y_j}^{\gamma_j}}
             {\displaystyle\prod_j(K_q(x_j,y_j)/2)} .
                                                                    \tag{4}
$$
确实真实标记律的逐圈概率分母已由改权抵消。重复点对的阶乘在两侧相同。零均值的点对两表均为零，可直接略去。

在 (4) 多加一个点对，先按原有标签读圈，余表对新点对的两时间矩至多为原图的 $K_q/2$。因此密度对每个计数都不增，且不超过 $e^{C\tau^2}$。依固定顺序给出此前的计数，下一计数对对应 Poisson 律的条件密度仍不增，因为参考律各项独立。逐项用独立均匀变量作分位数耦合，就有 (1) 的比较方向。

## 只计指定的一批点对

取点对集合 $I$，记 $w_\gamma^I,S^I,M_q^I$ 为只保留这些点对的量，设 $A_I^2=\mathbb E^\circ_q\sum_\gamma(w_\gamma^I)^2$。则
$$
 \begin{aligned}
 \mathbb E(\mathcal P-\mathcal A)(I)
      &=\lambda\,\mathbb E^\circ_q[(1-\rho_\lambda)(S^I-M_q^I)]\\
      &\quad+\lambda^2\mathbb E^\circ_q
        \left[\rho_\lambda\sum_\gamma
                 \frac{w_\gamma^I w_\gamma}{1+\lambda w_\gamma}\right]\\
      &\le C\tau^2 e^{C\tau^2} A_I/m^2 .
 \end{aligned}                                                     \tag{5}
$$
第一行用 $\operatorname{Var} S^I\le A_I^2$ 和 (2) 的 $\|\rho_\lambda-1\|_2$ 界。第二行选定所求和的一枚圈，分母消去其改权。余表的配分不超过 $e^{\lambda M_q}$，故除回 $Z_\lambda$ 至多付 $e^{C\tau^2}$。再在单圈积分中对两因子用 Cauchy 即得。取全部点对给 (1)。

若 $F=Q_R$，$1\le r\le R$，取 $I_r=\{(x,y):|x-y|_\infty\le r\}$，则
$$
        \boxed{\qquad
        \mathbb E(\mathcal P-\mathcal A)(I_r)
                          \le C\tau^2 e^{C\tau^2}\sqrt{r/R}.
       \qquad}                                                     \tag{6}
$$
为证，把 $Q_R$ 分成边长 $r$ 的格盒，记 $\ell_{\gamma,j}$ 为第 $j$ 盒中该圈的时间。由相邻盒的有界重数，
$$
       w_\gamma^{I_r}\le C\ell_\gamma \max_j\ell_{\gamma,j}.
$$

所以由单圈四阶界及 $m_r/m_R\lesssim(r/R)^{5/4}$，
$$
       A_{I_r}^2\lesssim
         \left(\mathbb E^\circ_q\sum_\gamma \ell_\gamma^4\right)^{1/2}
         \left(\sum_j\mathbb E^\circ_q\sum_\gamma
                                      \ell_{\gamma,j}^4\right)^{1/2}
                    \lesssim m_R^4 r/R .
$$
这里 $m_s\asymp m_R$。代入 (5) 即得。

## 先抽任意指定的普通桥

若先给定一批普通桥及其时间，在它们的余表 $q'$ 上依同一规则取 $\mathcal A$，参考表仍用原始 $q$。上面结果对 $q'$ 逐点适用；另用一份独立 Poisson 表补足 $K_q-K_{q'}$ 的差。这样原参考表的条件律和普通桥无关。在 (5) 的上界上只多
$$
                    \lambda(M_q^I-M_{q'}^I).
$$
若用 $Q_R$，在原图用[白噪声估计 (4)](white.md#给定整批普通桥以后)的归一普通桥测度对初始磁端作平均，此项在全部点对上至多 $C_n\tau$，其中 $n$ 是固定的磁腿数。这里的测度只除以 $(R^3\sqrt{a_R})^n$；可以按任意已有的配偶和桥上记录筛选。相应的 $I_r$ 项还能改为
$$
                C_n\tau(r/R)^{1/2}.
$$

确实在[正反号平均 (3)](white.md#给定整批普通桥以后)中给两枚二荷腿加上近对限制。落在开桥上的情形必两枚都落在开桥上。以 $\ell,\ell_j$ 表所有开桥的合计时间及其盒内时间。对给定的配偶和时间，全部这样的位置和受 $C_n \ell\max_j\ell_j$ 控制。由[普通开桥的集合矩](../../large-charge/finitebridge.md#任意集合)按原文 (2) 对两端求和，$\|\ell\|_4\lesssim_n m_R$，$\|\max_j\ell_j\|_4\lesssim_n (R/r)^{3/4}m_r$。故所求积分先付 $C_n m_R^2(r/R)^{1/2}$，乘 $\lambda$ 即得。

## 近对可直接用原真空

再取一份计数表 $\mathcal B$，完全不做先前的改权，直接在原真空中按相同的逐圈概率独立标记。则
$$
      \boxed{\quad
       d_{\mathrm{TV}}\big(\mathcal B|_{I_r},\mathcal P|_{I_r}\big)
                      \le C(\tau+\tau^2)e^{C\tau^2}\sqrt{r/R}.
           \quad}                                                   \tag{7}
$$
确实先在原真空只允许 $I_r$ 内的标记。每枚圈中，取这种标记的概率从 $\lambda w_\gamma^{I_r}/(1+\lambda w_\gamma)$ 改为 $\lambda w_\gamma^{I_r}/(1+\lambda w_\gamma^{I_r})$。条件点对律不变，按原真空积分后，漏配至多为
$\lambda^2\mathbb E^\circ_q\sum_\gamma w_\gamma^{I_r}w_\gamma\lesssim\tau^2\sqrt{r/R}$。随后按近对的 $P_\lambda$ 改权，(2) 的对数损失可以直接用 $C\lambda^2 A_{I_r}^2$，故全变差至多 $C\tau\sqrt{r/R}$。最后使用 (6)。

在改权实验 $\mathcal A$ 中还可把 $I_r^c$ 的实际计数一同保留，参考的近对表可取与它独立。只须在 (4) 的分位数耦合中先读 $I_r^c$ 的全部计数，再读近对。期望漏配数仍为 (6)。对 (7) 没有要求这种额外独立性。

还有一个不需逐圈分母的版本。在原真空中按每单位实际时间放率 $\sqrt{2\lambda}$ 的独立 Poisson 标记，限在 $Q_R$。每一同圈无序标记对取公平随机次序，按 $h_{xy}$ 独立接受，计数表记为 $\mathcal C$。则
$$
 d_{\mathrm{TV}}\big(\mathcal C|_{I_r},\mathcal P|_{I_r}\big)
       \le C(\tau+\tau^{3/2}+\tau^2)e^{C\tau^2}(r/R)^{1/4}.
                                                                    \tag{8}
$$
只用恰两标记的圈时，每圈给近对的概率为
$\lambda w_\gamma^{I_r}e^{-\sqrt{2\lambda}\ell_\gamma}$，条件位置律不变。全表近对的均值为 $\lambda M_q^{I_r}$。所以删去多余标记，再把两标记概率改成 $\lambda w_\gamma^{I_r}/(1+\lambda w_\gamma^{I_r})$，总误差至多为
$$
   C\lambda^{3/2}\mathbb E^\circ_q\sum_\gamma
                   w_\gamma^{I_r}\ell_\gamma + C\lambda^2 A_{I_r}^2 .
$$
第一项中，由单圈三阶界，
$$
    \mathbb E^\circ_q\sum_\gamma w_\gamma^{I_r}\ell_\gamma
        \le C (s_3(F))^{2/3}\Big(\sum_j s_3(F_j)\Big)^{1/3}
                    \le C m_R^3(r/R)^{1/4},
$$
$F_j$ 是上面的格盒。接上 (7) 的近对改权及补齐即证 (8)。
