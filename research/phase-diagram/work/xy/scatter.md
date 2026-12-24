# 每条真空圈至多碰一个远点，取走这些圈后的一荷却耗尽

研究推导，待复核。取三维最近邻零场 XY 自由态，$\beta_\chi\le\beta\le\beta_c$。以 $G,K$ 记全格普通点积和二荷点积。无源有向流逐点均匀作入出配对，把每点一个单位分给所有配对段及一份余量，分拆用参数全一的 Dirichlet，记第 $\gamma$ 条圈在 $v$ 的总时间为 $T_{\gamma v}$。无穷圈的概率为零，见[中点条件核中所用的圈尾](kernel.md#条件混合)。另取一份[普通单臂](../../../ising-to-o-n/work/xy-threshold/arm.md)，根为 $x$，其实际时间记为 $T_v$，一访概率 $A(v-x)=2\mathbb E_x T_v$。两种图的抽样互相独立。

## 结论

存在确定性表 $q_v\in[0,1]$，只依赖温度，满足
$$
       q_v\le C(1+|v|)^{-3/2},\qquad
                 \sum_{v,w} q_v q_w K(v-w)<\infty ,                 \tag{1}
$$
距离用最大范数。在每个点独立以概率 $q_v$ 选入 $D$，选择与图独立。则对几乎每份固定 $D$ 同时成立以下结论。

* $\sum_{v\ne w\in D} K(v-w)<\infty$。无源图中几乎必然只有有限多个不同点对 $v,w\in D$ 曾在同一条闭迹上出现。
* 对每个 $x$，普通单臂几乎必然有 $\sum_{v\in D} T_v=\infty$。
* 令 $D_m=D\setminus Q_m$，取走**无源图**中所有接触 $D_m$ 的正长度闭迹，并保留每点的**全部余量**。所得平方半径
  $$
       s_v^{(m)}=
          1-\sum_{\gamma:\,V(\gamma)\cap D_m\ne\varnothing} T_{\gamma v}
  $$
  逐点严格正，而且
  $$
           \boxed{\qquad
                \Lambda_x(\sqrt{s^{(m)}})=0
                  \quad\text{几乎必然，对全部 }m,x .
            \qquad}                                                  \tag{2}
  $$
  此处 $V(\gamma)$ 为该圈访问的顶点集。以下记 $T_{v0}$ 为原余量。

$\Lambda_x(p)$ 采用[有限处削弱的包络](../../../ising-to-o-n/work/xy-threshold/dormant/envelope.md)，即先只在任意有限窗把边强改成 $\beta p_vp_w$，用改图的 $G(x,b)$ 除以原图同一二点，送远端 $b$ 趋于无穷，再对有限窗取下确界。它在 $p$ 增大时不减。

若假设 $\beta_\chi<\beta_c$，则其间几乎每个 $\beta$ 上，另有
$$
               \Lambda_x(\mathbf1_{D_m^c})\longrightarrow1
                           \qquad(m\to\infty)                        \tag{3}
$$
几乎必然对全部 $x$ 成立。这由[整星删除 (2)](../../../ising-to-o-n/work/xy-threshold/dormant/sprinkle.md#结果)直接得到，先在各根用确定性的径向强度 $\min(1,C(1+r)^{-3/2})$，只需对正整数 $C$ 同取满测集，再用同一组随机数耦合。因此在这个假设下，**完全删去所选点本身**与**只取走接触这些点的原真空圈**有不同的结果。

## 选点率

用[驻留时间下的线性检测](../../../ising-to-o-n/work/xy-threshold/dormant/linear.md#结论)，取报告强度为一，$U_v=\cos 2\theta_v$。存在非负有限支撑表 $b^{(j)}$，各支撑互不相交且趋远，满足
$$
   \left\|\sum_v b^{(j)}_v U_v\right\|_{L^2(\mu)}\le 2^{-j},\qquad
   \left\|\sum_v b^{(j)}_v U_v-1\right\|_{L^2(\eta_x^X)}
                                  \le 2^{-j}\quad (x\in Q_j).
                                                                    \tag{4}
$$
这里 $\mu$ 为真空，$\eta_x^X$ 为第一色单源振幅律。确实先按所引检测定理选报告的线性组合，再给定振幅取均值并用 Jensen。利用[单臂时间和剩余真空 (4)](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#从完整单臂留下的真空读取奇矩)，给定单臂时 $U_v$ 的平均为 $T_v$。故 (4) 的第二式对 $U_v$ 换成 $T_v$ 和普通单臂的概率律同样成立。

这里核对第一式之外需要的逐点大小。所引证明取 $r_i=2^i$，$S_i=(r_i/4)e_1+Q_{\lfloor r_i/64\rfloor}$，$a_i=A(r_i e_1)$，$Y_i=\sum_{Q_{r_i}} K$。在[完成检测](../../../ising-to-o-n/work/xy-threshold/dormant/hardy.md#完成检测)的每个有限段中，$S_i$ 上系数至多为
$$
    C \frac{r_i^3a_i^2}{Y_i}
        \left(\sum_{S_i} A\right)^{-1}
         \le C\frac{a_i}{Y_i}\le C r_i^{-3/2}.
$$
确实段内归一化分母至少一，$Y_i\gtrsim r_i^3 a_i^2$ 且 $Y_i\ge1$。不同段的有限凸组合仍有这一逐点上界。取尾部组合可以使支撑互不交且 $b^{(j)}_v\le1$。设置 $q_v=\sum_j b^{(j)}_v$，用 $\mu(U_vU_w)=K(v-w)/2$ 及 (4) 的第一式得到 (1)。对每个根，第二式及 Borel–Cantelli 给出 $\sum_v q_v T_v=\infty$ 几乎必然。

条件于这样的单臂后，
$$
         \mathbb E_D \exp\!\left(-\sum_{v\in D}T_v\right)
                   =\prod_v [1-q_v(1-e^{-T_v})]=0 ,
$$
因为 $0\le T_v\le1$。用 Fubini 并对各根同时选取 $D$。而 (1) 保证几乎每份 $D$ 的异点对费用有限。按[同一条闭迹触及两点 (6)](tag.md#任意多次标记的成对费用)，无源图中这样的同圈点对数期望有限。有限图到全格只需先限制在有限步内实现同圈再放宽。前两项结论得证。

## 只取正长度的圈

先在有限图一般平方半径 $r$ 上工作。下标 $r$ 指实际键强为 $\beta\sqrt{r_i r_j}$。把每点的时间按相应 $r_v$ 分给各次访问和余量。记
$$
        L_v=\sum_\gamma T_{\gamma v}=r_v-T_{v0},
              \qquad l_v(r)=\mathbb E_r L_v .
$$
则 $0\le l_v(r)\le r_v$，并且对 $0<r\le\mathbf1$，
$$
                         l_v(r)\le r_v\,l_v(\mathbf1).
                                                                    \tag{5}
$$
事实上固定该点的配对段数 $d_v$，余量平均为 $r_v/(d_v+1)$，从而
$$
           1-l_v(r)/r_v
                 =\int_0^1 Z(r^{v,t})/Z(r)\,dt ,
$$
其中 $r^{v,t}$ 只在 $v$ 将半径平方乘 $t$。把全部键强增大，分子与分母保持这一固定比例的削弱，配分比只降不升。逐键对比值求对数导数，分子给出较小图点积乘一个至多为一的因子，分母给出较大图点积，用 Ginibre 即知。这证得 (5)。

对任意有限点集 $S$ 有
$$
  \mathcal W_r(S):=
      \mathbb E_r
       \sum_{(\gamma_v:v\in S)\ {\rm 两两不同}}
                      \prod_{v\in S} T_{\gamma_v v}
              \ \le\ \prod_{v\in S} l_v(r).                         \tag{6}
$$
理由是可把每一条所选圈按时间标记打开，得到从 $v$ 到 $v$ 的**正长度**根路，按任意次序取出。在每一步，把已取走的时间扣除以后，余下的真空按当前平方半径计算。该式是[时间标记的变换式 (4)](../erosion/mark.md#只读原来的未标闭迹)在不选余量项时的系数等式。直接看 Laplace 变换，每条根路用 $R_{vv}-1/t_v$，余下真空用 $1/\det M$。逐圈的配分比相消，单步总质量就是当前的 $l_v$。该值不超过初始的 $l_v(r)$，由 (5) 的同一证明把 $\mathbf1$ 换成 $r$ 即得。空集的 $\mathcal W$ 取一。

这还给出真空中的逐对上界
$$
           \operatorname{Cov}(L_v,L_w)
                   \le \mathbb E\sum_\gamma T_{\gamma v}T_{\gamma w}
                   =\tfrac12 K(v-w)\qquad(v\ne w).
                                                                    \tag{7}
$$
取 $r=\mathbf1$。异圈部分由 (6) 控制，同圈部分正是[两枚标记 (4)](tag.md#一点和两点)中的失败概率。上界送至全格只需要固定两点的时间与配对局部收敛。对角直接用一。

## 同一批圈的度量改变

初始 $r=\mathbf1$。给定普通真空图及时间，另作如下选圈。在每个 $v$ 独立选择，选其所过的圈 $\gamma$ 的概率为
$$
                 \frac{q_v T_{\gamma v}}{1+q_v L_v},
$$
余下概率什么都不选。每点的总选取概率不超过 $q_v$，故可先用与图独立的均匀数产生上述 $D$，同时使实际选圈点集总是包含于 $D$。同时点名的圈只扣一次。对有限窗 $E$，只看 $v\in E$ 所选的圈，令 $\mathcal B_E$ 为它们没有重复的事件，$p(E)$ 为只扣去这些圈后的半径。所有余量一律保留。记
$$
                   Z_E^*=\prod_{v\in E} (1+q_v L_v)e^{-q_v l_v(\mathbf1)} .
$$
在有限图上，给 $a,b$ 取普通开迹，归一后的时间表为 $T$，其期望记 $\mathbb E^{ab}$。则
$$
 \boxed{\quad
    \mathbb E\left[Z_E^*\,\mathbf1_{\mathcal B_E}\,
          \frac{p_a(E)p_b(E)G^{p(E)}(a,b)}{G(a,b)}\right]
             \le
         \mathbb E^{ab}\exp\left(-\sum_{v\in E} q_v l_v(\mathbf1)T_v\right).
 \quad}                                                             \tag{8}
$$
事实上在左边展开实际选择点集 $S\subset E$，所有 $1+q_v L_v$ 的分母被约掉。将选中的各条正长度圈先取走，在余图中读普通开迹，正好给左边的带端点因子。反过来可先取普通开迹，再在余图 $r=\mathbf1-T$ 上作 (6) 中的选圈积分。两种次序的逐路配分比相消，或者在 Laplace 变换中给同一组正长度根路另乘 $R_{ab}$，故左边恰等于
$$
       \mathbb E^{ab}\left[
          \exp\left(-\sum_{v\in E} q_v l_v(\mathbf1)\right)
                   \sum_{S\subset E}\mathcal W_{\mathbf1-T}(S)
                                        \prod_{v\in S} q_v\right].
$$
由 (5)–(6)，和式至多为 $\prod_{v\in E}[1+q_v(1-T_v)l_v(\mathbf1)]$，即证 (8)。

## 放开位置

送有限自由盒至全格，先固定 $E,a,b$。左边所需的各条圈几乎必然有限，可先取有限步事件再放宽截断。有限处的改图二点在零场由原角律的有界局部密度比传递。在右边只留普通开迹任意固定长度前缀的时间作上界。再固定 $a=x$，令 $b$ 远去。每张 $p(E)$ 都只有有限个位置改变，全格二点比至多一。由有界收敛及[固定前缀极限](../../../ising-to-o-n/work/xy-threshold/arm.md#条件于任何有限前缀)，再放开前缀，得到
$$
       \mathbb E\left[Z_E^*\,\mathbf1_{\mathcal B_E}
                      p_x(E)\Lambda_x(p(E))\right]
                    \le \mathbb E_x \exp\left(-l\sum_{v\in E}q_v T_v\right),
                                                                    \tag{9}
$$
其中 $l=l_v(\mathbf1)>0$ 与位置无关。式 (5) 证明中的配分比已经给出严格性，因为至少有一条入射键的强度为正。

固定 $m$，使 $E$ 递增穷竭 $Q_m^c$。右边由选点率的证明趋零。左边
$$
             \log Z_E^*=\sum_{v\in E}q_v(L_v-l)
                  +\sum_{v\in E}[\log(1+q_v L_v)-q_v L_v].
$$
第一项由 (1)、(7) 在 $L^2$ 中收敛，第二项由 $\sum q_v^2<\infty$ 绝对收敛。因此可取子列使 $Z_E^*$ 几乎必然趋于严格正的极限。没有要求其所有正次幂一致可积。

在整个 $Q_m^c$ 的选圈没有重复的事件上，(9) 左边可向下保留
$\sqrt{s_x^{(m)}}\,\Lambda_x(\sqrt{s^{(m)}})$ 乘相应的权及事件指示，因为所选正长度圈只是接触 $D_m$ 的圈的一部分。Fatou 给出该乘积的期望为零，且 $\sqrt{s_x^{(m)}}$ 至少为原余量的平方根，严格正。几乎必然对所有足够大的 $m$，任一真空圈都至多访问 $D_m$ 中的一个点，故没有重复。这样即得 (2) 对所有足够大的 $m$ 成立，其余 $m$ 用单调性。最后对根取可数交并用 Fubini，即可将 $D$ 先固定。

这一证明只用部分接触圈，并全程保留空位时间。它表明真空中不同所选位置之间极少发生同圈，仍不妨碍这些位置所见的圈合在一起耗尽普通单臂。尚未把温度预算扩展到这批依赖真空图的删圈。

## 保留下来的磁窗和每个根的磁化率

还能要求同一张图上保留每个根的无穷磁化率。给定任意正函数 $b(R)\to0$，可在取 (4) 的有限凸组合时使支持段间距充分大，令 $p^{(m)}=\sqrt{s^{(m)}}$，则几乎必然对全部 $m,x$，
$$
   \boxed{\qquad
     \limsup_{R\to\infty}
       \frac{\sum_{y\in x+Q_R} p_x^{(m)}p_y^{(m)}
                         G^{p^{(m)}}(x,y)}
            {b(R)\sum_{y\in Q_R} G(0,y)}
                    =\infty .
     \qquad}                                                        \tag{10}
$$
这里无穷改图的二点 $G^p$ 总取自由极限。取 $b(R)$ 下降足够慢，例如 $b(R)=(1+\sum_{y\in Q_R}G(0,y))^{-1/2}$，即得无穷磁化率。

具体地，选完前 $j$ 段，只删去接触这批已选点的圈，保留余量。几乎必然只在有限处改动，且半径严格正。由[有限正削弱不改变耗尽与否](../../../ising-to-o-n/work/embedding/association/tail-cost.md#耗尽次序)，$\Lambda_x>0$。故以当前图代入 (10) 的商，在任意固定根处随 $R\to\infty$ 趋于无穷。这里用原图的行和发散，见[驻留时间下的盒和](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#结论)及 $K\le G^2$。选定确定半径 $R_j\to\infty$，使同时对 $x\in Q_j$ 商都大于 $2j$ 的概率至少为 $1-2^{-j}$。再取更大的确定自由盒 $U_j$，让以这个有限盒代替当前全格图计算时，所有这些商仍大于 $j$ 的概率至少为 $1-2^{1-j}$。这只须逐样本的自由穷竭单调收敛。

使后续所有候选点都在足够大的确定盒外，则概率至少为 $1-2^{-j}$ 时，没有任何访问 $U_j$ 的真空圈能碰到它们。这由原图上触及有限集的圈全部有限即得，不要求圈和先前动作独立。按这个要求再选第 $j+1$ 段，(4) 允许指定任意有限的内窗。这样反复选，Borel–Cantelli 保证最后全图在 $R_j$ 的下界，因改图在有限盒上的自由核仍给全格下界。只取走接触 $D_m$ 的圈只会提高二点和半径，因而 (10) 成立。

对上述所有选点表，不要求段间距的额外选择，还有一个对任意确定性非负有限窗 $f$ 的统一估计。写
$$
        q'_v=q_v\mathbf1_{\{v\notin Q_m\}},\qquad
        \epsilon_m=\Big(\sum_{v,w}q'_v q'_w K(v-w)\Big)^{1/2},
        \quad S_f=\sum_{a,b} f_a f_b G(a,b).
$$
那么
$$
   0\le S_f-\mathbb E\sum_{a,b}f_a f_b p_a^{(m)}p_b^{(m)}
                                   G^{p^{(m)}}(a,b)
                  \le\sqrt{2}\,\epsilon_m S_f,\qquad
                    \epsilon_m\longrightarrow0 .                  \tag{11}
$$
为证，先固定一个有限的 $D'\subset D_m$，取走触及 $D'$ 的整圈，并多把 $D'$ 上余量取尽。则余图的带半径二点对真空图的平均恰为原图开迹从 $a$ 到 $b$ 且避开 $D'$ 的质量。直接按是否触及 $D'$ 把所有正长度圈分成两组。在平方半径 Laplace 变换中，未触该集的部分只用补集上的行列式倒数，连同余下的空位时间，$D'$ 上的空位始终属于第一组。在未触部分插入一条开迹，正好乘上删去 $D'$ 后的 $R_{ab}$，即所述避开质量。也可逐圈展开后调换开迹和已取走圈的读取次序。负载两端若有一端在 $D'$，两侧都为零。

因此在有限自由盒中先对 $D'$ 用候选集内的独立选点，放回余量后，带半径二点的平均损失至多
$$
                    \sum_v q'_v \langle u_v^2\bar u_a\bar u_b\rangle .
$$
这里用[开迹命中率](tag.md#一点和两点)。按 $f_a f_b$ 求和，在原角上 Cauchy，第一因子是 $\sum q'_v u_v^2$ 的二阶范数，第二因子是 $\sum f_a u_a$ 的四阶范数的平方。由 Ginibre 和[普通四点配对](../../../ising-to-o-n/work/switch/identity.md)分别至多 $\epsilon_m$ 和 $\sqrt2 S_f$。固定候选集送自由盒至全格，再令候选集穷竭盒外。改图二点的递减极限确为最后改图的自由二点，可用[确定性不均匀图的极限](../../../ising-to-o-n/work/xy-threshold/remaining.md#确定的不均匀削弱)，因为各图都由同一零磁化参考态支配。于是得 (11)。这里期望同时平均选点与真空圈，不能由此对样本自选的 $f$ 使用相同误差。
