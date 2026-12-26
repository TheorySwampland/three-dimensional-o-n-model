# 在首达以后才挑出的点上回读早段变差

**研究推导，待复核。** 在[真面前的加权变差](../arrival/frontcost.md)中，读到某个时刻之前的最高层可能已非常靠近后来的首达层。下面不要求平直分隔，也不需要以前的最高层离候选点有间隙。把所有将来真访的点一起放到同一份**初始**角图上，得到逐距离档的上界。代价从空带的负幂改为限制在真实步迹上的初图磁核之和。

## 当前表与实际访问

任一有限零场铁磁球面图，$N=3,4$，初始平方半径为一，$J_{ij}$ 非负，对称，对角为零，行和有界。取非负窗 $w,f$。按[实际时间](../traceaxis/active.md#普通链的绝对时间)从 $w$ 到 $f$ 取一条普通桥，保留未归一质量。写 $F_q(i,j)=\langle z_i\bar z_j\rangle_q$，$z$ 含实际半径，总质量为 $F_{\mathbf1}(w,f)$。记 $I_t=i$ 为当前占用点，$\tau$ 为总时长，$q_t$ 为扣完 $[0,t)$ 的平方半径，$h_t=F_{q_t}(i,f)$。在时刻 $t$ 的资料知道起点和截至 $t$ 的步列与实际时间，不预读未来路或终点。后段从当前点按 $q_t$ 启动，质量除以 $h_t$。这里在停留中切开，按 $dt$ 积分，故只用[一访 (5)](../traceaxis/active.md#普通链的绝对时间)的切口意义。写
$$
            T_y^+(t)=\int_t^\tau\mathbf1_{\{I_s=y\}}\,ds,\qquad
            T_y=T_y^+(0),\qquad \widetilde T_y=-\log(1-T_y).
$$

另用同一条物理桥的[平面染色](../traceaxis/color.md#一份公共的底层测度)。先抽原图的平面平方振幅 $a$，给定后按含实际半径的条件 XY 角图取 $w\to f$ 的未归一普通桥。记联合测度为 $\Pi$。忘记 $a$ 正好是原桥 $\mu$。写
$$
       a_t=a-(\mathbf 1-q_t),\qquad
       A_{iy}=G_a(i,y),\qquad
       D_i(f)=f_i+\tfrac12\sum_j J_{ij}G_a(j,f) .
$$
$G_a$ 是条件角二点，同样含实际半径。$a_t$ 是扣完同一段以后的角表，定义中的 $A,D$ 则只用 $a$。

对每个 $y$ 和 $t<\tau$，允许选 $0\le H_t(y)\le1$，可以依赖整条物理桥及最后的实际终点，只要求 $H_t(y)=0$ 除非 $T_y^+(t)>0$。另取任意非负的当前资料可测权 $b_t(y)$。则有
$$
 \boxed{\begin{aligned}
 &\int d\mu\int_0^\tau\sum_y
     b_t(y) H_t(y)\,\frac{q_t(y)q_t(i)}{h_t}
                  \left|\frac d{dt}F_{q_t}(y,f)\right|dt\\
 &\hspace{14mm}\le C\int d\Pi\int_0^\tau\frac{dt}{q_t(i)}
                      \sum_y b_t(y) A_{iy}\,T_y^+(t).
 \end{aligned}}                                                       \tag{1}
$$
第二个版本在左边**删去** $q_t(i)/h_t$，右边被积式相应乘 $D_i(f)$。若 $y$ 是未来某层的首次进入点且在 $t$ 时未到过，则 $q_t(y)=1$。允许高度按路径重选，或者保留每一层的首达点。

## 先在当前图计费

固定一份切口资料，写 $q=q_t$、$h=h_t$、$\alpha=N/2$。由[双向半径导数](../traceaxis/slope.md#普通两点和一枚标记)及同号两腿比较，
$$
      \frac{q_i}{h}|\partial_{q_i}F_q(y,f)|
        \le\frac{C}{q_i h}\langle z_y z_f\bar z_i^2\rangle_q
        \le\frac{C'}{q_i} F_q(i,y).                                \tag{2}
$$
第二步可用[一访](../traceaxis/active.md#一访的矩阵)中固定一列负源的实稳定逼近，对 $y,f$ 两根正列作混合对数导数。用 Rayleigh 逐项非正，不只用对数 Hessian 的矩阵序。另由[实际时间密度](../traceaxis/active.md#普通链的绝对时间)在第一次停留后分解，
$$
          h/q_i \le f_i+\tfrac12\sum_j J_{ij}F_q(j,f).             \tag{3}
$$
确实首次停留时长至多 $q_i$，削弱后配分及乘配分的二点都不增，因各次边展开非负，$\alpha-1\ge0$。

后段在其给定的当前图上走一条普通桥。用[钉点的时间分配](../reconnect/pin.md#真实时间在钉点的分配)，在后段访问 $y$ 时，后段在那里的总时间除以 $q_y$ 的条件律是 $\operatorname{Beta}(1,\alpha)$。给定平方半径不相等时只需把每点的半径乘入边强及端腿，停留时间除以该点平方半径。特别
$$
      q_y\mathbb E[H_t(y)\mid\mathcal F_t]
                 \le(\alpha+1)\mathbb E[T_y^+(t)\mid\mathcal F_t].
                                                                    \tag{4}
$$
这里没有在给定最终筛选以后使用 Beta 律，只把筛选放大为访问指示。

## 将后段和探针放在同一张角表

用 $\rho_q$ 表未插端腿时的平面平方振幅律，记其变量为 $r$。定义
$$
          B_y(r)=\int T_y\,d\mu_{if}^r
                 =\tfrac12\langle z_i z_f\bar z_y^2\rangle_{2,r} .
$$
这里积分使用条件角桥。按两块卷积，
$$
    F_q(i,y)=\mathbb E_{\rho_q}G_r(i,y),\qquad
    h\,\mathbb E[T_y^+(t)\mid\mathcal F_t]=\mathbb E_{\rho_q}B_y(r).
$$
关键在于这两式右边都是先按**无源**的 $\rho_q$ 平均。[振幅格条件](../amplitude/tilt.md)在 $N=3,4$ 保证此律正关联，因为两块维数均不超过二，缩放过的边强仍非负。给定 $r$ 时圆周 Ginibre 给 $G_r(i,y),B_y(r)$ 以及 $D_i(f;r)=f_i+\sum_j J_{ij}G_r(j,f)/2$ 均关于 $r$ 递增。因此
$$
    F_q(i,y)\mathbb E[T_y^+(t)\mid\mathcal F_t]
         \le h^{-1}\mathbb E_{\rho_q}[G_r(i,y)B_y(r)].               \tag{5}
$$
左边再乘 $h/q_i$ 时，右边期望内添 $D_i(f;r)$ 即可，由 (3) 及同样的正关联。

在 $\Pi$ 下，给定上述物理前缀，$(a_t,\text{后段})$ 的律恰为
$$
                   h^{-1}\rho_q(dr)\,d\mu^r_{if}.
$$
这可在[两块卷积](../traceaxis/color.md#一份公共的底层测度)中先消去前缀。故 (5) 右端恰是 $G_{a_t}(i,y)T_y^+(t)$ 的条件期望。最后逐份用 $a_t\le a$ 和角图单调性，将出现的各份磁核同时放大到初始表。连用 (2)、(4)、(5)，再对切口积分，得到 (1) 及第二个版本。

## 首达平均所需的行和

在三维最近邻临界模型中，一座边长 $L$ 的格盒 $Q$ 内每个高度至多选一个未来首达点 $y$，允许在整条桥穿越这批层以前已有多次靠近。取 $b_t(y)$ 限制 $y\in Q$ 和 $L\le |I_t-y|_\infty<2L$。令 $Q'$ 为同心五倍盒、$\mathcal V$ 为整桥去重迹。只在 $t$ 早于该点首达时使用 $H_t(y)$，左边可省去 $q_t(y)$。对高度取每层 $1/L$ 的权，则 (1) 右端至多
$$
         \boxed{\quad
           \frac C L\int
             \sum_{\substack{i,y\in Q'\cap\mathcal V\\
                                  L\le |i-y|_\infty<2L}}
                       \widetilde T_i T_y A_{iy}\,d\Pi .
               \quad}                                               \tag{6}
$$
确实 $\int_0^\tau\mathbf1_{\{I_t=i\}}dt/q_t(i)=\widetilde T_i$。未加权变差则多乘 $D_i(f)$。若有确定的 $c>0$，相隔此距离的初图元素和为 $O(R^\epsilon L^{1-c})$，除任意负幂例外，则在 $L\ge R^\eta$ 上取固定充分小的 $\epsilon$ 可得这档的平均负幂。这里设窗的总权和桥总质量的倒数至多为固定多项式，按桥质量归一。对数时间的最大值在多项式盒内除任意负幂例外为 $O(\log R)$，尾积分用同一 Beta 律。先在偶周期图上作估计，其次在[端点的指定态](../../continuity/sphere.md)取热力学极限，最后取格距极限。

(6) 保留距离条件，不要求 $t$ 以前整段都离一张真面有 $L$ 的间隙。所需的初图元素和仍未取得。可接[位移交换子](../fock/jump.md)，它涉及两份初图行和及一份末图核。
