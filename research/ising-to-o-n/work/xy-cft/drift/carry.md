# 历史量许可的全部平移同时保留相遇

**研究推导，待复核。** 取[交点次序](order.md)中的三维最近邻自由 XY、$\beta_\chi$、$A,B,P,f,R,\alpha$ 与全部假设。记
$$
          r(x,y)=1+|x-y|_\infty,\qquad
          L_l=\max_{2^j\le l}(2^j)^{3/2}a_{2^j}.
$$
对固定 $\epsilon,b>0$，存在正整数 $m$ 和 $\kappa>0$ 使除去 $O(R^{-\kappa})$ 的质量外，以下性质对所有 $v\in Q_{R^\kappa}$、$w\in Q_R$、两路的所有闭时间段 $I,J$ 同时成立。令 $h=1+|w-v|_\infty$。若
$$
    \exists\, x_1,\ldots,x_m\in A_I\cap(B_J+v),\qquad
       \min_{i\ne j} L_{r(x_i,x_j)}\ge R^\epsilon L_h ,
$$
则
$$
       \boxed{\qquad |A_I\cap(B_J+w)|>b\log R .\qquad}             \tag{1}
$$
不对 $w$ 要求任何先验的交点位置或访问时刻估计。与[任意时间矩形](patch.md)相比，原位移 $v$ 的范围较窄，目标位移 $w$ 可以远得多。

## 截去四端

