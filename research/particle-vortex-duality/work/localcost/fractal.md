# 任意正维磁荷点阵的真实临界净流

**条件定理，研究推导待复核。** 取零场最近邻自由 XY 在 $\beta_\chi$ 的[真谐波三项条件](../current/harmonic.md)。仍先在每张表取真实格距极限。这次允许点表与大荷参数同步变化，包括单条曲线、低于一维的分形和更慢的分散。以[各尺度搬运](transport.md)取代[单位荷面积阵列](../thermal/frostman.md)的面积增长假设。一定程度的多尺度抵消也包括在内。

## 条件及结论

$k\to\infty$，互异宏观点 $x_i$ 在固定紧集，取整数 $0<|n_i|\le J$，$J$ 固定，
$$
        \sum_i n_i=0,\qquad\sum_i |n_i|\le K k,\qquad
            \rho_k=k^{-1}\sum_i n_i\delta_{x_i}\rightharpoonup\rho .
$$
点数和标号均可随 $k$ 变化。记 $d_k$ 为最小点距截在一，空表取一。要求
$$
 \begin{aligned}
      B_k&=\log(2k/d_k)=o(k^{1/6}),\\
      D_k(r)&=k^{-2}\sum_{i\ne j:\ |x_i-x_j|\le r}|n_i n_j|,\\
      &\lim_{\delta\downarrow0}\limsup_k
                         \int_0^\delta D_k(r)^{1/4}\frac{dr}{r}=0 .
 \end{aligned}                                                       \tag{1}
