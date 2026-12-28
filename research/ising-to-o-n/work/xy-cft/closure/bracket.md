# 磁伸缩读数严格超过二次，两个插入场的交换子必须沿正底方向

**原格研究推导，待复核。** C210 用 [C209](horizontal.md#结论) 的 $F,G,U,\bar U,\varphi,\mathscr F,\mathscr K$ 和 $L,C_1,y$。所有误差都给强于最终所问的若干份固定参数。令
$$
           \mathcal B=DF[G]-DG[F]-C_1 G,\qquad
           \mathcal L P=D P[\mathscr F] ,
$$
在中性表上读 $\mathcal B$。第一式的两个导数从完整表计算。$C_1=L(DF[G]-DG[F])/LG$，所以 $\mathcal B$ 是扣掉 $G$ 方向后的交换子。$\mathcal L$ 只对中性表上的函数使用。

## 结论

给任意固定整数 $j_0\ge0$，存在固定 $\theta,\eta>0$，可取 $\eta$ 充分小于 $\theta$。只要 [C208 的 $K$](slope.md#结论) 长度至少为 $a^\eta$，有
$$
 \boxed{\begin{aligned}
       \sup_{K^-}(|k|+|\dot M|)&\le C a^{2+\theta},\\
       |\mathcal L^j\mathscr K(\bar U)|&\le C a^{2+\theta},\\
       \|\mathcal L^j(\varphi\mathcal B)(\bar U)\|
                                      &\le C a^{1+\theta}
                  \qquad(0\le j\le j_0,\ s\in K^-).
 \end{aligned}}                                                       \tag{1}
$$
$\dot M$ 的上盖按几乎处处读。允许按 $j_0$ 缩小固定邻域。特别在本假设的每一个基点 $Q$，
$$
 \boxed{\qquad
         (DF[G]-DG[F])(Z_Q)\in\mathbb R G(Z_Q).
        \qquad}                                                       \tag{2}
$$
(2) 在任意预取的完整有限带图表上成立，$F,G$ 包含[删激发](../extended/excitation.md#结论) 的导数。尚未检验该交换子是否已被其它共形换位恒等式迫使平行。

## 两份很小的原函数

在 $K^-$ 使用 [C209 (5)–(7)](horizontal.md#中性方程的一次坐标修正)，置
$$
                     R_1=W-yG(U).
$$
有 $\|R_1\|\le C a^{1+\delta}$，某个固定 $\delta>0$。由 $\dot U=F(U)+O(a^{2-\epsilon})$，
$$
 \begin{aligned}
      \dot W&=y\,DF(U)[G(U)]+uG(U)+O(a^{1+\delta}),\\
      \frac{d}{ds}\big(yG(U)\big)
          &=(u+y C_1(U))G(U)+y\,DG(U)[F(U)]+O(a^{1+\delta}).
 \end{aligned}
$$
第一式用 $F$ 沿非中性的一阶导数仍非中性，$G$ 在中性输入上非中性，$u=O(a^{1-\epsilon})$。第二式最后一项也非中性，因为沿中性运动对 $\Pi G(U)=0$ 求导。用 $\bar U-U=O(a^2)$、$y=\varphi(\bar U)+O(a^{1+\delta})$，得
$$
      \dot R_1=(\varphi\mathcal B)(\bar U)+O(a^{1+\delta}).
                                                                    \tag{3}
$$
另一份原函数直接用 $M$。由 [C209 (1)](horizontal.md#结论)，可同时取小 $\delta$ 使
$$
      |M|\le C a^{2+\delta},\qquad
           \dot M=-\mathscr K(\bar U)+O(a^{2+\delta}),\qquad
                 \dot{\bar U}=\mathscr F(\bar U)+O(a^{2+\delta}).
                                                                    \tag{4}
$$

## 只对光滑项作有限阶插值

对 $P=\varphi\mathcal B$、$P=-\mathscr K$，次数门槛分别记为 $d=1,2$，相应的原函数为 $R_1,M$。固定充分小 $\eta>0$，使
$$
        (j_0+1)\eta<\delta/4,\qquad
            \eta<\epsilon/2
$$
其中 $\epsilon$ 为 C208 所取的小量。取 $N>j_0+1$ 且 $N\eta>3+\delta$。利用 C209 预留的间距，在 $\bar U$ 上计算 $\mathcal L^j P$ 到 $j=N$。导数共同有界，$j<N$ 时
$$
     \frac{d}{ds}\big((\mathcal L^j P)(\bar U)\big)
              =(\mathcal L^{j+1}P)(\bar U)+O_N(a^{2+\delta}).
$$
在 $K^-$ 任一点 $s_0$，向有余量的一边取 $l=a^\eta/4$ 长的小段。按 (3)–(4)，在这一边的 $|r|\le l$ 上
$$
 \left\|\sum_{j<N}
        \frac{r^{j+1}}{(j+1)!}\mathcal L^j P(\bar U(s_0))\right\|
       \le C_N(a^{d+\delta}+l^{N+1}).
$$
确实原函数在两端各付 $C a^{d+\delta}$，各次积分的余项以正长度幂计，末阶只用 $\mathcal L^N P$ 有界。按固定次数的单边多项式插值，任一 $j\le j_0$ 的系数上盖为 $O_N(a^{d+\delta-(j+1)\eta})$，在表空间可直接用有限次标量矩阵求逆。取 $\theta=\delta/2$，由 (4) 得 (1)。

## 保留长于任意小幂的单调段

说明无需先知 $Q$ 附近有怎样的速度下盖。用 [C207 最后一节](crossing.md#全表的提升与聚点的两侧)，沿缩邻域选趋于 $Q$ 的时刻，再各取一次出入段。对每一份固定邻域选得足够晚，中心到 $J$ 两端的 $s$ 长度各有本轮的正下盖，而且 $\sup_J z$ 任意小。具体先由 (1) 的净位移及局部单射确定 $|x^\sharp|$ 在出入球面各聚点的正下盖，再取晚期及去端参数。$J$ 上 $z\asymp h$，$\sup h$ 按 C142 趋零。

从本轮中心 $s$ 起，若 $|\sigma-s|\le 4 z(s)^\eta$ 内有 $z(\sigma)>2 z(s)$，便把中心移到 $\sigma$，重复这一规则。因为每次至少翻倍，终有停止时刻 $s_*$。因
$$
               4\sum_{\rm centres} z(s)^\eta
                        \le C_\eta(\sup_J z)^\eta ,
$$
预取足够晚即可保证这些小段都在 $J$ 内。最后以 $s_*$ 为中心，取两侧各 $3 z(s_*)^\eta$ 的闭段作 $K$。于是 $a/2\le z(s_*)\le a$，$s_*\in K^-$，长度合格，且 $\varphi(\bar U(s_*))\ge a/3$。由 (1) 的零阶式得 $\|\mathcal B(\bar U(s_*))\|\le C a^\theta$。

再令本轮邻域缩到 $Q$，初端及 $H$ 趋于无穷，实际表及 $\bar U(s_*)$ 都趋于 $Z_Q$，按[共同实际定标](../extended/moving.md#结论)及固定间距的表尾即可。磁向量 $m$ 取两种符号之一，子列固定后 $\mathcal B(Z_Q)=0$，取反亦然，得 (2)。