取 $m$ 充分大，后取小常数 $0<\eta\ll\epsilon$，下文 $C_m$ 可依赖 $m$。先固定 $v=0$，端窗允许固定倍增。
按[独立标记](order.md#独立地保留两个次序)，只去掉幂小质量，可令两路留在 $Q_{R^{1+\eta}}$，任意 $m$ 个原交点在两路上相继到达之间都可以作长段切口。确实设 $l$ 为一根相邻弦的 $r$ 值，由[历史量 (1)](../virial/envelope.md)有 $l\gtrsim R^{2\epsilon} h$，所以所有段都是长段。所用条件为[步数下界](short.md#全部中尺度上的步数)及[局部占据上界](tube.md#长矩形和细管道的占据)，均与 $w$ 无关。

若 (1) 失败，在两路的指定段上各取 $m$ 个交点的各一次到达。各自截到其中最早和最晚时刻之间，截短后的两条路再把第二条平移 $w$。这两条路的共同位置仍至多 $b\log R$ 个。由[四尾求和](patch.md#任意时间矩形同时比较)中的逐段比较，两条截短桥没有外端窗，端点自由落在 $Q_{2R^{1+\eta}}$，权重为其原独立桥权乘至多 $C R^8$。这里只在 $I,J$ 内找子时段，一旦存在，按选出的子时段求和即可，无需再按原 $I,J$ 计重。

在截短后的两路上，给定端点及两张访问集，暂时舍弃标记与次序。由[固定支撑的重数矩 (2)](multiplicity.md#指定边的二步递推)，可选只依赖 $b$ 的大常数 $C_b$，使在共同点的两路到达数合计超过 $C_b\log R$ 的条件概率小于 $R^{-60}$。这可支付上述 $CR^8$、四个自由端点的求和及 $w$ 的选择。余下情况由[同图合并 (5)](../../large-charge/twotrail.md#真空比的乘性下界)逐步列换成同图指定配对权，付 $R^{C'_b}$。此步保留全部标记和次序。

## 每对分开的位置

令 $V=\{x_i,x_i+w:1\le i\le m\}$，$T$ 为 $x_1,\ldots,x_m$ 上的最小生成树。$w\ne0$ 时 $V$ 含 $2m$ 个点，在 $T$ 上增加 $m$ 根由 $x_i$ 至 $x_i+w$ 的边得到生成树。$w=0$ 时取 $T$ 即可。两路相邻弦的长度表合为 $(l_j)_{1\le j\le k},\ k=2m-2$。在每个相邻段选一枚标记 $u_j$，使
$$
     t_j:=\min_{p\in V} r(p,u_j)\gtrsim d_j,\qquad
     r(u_j,u_i)\gtrsim\max(d_j,d_i)\ \ (j\ne i),
             \qquad d_j=l_j^{1-\eta}.
$$
按[标记选择](../virial/gap.md#不同距离的真切口)从短到长选，禁区只多出有限个盒。选法至少有 $R^{-C_m\eta}\prod l_j^{3/2}$ 种。把截短桥各段从位置 $p\in V$ 指向切口，按[编号接合](../virial/island.md#挖去相遇盒内的时间段)逆转，得到
$$
           C\left(\sum_{p\in V}c_p p-2\sum_{j=1}^k u_j\right).
$$
每条桥给其两端中心各一荷，内部中心各二荷，故 $c_p\ge1,\ \sum c_p=2k$。这里允许 $w=0$，两位置重合时相应的正荷相加。

在[完整历史增益 (2)](../virial/long.md#任意正重数)用**零枚原末端**的版本，得到上界
$$
            R^{C_m\eta+o(1)}
              L_R L_h^m\frac{\prod_{e\in T} L_{r_e}}
                               {\prod_{j=1}^k t_j^3 L_{l_j}}.        \tag{2}
$$
确实，[共同负源](../virial/forest.md#对每条树边使用一次同号比较)只用每个负二荷的两枚标签及各正中心的辅助远点。置 $L_*=\max(L_R,\max_j L_{t_j})$，按正树边给 $L_*^{1-2k}L_h^m\prod_{e\in T}L_{r_e}$，若 $w=0$ 删去 $L_h^m$ 也只差常数。
乘回辅助背景并除标签权重，再乘 $R^{o(1)}L_*^{2k}/\prod_j t_j^3 L_{d_j}$。因 $L_*/L_R$ 及 $L_{l_j}/L_{d_j}$ 均至多 $CR^{C\eta}$，即得 (2)。

## 消去长度

按树、次序及二进长度分档。每枚 $t_j^{-3}$ 的位置和至多 $C_m\log R$，$x_i$ 的选择数至多 $C_m R^{3+3\eta}\prod_{e\in T} r_e^3$。第二组位置由第一组及 $w$ 确定。两路的相邻弦分别连通同一相对点集，故
$$
              \prod_j l_j^{3/2}\ge\prod_{e\in T} r_e^3,\qquad
              \prod_j L_{l_j}\ge\prod_{e\in T} L_{r_e}^2.
$$
用 (2) 除标记选法，再付四尾、合并及 $w$ 求和，总费用至多
$$
          R^{14+C'_b+C_m\eta+o(1)}
           L_R L_h\prod_{e\in T}\frac{L_h}{L_{r_e}}
        \ \lesssim\
          R^{15+C'_b+C_m\eta-(m-1)\epsilon+o(1)} .
$$
先选 $m$ 后选 $\eta$ 使指数为负。合入预先去掉的各项，用大窗支付全部小位移 $v$ 再作并界，即得 (1)。

## 近乎整盒的同时性

对固定 $\epsilon,b>0$，缩小 $\kappa$ 后，在 $|v|_\infty\le R^\kappa$ 且 $S(v)=A\cap(B+v)$ 非空时可要求
$$
      \boxed{\quad
         \min_{\substack{w\in Q_R\\ L_{1+|w-v|_\infty}\le R^{-\epsilon}L_R}}
                        |S(w)|> b\log R .
          \quad}                                                      \tag{3}
$$
把 (1) 的 $\epsilon$ 换成 $\epsilon/2$，用[多点邻域 (1)](neighborhood.md#历史量可与邻域半径同阶)取 $s=R$，以 $L_R\gtrsim R^\delta$ 及充分小的固定损耗指数即可。

在[非高斯联合纪录集](../virial/slope.md)上有某个 $\omega>0$ 使 $L_l/L_R\le R^{o(1)}(l/R)^\omega$，见[相邻跳跃](many.md#统一的分离指数)。因此任给 $0<\theta<1$，可取固定 $c>0$，使
$$
       P\left\{\min_{|w|_\infty\le R^{1-\theta}} |S(w)|
                                  >b\log R\right\}
                       \ge d_R^{(4)}-O(R^{-c}).
$$
这里 $d_R^{(4)}$ 是[同盒四阶亏损](near.md#独立步列的形状比较)，在该集上有固定正下界。所取位移上的相遇数同时受控，不要求各自的相遇位置接近同一给定位置。