$$
第一式允许任意固定幂次下界 $d_k\ge k^{-K'}$。在第一式下，
$$
              \sum_{x_i\in B(x,r)} |n_i|\le K'(1+k r^\alpha)
                           \qquad(\alpha>0)                        \tag{2}
$$
蕴含最后一式。因为 $D_k(r)\le K''(k^{-1}+r^\alpha)$ 且在 $r<d_k$ 为零。另一个充分条件是某一正次幂的非对角 Riesz 能一致有界。

取每枚 $O_{n_i}$ 的真二点单位，$X$ 为含接触的真实净出流。记 $\Xi_k$ 为[固定荷正测度](../current/harmonic.md#结论)在 $Y=X/k$ 上的像，只除真空配分，不除磁核。速度为 $s=k^{3/2}$。令 $c_*$ 为真实平面三次压强系数，$a_*=2/(3\sqrt{3c_*})$。有 $V_\rho\in L^{3/2}$，且
$$
  \boxed{\begin{aligned}
  \lim_k s^{-1}\log\int e^{s v(F)}\,d\Xi_k(v)
        &=\max_v[v(F)-\mathcal J_\rho(v)],\\
  \limsup_k s^{-1}\log\Xi_k(C)&\le-\inf_C\mathcal J_\rho,\\
  \liminf_k s^{-1}\log\Xi_k(O)&\ge-\inf_O\mathcal J_\rho ,
  \end{aligned}}                                                     \tag{3}
$$
其中 $F$ 为实 Schwartz 一形式，$C,O$ 为强缓增分布空间的闭集、开集，
$$
       \mathcal J_\rho(v)=a_*\int |v|^{3/2},
                 \qquad v\in L^{3/2},\quad\operatorname{div}v=\rho ,
$$
其它取 $+\infty$。减去最小值后就是[临界相对费用 (1)](covariant.md#有限能量荷表)。倾斜、归一和唯一性结论与[一般测度压强](critical.md#共同结论)相同。

## 真空上盖和局部消端

在宏观图中用 $\exp(\sqrt k X(F))$。将 $x_i$ 放大 $L=\sqrt k$，得到物理坐标的测试 $F(\cdot/L)$，即[有界整数点阵 (1)](../thermal/integer.md)所用坐标。磁因子在对数中共 $O_J(k\log k)$。由[带最近距的锐上盖 (2)](../thermal/integer.md#保留高荷的实偏置上盖)，任一紧支实光滑 $F$ 有
$$
     s^{-1}\log\int e^{s v(F)}\,d\Xi_k(v)
                       \le H(F)+o(1),\qquad H(F)=c_*\int|F|^3.    \tag{4}
$$
这里只需最近距对数和为 $o(k^{3/2})$。对以后各辅助表，若名义间距和积分球半径至少 $e^{-K B_k}$，单位标签跨两份积分变量的距离幂仍按[小球费用 (3)](transport.md#允许极小的中间球)支付，总计 $O(kB_k)=o(s)$。

散度按 Ward 等式固定。由指数 Markov、$H$ 的逐点凸共轭和有限覆盖得紧集上界。强指数紧性可直接按[局部 Fourier 系数](../failure/tail.md#角频率与强拓扑)取窗 $\pm(1+|p|)^{-5}$ 乘固定切口的频率 $p$ 的基函数及所有整数平移。所需共同上界由[逐点粗界 (1)](../thermal/punctual.md)及[有界荷的同一粗界](../thermal/integer.md#保留高荷的实偏置上盖)给出，因为放大图中每份测试的 $C^4$ 范数一致有界，支撑一邻域的体积 $O(L^3)$，磁项共同 $O_J(kB_k)$。此处先得未归一强指数紧性，给强闭集上界。完整压强和有界窗上的实指数尾将在开集下界之后使用。

为下界，取一张可在球内移动的单位参考表 $S$。记 $\Xi_P$ 为原表 $P$ 的核，有限组紧支实光滑读数记为 $D$，读数向量的开球记为 $B_r(y)$。按[局部事件的消端 (7)](../thermal/frostman.md#在两份定向数中直接指定局部读数)，
$$
 \begin{aligned}
  &\left[\int\Xi_S(DY\in B_r(y))\,
                    \Xi_{P-S}(DY\in B_r(0))\,dS\right]^2\\
  &\quad\le
       \Xi_P(DY\in B_{4r}(y))
           \iint \Xi_{S+S'-P}(DY\in B_{4r}(y))
                           \Xi_{S-S'}(1)\,dS\,dS' .                 \tag{5}
 \end{aligned}
$$
球内体积概率及最小分离度仅须在每个固定 $k$ 为正。保留 $P$ 的有界整数荷时，只有 $S,S'$ 的共享标签需要积分，故同一式由[整数荷消端](../thermal/integer.md#按局部测试消端)适用。

## 近似表的散度场

先取单位荷。任一子列可再抽使正负测度分别有弱星极限，写其和为 $\mu$，差为 $\rho$。对非负表 $\nu$ 写 $D_\nu(r)=(\nu\otimes\nu)\{|x-y|\le r\}$。弱收敛给
$$
        D_\mu(r)\le \liminf_k[D_k(2r)+K/k].
$$
用 Fatou 在任意远离零的对数积分段后送下端趋零，由 (1) 得 $D_\mu^{1/4}$ 在零端对 $dr/r$ 可积，故 $\mu$ 无原子。

取[搬运估计 (2)](transport.md#结论)的 $\delta$ 格，选平移使 $\mu$ 不赋质量于格壁。固定 $\delta$，各片的单位表可取近均匀网格，故 $S$ 的有号经验测度趋于 $\rho_\delta$，它是将每格正负质量分别移到各自小方片上的均匀面积测度。以 $\mu_\delta$ 记正负质量之和。每个固定 $\delta$ 后在放大图中，$S$ 为有共同正间距的面积增长点表，常数可依赖 $\delta$。其有限窗开集下界直接由[面积表定理](../thermal/frostman.md#结论)给出，对所选小球内任意位置一致。若有违例就选出一列违例表，各条件和极限测度仍相同。

这里用到
$$
      V_\rho\in L^{3/2},\qquad
                  \|V_{\rho_\delta}-V_\rho\|_{3/2}\to0 .           \tag{6}
$$
对任意总变差受 $\nu$ 控制的源，Coulomb 场在半径 $r$ 至 $2r$ 的环上取核时，场模至多 $K r^{-2}\nu(B(x,2r))$。其三半次积分至多
$$
  K r^{-3}\int \nu(B(x,2r))^{3/2}dx
      \le K'\int\sqrt{\nu(B(y,4r))}\,d\nu(y)
      \le K'\sqrt{\nu(\mathbb R^3)D_\nu(4r)}.
$$
第一步交换一份积分，最后用 Cauchy。因此只需在零端加总 $D_\nu^{1/3}$，对 $\mu$ 由上面的四分之一次幂条件足够。对 $r\ge\delta$ 有 $D_{\mu_\delta}(r)\le D_\mu(Kr)$，对 $r<\delta$ 则
$$
       D_{\mu_\delta}(r)
                         \le K(r/\delta)^2D_\mu(K\delta)
$$
由每片内的面积分数及相邻格数有界给出。故小半径尾在 $\delta\to0$ 时也一致可去。光滑截去小半径的核在每个固定有界域给一致收敛，无穷远由中性有 $O(|x|^{-3})$ 尾。得到 (6)。同样证明对有界整数荷保持成立，因为经验绝对表的对角项至多 $KJ/k$。

## 一般有限率场的实现

任取 $\mathcal J_\rho(v)<\infty$，先只要求有限组窗的一个开邻域。取 $\varepsilon>0$，把一枚实紧支对偶窗 $A$ 加入 $D$，使 $v(A)-H(A)>\mathcal J_\rho(v)-\varepsilon$。这是 $L^{3/2}$ 积分的共轭，最优对偶函数可在 $L^3$ 中按紧支光滑逼近。取 $y=Dv$，令 $r$ 足够小使 $B_{4r}(y)$ 仍在所求邻域，且其中
$$
                         Y(A)-H(A)>\mathcal J_\rho(v)-2\varepsilon .
$$
用 (4) 对右边二重积分中的第一因子取 $A$、第二因子取零，结合共享标签上的距离幂积分，(5) 右边的二重积分的对数除以 $s$ 的上极限至多 $-\mathcal J_\rho(v)+2\varepsilon$。

左边第一因子用 $v_\delta=v+V_{\rho_\delta}-V_\rho$，其散度为 $\rho_\delta$，由 (6) 趋于 $v$，费用也趋于目标值。故 $\delta$ 足够小且固定时，由参考表下界得到下极限至少 $-\mathcal J_\rho(v)-\varepsilon$，对全部允许位置一致。左边第二因子按 (4) 对 $D$ 各槽取正负小剂量，因 $H(tF)=O_F(|t|^3)$，在 $B_r(0)$ 外的对数上极限至多 $-c_{D,r}<0$。由 (1) 和[搬运 (2)](transport.md#结论)，先让 $\delta$ 小到 $P-S$ 的总质量负对数除以 $s$ 至多 $\min(\varepsilon,c_{D,r}/2)$，便在球内也有下极限至少 $-\varepsilon$。代入 (5) 后得所求邻域的下界 $-\mathcal J_\rho(v)-6\varepsilon$。送 $\varepsilon\downarrow0$。这给单位荷的有限坐标下界。

若 $J>1$，先在每个原点附近按[固定自由盒拆荷](../thermal/integer.md#在一只固定自由盒中拆开整数荷)取同号的 $|n_i|$ 枚单位标签。各盒半径为 $d_k/20$ 的固定小倍数。按缩放及删边有
$$
                     \inf_S\log Z(P-S)\ge-K_J k B_k .
$$
因各局部盒独立，每枚端的固定荷标度因子在对数中至多 $K_J B_k$。可进一步缩小单位标签的积分球。为使新表散度极限不变，盒半径可取 $d_k/(20k)$。此时全部单位标签的最近距至少 $c_J d_k/k$。不同原组的成对距离不小于原距的一半，同组各腿总共只给 $D_k$ 增加 $O_J(k^{-1})$，且在 $c_J d_k/k$ 以下为零。因此新表满足 (1)，微观位移在所取小球上一致趋零。用刚证的单位表下界和 (5) 再消端一次即可。

最后由强指数紧性把有限窗下界传给强开集。对实紧支窗，(4) 在双倍剂量下给指数尾，故 (3) 压强公式成立。实 Schwartz 窗可按[局部 Fourier 展开和压强连续性](../failure/tail.md#拉普拉斯公式)延拓，此时零源下界已由 $v=V_\rho$ 得到。费用下水平集是 $L^{3/2}$ 的弱紧集，嵌入强缓增分布连续。于是相同论证给实倾斜的好大偏差与唯一极大场的指数集中。
