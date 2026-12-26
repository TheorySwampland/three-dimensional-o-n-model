# 在周期图的窄层撤去磁场后逐轴倍增

研究推导，待复核。三维最近邻，任意固定有限 $N\ge2$，$\beta$ 在正紧区间。$L\ge4$ 为任意偶边长，$V=L^3$。记 $p_L(h)$ 为每点周期压强，$p(h)$ 为体压强，$h$ 乘第一分量之和直接加在指数中。写
$$
      P_L(h)=p_L(h)-p_L(0),\qquad P(h)=p(h)-p(0),\qquad
      D=D_N(L)=
         \begin{cases}
                  1,&2\le N\le4,\\
                  \log^2(2+L),&N\ge5 .
         \end{cases}
$$
以下估计无须磁化正下界。关键是在三轴的周期薄层中同时去掉一个很小比例的场，并保留这个周期一直作倍增。

## 全温度的实场

对 $0\le h\le1$，
$$
 \boxed{\quad
       -C D/L^2\ \le\ P_L(h)-P(h)
                \ \le\ C\left(D/L^2+\sqrt{D P(h)}/L\right).
       \quad}                                                       \tag{1}
$$
若 $L\sqrt{P(h)/D}\to\infty$，也有 $P_L(h)/P(h)\to1$ 与 $M_L(h)/M(h)\to1$，其中 $M_L=P_L'$、$M=P'$。后一结论允许场与温度均变化。特别在 $\beta\in\mathcal D_N$，由[弱场下界](../disorder/average.md)，只需 $h/(D/L^2)^{11/16}\to\infty$。

## 穿面时保留两块无场区域

固定 $1\le w\le c_0L$，$w$ 为整数，$c_0$ 充分小。把任何一个坐标到 $(L/2)\mathbb Z$ 的距离至多 $w$ 的点上的场改成零，其余不变。改图的每点压强记作 $\widetilde p$，在原立方环面上写 $\widetilde p_L$。由场的凸性和原图平移不变性，
$$
         0\le p_L(h)-\widetilde p_L
                 \le C(w/L)\,hM_L(h)\le C'(w/L) P_L(h).
                                                                    \tag{2}
