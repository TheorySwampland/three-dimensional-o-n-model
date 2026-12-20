# 成对源的平方和与单点次数阶乘

在[实参数空间尾](sparse.md)中把源的总强度条件改成平方和条件，保留同一距离幂次。沿用该文的 $C,L,B_0,G,K$ 等记号，仍有 $r<\kappa$。允许在任意多条横键上加成对源
$$
           D_S=\sum_{e\in S} t_e W_e,\qquad
           w_2=\left(\sum_{e\in S}|t_e|^2\right)^{1/2}.
$$
本页证明以下结论，推导待复核。

* [空间尾 (1)](sparse.md#记号与结论)及[两组源 (11)](sparse.md#两组源的相互作用)只须控制 $w_2$。特别，任意两个相距 $R$ 的成对源剖面，各自的平方和有共同上界时，混合差在常函数上的物理输出二阶范数为 $O_\epsilon((1+R)^{-2-\kappa/(\kappa+r)+\epsilon})$。允许每个剖面接触的点数随横层增长。
* 令 $M$ 为固定总次数，$1/2\le q<1$。不要求 $w_2$ 有共同上界时，有
$$
 \boxed{\quad
      \|G^{-q}\mathcal P_{\le M}\|
               \le C_{M,q}\exp\!\big(C_{M,q}(1+w_2)^{1/(1-q)}\big).
 \quad}                                                             \tag{1}
$$
常数还依赖 $N,v,r$。如果只用单步限制 $\|D_S\mathcal P_m\|\le Cw_2\sqrt{m+2}$ 和 $C^{-1/2}$ 在总次数 $m$ 上的最坏值，直接求和只给 $q<3/4$。下面保留各点次数的阶乘，使上限仍为一。

## 次数型估计

将 $D_S$ 写成 $D_++D_-$，其中 $D_+$ 升两次，$D_-=D_+^*$。有
$$
        \|D_+\mathcal P_m\|\le w_2\sqrt{2(m+2)} .
$$
事实上对边 $e=ik$，$W_{e,+}$ 的输出在 $i,k$ 两点的次数都正，记这一投影为 $Q_e$。由于每点至多四条边，在总次数 $m+2$ 上 $\sum_e Q_e\le2(m+2)I$。于是对 $\xi=\mathcal P_m\xi$ 和 $\zeta=\mathcal P_{m+2}\zeta$，
$$
     |\langle \zeta,D_+\xi\rangle|
        \le\|\xi\|\sum_e |t_e|\|Q_e\zeta\|
        \le w_2\sqrt{2(m+2)}\,\|\xi\|\|\zeta\| .
$$
沿 $m$ 求和再用 Cauchy–Schwarz，任意有限次数向量、任意实 $a$ 和 $\eta>0$ 有
$$
 \begin{aligned}
 |\langle\xi,e^{aL}D_S e^{-aL}\xi\rangle|
  &\le 2\sqrt2\,e^{2|a|} w_2\|L^{1/2}\xi\|\|\xi\|\\
  &\le\eta\langle\xi,L\xi\rangle+
           (2/\eta)e^{4|a|}w_2^2\|\xi\|^2 .
 \end{aligned}                                                       \tag{2}
$$

取 $\alpha>0$ 及 $\eta>0$ 使 $\gamma=e^\alpha r+\eta<\kappa$，$P$ 为[到源的次数权](sparse.md#指数中间过程的次数权)。当 $a(t)=a(0)-\gamma t$，与该文式 (3) 相同的演化给
$$
   \|e^{a(t)L}e^{t\widetilde Y} e^{-a(0)L}\|
         \le \exp\!\left(\frac{2w_2^2}{\eta}
                            \int_0^t e^{4|a(s)|}ds\right).           \tag{3}
$$
这里 $\widetilde Y$ 可为 $Y=B_0+D_S$、删去远键搬运后的 $Y'$ 或它们的 $P$ 共轭。因为 $D_S$ 与 $P$ 对易，负的 $-\gamma L$ 可同时控制搬运与 (2) 的第一项。撤去 $P$ 时可用 $\gamma=r+\eta$ 并允许换成 $-Y$。有限次数截断与极限同前文。

在空间尾证明中将 $r_\alpha$ 换成 $\gamma$，用 $a(0)=\kappa/2$ 即得
$$
  \|G\|,\ \|P G P^{-1}\|
             \le \exp(C w_2^2),\qquad
  \|(G-G')P^{-1}\|\le C\exp(C w_2^2-\alpha R).
$$
第二式的搬运差仍用 $\sup_m rm e^{-(\kappa-\gamma)m}$。同样，取 $a(0)=(r+\eta)/2$、时间 $1/2$ 有
$$
                \|e^{\pm Y/2}\mathcal P_m\|
                  \le \exp(C_\eta w_2^2+(r+\eta)m/2).                \tag{4}
$$
因此在[负幂矩](sparse.md#两类输入的负幂矩)中按原来的谱 Hölder 计算，
$$
       \|G^{-\sigma}C^{1/2}\|\le C_\sigma\exp(C_\sigma w_2^2),
                \qquad 0<\sigma<\kappa/(2(\kappa+r)).
$$
给定严格的 $\sigma$ 后先取充分小的 $\eta$ 即可。尚需证明 (1)。

## 每个点分别支付角频

对次数表 $\mathbf l$，定义
$$
       R(\mathbf l)=\sqrt{\prod_i l_i!}.
$$
以 $R$ 同时表示相应的对角乘子，本节不使用空间距离。单点级数给
$$
       \|C^{-1/2}\xi\|\le C_0^m\|R\xi\|
               \qquad (\xi\in\operatorname{Ran}\mathcal P_{\le m})
$$
其中 $C_0\ge1$。有
$$
 \begin{aligned}
    \|R B_0 R^{-1}\mathcal P_m\|&\le N r m,\\
    \|R D_S R^{-1}\mathcal P_{\le m}\|&\le C w_2(m+2).
 \end{aligned}                                                       \tag{5}
$$

对第一式，一次从 $k$ 向 $i$ 的搬运使目标次数表成为 $\mathbf l'=\mathbf l+\delta_i-\delta_k$。未加权的单个次序块是点积乘子的压缩，范数至多一。权比为 $\sqrt{(l_i+1)/l_k}\le\sqrt{l'_i l_k}$。在输入输出向各次数表投影后的范数上作估计，得到待控制的和
$$
       \sum_{\mathbf l,i,k:\,l_k>0}|J_{ik}|
                    \sqrt{l'_i l_k}\,a_{\mathbf l'}b_{\mathbf l}.
$$
对 $\mathbf l,i,k$ 用 Cauchy–Schwarz，在第一因子把 $\mathbf l$ 改为 $\mathbf l'$，两边分别得到至多 $Nr m\sum_{\mathbf l'}a_{\mathbf l'}^2$ 和 $Nr m\sum_{\mathbf l}b_{\mathbf l}^2$ 的平方根。

对第二式，双升后权比为 $\sqrt{l'_i l'_k}$。在每张目标表上先对所有可能的入边作 Cauchy–Schwarz，以
$\sum_{e=ik}l'_i l'_k\le(m+2)^2$ 控制一个因子。另一因子平方对目标表求和时，固定边后每张输入表只有一个对应的目标表，故总计至多 $w_2^2\|\xi\|^2$。双降时权比至多一，使用输入表上至多 $2m$ 条两端均活跃的边，按升阶估计的反方向用 Cauchy–Schwarz。于是来自至多 $m$ 次的全部输入给 (5) 第二式。

## 在两种范数间插值

取单位向量 $f=\mathcal P_{\le M}f$，把
$e^{-Y} C^{-1/2} f$ 按 $-D_S$ 作积分展开，记 $k$ 次插入为 $h_k$。$h_k$ 支持在总次数不超过 $M+2k$ 的部分。对每个 $k$ 有
$$
     \|h_k\|\le \frac{C_M(C_M w_2)^k}{\sqrt{k!}},\qquad
     \|R h_k\|\le C_M(C_M w_2)^k .                                    \tag{6}
$$
第一式在每次插入时至多付 $C w_2\sqrt{M+2i+2}$，$i=0,\ldots,k-1$，中间全部 $-B_0$ 指数的范数相乘至多 $e^{r(M+2k)}$。第二式换成 (5) 的 $C w_2(M+2i+2)$ 和 $e^{Nr(M+2k)}$。两式都有单纯形因子 $1/k!$，且初始向量在两种范数下均有只依赖 $M,N,v$ 的上界，故 (6) 成立。

置 $T=e^{Y/2} C e^{Y/2}$，$\delta=q-1/2$。由[极分解式 (8)](sparse.md#两类输入的负幂矩)及 (4)、(6)，
$$
 \begin{aligned}
    \|T^{-1/2}e^{Y/2} h_k\|
             &=\|C^{-1/2}h_k\|\le C_M(C_M w_2)^k,\\
    \|e^{Y/2} h_k\|&\le C_M e^{C w_2^2}(C_M w_2)^k/\sqrt{k!}.
 \end{aligned}
$$
第二式在 $M+2k$ 以内用 (3) 一次即可。对 $T^{-\delta}$ 插值，得到
$$
       \|T^{-\delta}e^{Y/2}h_k\|
            \le C_M e^{C w_2^2}
                         \frac{(C_M w_2)^k}{(k!)^{1-q}} .
$$
对 $q<1$ 求和，右侧至多为 (1) 的上界。例如在 $k\ge(2C_M w_2)^{1/(1-q)}$ 后用相邻比，在此前用
$x^k/(k!)^{1-q}\le \exp((1-q)x^{1/(1-q)})$。左侧按闭性求和，所得向量恰是 $G^{-q}f$ 经极分解酉算子的像。证明了 (1)。

至此[对数多项式比较](sparse.md#比较真实对数)的全部输入已齐，故只依赖 $w_2$ 的断言成立。这允许一个给定平面上所有横键同时带有成对源，例如有 $k$ 条键各强至多 $C/\sqrt k$。在完整各向同性横层，$w_2$ 随面积平方根增长，(1) 仍有大的体积代价。这里并未推出该情形下统一的自由端界。
