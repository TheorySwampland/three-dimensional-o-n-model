# 平面振幅的对数分布在正底相乘下满足两种距离不等式

**研究推导，待复核。** 取[热板实现](sandwich.md)的原格列，$L=\log(\mathrm e/d)$，用加法记荷。同一列上的整面二阶超积在改固定物理单位时不变。$P$ 为全格真律，$\lambda(u)=L^{-1}\log^+ |u|$，$\lambda(0)=0$。允许以 $[0,\infty]$ 的紧拓扑取极限。

## 逐荷的概率律

任意物理荷 $\alpha$ 有一份概率律 $\sigma_\alpha$。若 $f\in\mathcal K_\alpha$，$[f']=f$ 为任一原格整面二阶强代表，则对任意连续函数 $\varphi$，
$$
       \lim P\left[ |f'|^2\varphi(\lambda(f'))\right]
                         =\|f\|^2\int\varphi\,d\sigma_\alpha .
                                                                    \tag{1}
$$
$\sigma_0=\delta_0$，$\sigma_\alpha$ 支于 $[b_\alpha,a_\alpha]$，使用[两个真壁指数](../activation/wall.md#两个极限)。固定改用另一物理单位时，$\sigma_\alpha$ 不变。对已激活的轨道，$\sigma_\alpha=\delta_{\rho/2}$。

确实对每个固定 $s>0$，取原格整面超积中由上确界 $O(\exp(sL))$ 的二阶有界代表张成的闭空间。在[任意振幅档 (1)](../pulse/packet.md#同一荷上的同一份尾)的[原格证明](level.md#送到整个物理荷)中，这一空间的投影压在每一物理荷上为标量。该二次型的值是
$$
        \lim_{C\to\infty}\lim P[|f'|^2
                                  \mathbf1_{\{|f'|\le C e^{sL}\}}].
$$
因此任何两个单位向量的 $\lambda$ 的平方加权律，在两者极限共同的正有限连续点上有相同分布函数，得到 (1)，包括零和无穷处的原子。支撑下界用真壁指数 (3)，上界用[平面上盖 (4)](../activation/threshold.md#相乘与整面上界)。真空荷可直接由有界磁函数的稠密性得到。固定单位变动由同一[物理伸缩](../fixed/scale.md)逐荷搬运，在原格上只是更换物理刻度。特别不需要在这一行上假设时空概率本身严格伸缩不动。

## 从一张面到下一张面

设 $\tau$ 是有限高度荷，$\alpha$ 任意，$\beta=\alpha+\tau$。存在 $\sigma_\alpha,\sigma_\beta$ 的一份耦合 $(s,t)$，满足
$$
  \boxed{\qquad
       s\le t+a_\tau,\qquad t\le s+a_\tau,\qquad
                                    s+t\ge b_\tau .
          \qquad}                                                  \tag{2}
$$
若某个坐标为无穷则另一坐标亦为无穷。特别对于任意 $0<p<1$，
$$
                  q_\beta(p)\le q_\alpha(p)+a_\tau,\qquad
                  q_\alpha(p)\le q_\beta(p)+a_\tau,                \tag{3}
$$
其中 $q_\alpha$ 是 $\sigma_\alpha$ 的左连续分位数。两条成立因为 (2) 给相应分布函数的序；并未主张用同一个均匀变量代入两份分位数以后仍有和的下界。后一项例如给出
$$
     \sigma_\alpha([0,s])+\sigma_\beta([0,t])\le1
                                    \qquad(s+t<b_\tau).
$$
若 $\sigma_\alpha$ 是一枚有限点的单位质量，则 (2) 直接同时限制 $\sigma_\beta$ 的上下支撑。

取两荷的非负单位向量 $f,g$，可取严格正底。令 $Y\ge0$ 为[真壁的共同热板 (1)–(2)](sandwich.md#两端实现和三个代价)，选择荷及槽序使右槽为 $f$、左槽为 $g$。写原格真面非负代表为 $f',g'$。固定热距 $l$，在每格取权
$$
    g'(\Pi_{-l})\,Y\, f'(\Pi_l)\,dP .                              \tag{4}
$$
按上引 (2) 先取原格极限，再把实现误差 $\epsilon$ 和指数余量 $\eta$ 送到零，总质量趋于
$$
                       c=\langle g,B_l^\tau f\rangle>0 ,
$$
末式用[正底板在每荷的严格正性 (1)](../fixed/fusion.md#结论)。不同精度的 $f,g$ 均在当次共用单位上读取。

(4) 下 $\lambda(f')$ 的边缘趋于 $c\,\sigma_\alpha$。事实上给定 $\Pi_l$ 后另一端预测为 $B_l(Y)^*g'$，在原格二阶超积中距物理向量 $h=(B_l^\tau)^*g\in\mathcal K_\alpha$ 至多 $\epsilon$。对任一模至多一的连续 $\varphi$ 有
$$
          \lim P[f'h'\varphi(\lambda(f'))]
                            =\langle h,f\rangle\int\varphi\,d\sigma_\alpha
                                                                    \tag{5}
$$
对实非负代表先证即可。以 $f'+h'$ 代入 (1) 并展开，$f'^2$ 项可把 $\lambda(f'+h')$ 换为 $\lambda(f')$，因为在 $h'>e^{\delta L}f'$ 上，$f'^2$ 质量至多 $e^{-2\delta L}P h'^2$，其它部分对数差至多 $\delta+o(1)$。$h'^2$ 对称。交叉项同样换为 $\lambda(f')$，原坏集用 Cauchy。这给 (5)，只须先固定 $\delta$ 再令其趋零。替换 $B_l(Y)^*g'$ 为 $h'$ 用二阶误差。另一边用非伴随式得到 $c\,\sigma_\beta$。这一步若只有压缩矩阵元收敛，未必能换掉高度测试后的真实向量。

在 (4) 下记 $s_n=\lambda(f')$，$t_n=\lambda(g')$。若 $t_n>s_n+a_\tau+2\eta$，则逐格 $g'>e^{(a_\tau+2\eta)L}f'$。利用 $Y$ 的上确界，所留质量至多 $C e^{-\eta L}P g'^2$。相反方向同理。若 $s_n+t_n<b_\tau-2\eta$，逐格 $f'g'\le e^{(b_\tau-2\eta)L}$，利用 $P Y$ 的上界，质量也趋于零。故 (4) 归一后取任一联合极限即得 (2)。

## 一条有序的相乘链

同理，取任意有限列 $\alpha_0,\ldots,\alpha_m$，每一条增量 $\tau_j=\alpha_j-\alpha_{j-1}$ 均有有限高度。存在这些 $\sigma_{\alpha_j}$ 的一份联合实现，在每对相邻槽都同时有 (2)。可按双槽耦合逐步给定前一槽采样。更直接地，用[有限批共同热板](sandwich.md)按时间顺序插入各个 $Y_j$，以最左、最右两荷的正底为端点。每一中间面两端预测在二阶中分别逼近相应荷内两根严格正向量，因为每步有共同二阶上界及 (2) 的实现误差，固定总步数用望远镜。以两预测中的任一根物理代表读取 $\lambda$，由 (5) 得相应边缘律。用真实预测本身读取也一样，二阶小误差给乘积一阶小误差，对数测试另在一个代表超过另一代表两倍处用 Cauchy 及二阶差。比较相邻槽时，各取从外侧到本槽的预测，便回到 (4) 的估计。这里允许首尾同荷，但没有令这两个时间端的标记逐样本相等。