$$
非负性由同向场下各点均值非负，给定其它分量后即为非负场铁磁符号图。最后一步用 $M_L(h)/h$ 随 $h$ 不增，见[正根的谱表示](window.md#零频的大小)。

在保持该场表周期不变的条件下，取三个边长 $n,m,l$ 均为 $L$ 的二次幂倍数，$n\le m,l\le2n$，只把第一个方向从 $n$ 变成 $2n$。以 $A=ml$ 记截面积，$Z_n,Z_{2n}$ 为同一截面下的总配分。则
$$
         0\le\log Z_n-\tfrac12\log Z_{2n}
                                  \le C A D_N(L)/w.                 \tag{3}
$$

为证此式，记 $B,C$ 是时间 $0,n/2$ 的整层。两侧的半环作用由反射互换。令 $K(x,y)$ 为固定两层自旋后的半环振幅，其中端层内键各计一半，基准测度为层上独立球面律。则 $Z_n=\|K\|_{\rm HS}^2$、$Z_{2n}=\operatorname{Tr}(K K^*)^2$，并且两层联合密度为 $K^2/Z_n$。故只要它和某个乘积概率的 Hellinger 亲和度至少是 $\exp(-C A D_N(L)/w)$，就有 (3)。确实亲和度至多 $\|K\|/\sqrt{Z_n}$，而 $\|K\|^4\le Z_{2n}\le Z_n^2$。这里允许 $K$ 本身不对称。

## 共同场轴先积分再固定

把所有尚有磁场的点连到同一个额外单位球面自旋，边强 $h$。先不固定它，整张图是零场铁磁图。记两层联合律为 $\overline\gamma$。由于 $B,C$ 的宽度 $w$ 邻域均无任何新边，仍有如下亲和度下界，对某个乘积概率 $q=q_B\otimes q_C$，
$$
                  \mathsf A(\overline\gamma,q)
                         \ge\exp(-C A D_N(L)/w).
$$
说明所用的零场输入及其几何范围。

* $N=3,4$，直接用[两块内带的亲和度](../../../ising-to-o-n/work/continuity/charge-reflect.md)。取两层各自厚 $w$ 的邻域之并，外接图可以任意，故允许这一共同新点。在各邻域中取中层和端层，转角作线性插值的两笔能量都为 $O(A/w)$。乘积参考是去掉两邻域以外图后两层的边缘。
* $N=2$ 或 $N\ge5$，用[两层互信息证明](../../../ising-to-o-n/work/continuity/heat-cost.md)中[两带联合密度的乘积上界](../../../ising-to-o-n/work/ising-ii/prism/joint.md)。其中各个隔离面全部取在上述 $w$ 邻域内，依次留出固定比例宽度。每个隔离面面积 $O(A)$，各次转角代价 $O(A/w)$，投影的场强积分至 $w^2$ 付 $\log^2(2+w)$，$N=2$ 由[直接圆周扭转](../../../ising-to-o-n/work/ising-ii/annulus/twist.md)不付对数。因此联合密度相对某个乘积参考至多 $\exp(C A D_N(L)/w)$，足够得到上述亲和度。这里不要求额外点的度有界，因为只在原格内的隔离面加钉扎场。
* 有限小的 $w$ 也可直接用有界的跨面作用，删除接触两层的 $O(A)$ 条边，代价 $O(A)$。

设把额外点固定到方向 $v$ 后的两层联合密度为 $\gamma_v$，则 $\overline\gamma=\int\gamma_v\,d\sigma(v)$，且各 $\gamma_v$ 由旋转互换。取球面上的 $(nA)^{-1}$ 网格，点数至多 $(C n A)^N$。若 $v$ 离网格点 $v_b$ 至多 $(nA)^{-1}$，则 $\gamma_v\le e^2\gamma_{v_b}$，因为场的总改动模至多一。故
$$
            \mathsf A(\overline\gamma,q)
                      \le e\sum_b\mathsf A(\gamma_{v_b},q).
$$
取右边最大的一项，网格多付的对数损失 $O(\log(2n))$ 由 $A/w$ 吸收，再把该方向和对应乘积参考一同旋到第一轴。所得亲和度下界用于**真实固定场**，完成 (3)。

## 求和及磁化

三个方向轮流倍增时，始终用原周期的同一张窄层表。把 (3) 除以 $nA$ 后作几何求和得
$$
                 \widetilde p_L\le p(h)+ C D/(wL),
$$
因为任意一步的周期场压强都至多为同盒齐次场压强。另一方面未改图有 $p_L(h)\ge p(h)$，以及[零场热迹界](../../../ising-to-o-n/work/continuity/charge-reflect.md)给的 $0\le p_L(0)-p(0)\le CD/L^2$。代入 (2) 得
$$
        -C D/L^2\le P_L-P\le C(w/L)P_L+C D/(wL).
$$
取 $w$ 与 $\min(c_0L,\sqrt{D/P})$ 同阶，取整并在 $P=0$ 时只用第一项，得 (1)。有界的 $L$ 另放大常数。

对实场导数，$M(h)/h$ 不增且 $M(h)$ 不减，故在 $[(1-\varepsilon)h,(1+\varepsilon)h]$ 内，$M$ 的相对变化至多 $\varepsilon$。以两侧割线夹住 $M_L(h)$，再用 $hM/2\le P\le hM$ 与 (1)，得到
$$
       |M_L/M-1|\le C\left[\varepsilon+
              \frac1\varepsilon\left(\frac{D}{L^2P}
                       +\frac{\sqrt D}{L\sqrt P}\right)\right] .
$$
这里 $0<\varepsilon\le1/2$，$P$ 取在 $h$，(1) 的实场上限可放大为二。即得所述极限。

## 零磁化点的整盒磁矩和根数

设 $P(h)\le C h^{1+\alpha}$，$0<h\le1$，$0<\alpha\le1$。在 $m_*=0$ 的任一温度，可取[弱场幂次](../sampling/sparse.md)所列的 $\alpha$。置
$$
            h_*=(D/L^2)^{1/(1+\alpha)},\qquad u_L=h_*^\alpha.
$$
由 (1) 和 $P_L$ 的凸性，
$$
       P_L(h)\le
         \begin{cases}
             C u_L h,&0\le h\le h_*,\\
             C h^{1+\alpha},&h_*\le h\le1.
         \end{cases}                                                 \tag{4}
$$
令 $r_{a,L}$ 为第 $a$ 个正虚根模长，$\chi_L$ 为零场点积磁化率。由 Lee–Yang 的实偶乘积得
$$
 \boxed{\qquad
      \chi_L\le C V u_L^2,\qquad
      r_{a,L}\ge c\min\left\{1,\frac{a}{V u_L},
                                    (a/V)^{1/(1+\alpha)}\right\}.
       \qquad}                                                      \tag{5}
$$
确实若 $r=r_{a,L}\le1$，则 $P_L(r)\ge a(\log2)/V$，代入 (4) 得根的下界。特别 $r_{1,L}\ge c/(V u_L)$。在 $h=c'/(V u_L)\le\min(h_*,r_{1,L})$，由于每个 $\log(1+h^2/r_{j,L}^2)\ge h^2/(2 r_{j,L}^2)$，有 $P_L(h)\ge h^2\chi_L/(4N)$，与 (4) 比较即得磁化率的上界。

同一比较还给零场磁窗的尾。写 $\bar s$ 为周期盒平均，则对固定充分大的 $C_0$，
$$
             \Pr_0(|\bar s|\ge x)
                  \le C\exp[-c V x^{1+1/\alpha}]
                    \qquad(C_0 u_L\le x\le1).
$$
只需选有限个方向，以 $h=c_1 x^{1/\alpha}$ 用 (4) 第二段作 Chernoff 界。先取 $c_1$ 小，再取 $C_0$ 大使 $h\ge h_*$ 即可。
