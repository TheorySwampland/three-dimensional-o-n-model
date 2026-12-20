# 易感率与自发磁化两侧的同一个局部系数

三维最近邻铁磁 XY，$s$ 为逆温度，$h$ 是指数中的齐次纵场。固定 $\beta\in[\beta_\chi,\beta_m]$，允许两个端点相同。对任意固定支撑上的有界实 Borel 读数 $F$，在温度 $\beta$ 的零场自由态取[一荷系数](separation.md#局部读数的两点与磁窗) $u_F,v_F$。以下为研究推导，尚待复核。

## 零场结论

取下列任一极限。

* 全格自由态，$s\uparrow\beta_\chi$，此时固定 $\beta=\beta_\chi$。
* 零场偶边长周期立方体，$L\to\infty$，同时 $s\to\beta$，无接近方向或速率限制。

以 $n$ 标记所选序列，$G_n(x)$ 表点积，$\chi_n=\sum_x G_n(x)$，和在各自整张图中计算。则 $\chi_n\to\infty$，并且
$$
 \boxed{\qquad
  \frac1{\chi_n}\sum_x
   \left|
    \operatorname{Cov}_n(F,H\circ\tau_x)
       -\tfrac12(u_Fu_H+v_Fv_H)G_n(x)
   \right|\longrightarrow0 .
 \qquad}                                                             \tag{1}
$$
对给定的两个支撑，收敛在上确界单位球上一致。特别这给出所有固定局部读数的易感率矩阵主项，允许在位移和中另乘任意模不超过一的权。周期盒还有对每个 $1\le k<\infty$ 的结论
$$
 \sup_{|b_x|\le1}\left\|
  \frac{\sum_x b_x
   [F\circ\tau_x-\mu_n F-u_F\cos\theta_x-v_F\sin\theta_x]}
          {\sqrt{L^3\chi_n}}\right\|_k\longrightarrow0 .              \tag{2}
$$

## 正场结论

在全格自由穷竭或 $L\to\infty$ 的偶周期盒，任取 $s\to\beta$，从任一侧接近，另取 $h\downarrow0$。在每张图、同一个 $s$ 上比较有场和无场两态，$M=\mu_{s,h}(\cos\theta_0)$。则
$$
 \boxed{\qquad
                  \frac{\mu_{s,h} F-\mu_{s,0} F}{M}
                            \longrightarrow u_F .
 \qquad}                                                             \tag{3}
$$
也可把 $F$ 换为任意固定角度共同旋转后的函数，从而读出另一分量。取全格自由极限中 $s>\beta_m$ 后再令 $h\downarrow0$，得到
$$
 \lim_{s\downarrow\beta_m}
          \frac{\mu_s^+ F-\mu_{s,0}F}{m(s)}=u_F(\beta_m).             \tag{4}
$$
这里 $\mu_s^+$ 是齐向边界的态。若能证明两个阈值相同，(1) 与 (4) 的端点系数即在两侧相同。本页并未先假设该等号。

## 以易感率抽取的远点

所用各态沿上述序列在固定局部连续读数上趋于 $\beta$ 的零场自由态。因为局部极限都是平移不变的 Gibbs 态，使用[平移不变态](../continuity/state.md)和[零磁化](../continuity/onset.md)。零场的 $\chi_n\to\infty$ 由非负性、固定有限和及极限易感率发散。普通格点距离在周期图取最短代表的最大范数。

以下先处理零场。以 $G_n(x)/\chi_n$ 抽一个随机点 $b_n$。对任意固定 $u$，
$$
 |b_n|\longrightarrow\infty,\quad G_n(b_n)\longrightarrow0,\quad
          \frac{G_n(b_n+u)}{G_n(b_n)}\longrightarrow1
                 \qquad\text{依概率}.                               \tag{5}
$$
第一条因有限盒概率至多是点数除以 $\chi_n$。第二条由逐坐标位置不增，把远处的点积放大到固定轴向点积，再取局部极限、最后增大轴距。全格位置不增见[同侧比较](../infrared/scale.md#自由态与两个方向的反射)。偶周期图同样有逐坐标不增。取坐标整面或半整面，周期图中另一道平行镜面相距 $L/2$。同侧角差证明在两道缝上分别给镜面顶点条件或自反射的横跨键因子 $e^{s\cos(2t)}$，坐标反号的奇偶性保持。将目标坐标从 $j$ 减至 $j-1$，取过 $j-1/2$ 的镜面即可。

对第三条只须处理单位位移。记 $\Sigma_j$ 是第一个坐标取 $j$ 的平面和。由逐线不增性有
$$
 \sum_x |G_n(x+e_1)-G_n(x)|\le2\Sigma_0 .
$$
对每个固定 $j$ 有 $0\le\Sigma_0-\Sigma_j\le Cj^2$。在偶周期图上，按第一方向反演 Fourier 系数，用[周期高斯支配](../continuity/endpoint.md#周期盒的穿越)
$$
  \Sigma_0-\Sigma_j
       =L^{-1}\sum_{p\ne0}(1-\cos jp)\widehat G_n(p,0,0)
       \le C L^{-1}\sum_{p\ne0}\frac{1-\cos jp}{1-\cos p}
       \le C j^2 .
$$
全格高温时改取一维积分，用[可和情形的轴谱界](../infrared/scale.md#频率比较)与 $X_r\lesssim r^2$，在零点外有 $\widehat G_n(p,0,0)\le C/p^2$。也可只用可和态的轴值估计 $\sum_{|z|_\infty\le r}G_n(0,z)\le C\sum_{j\le r}(1+j)G_n(j e_1)$，而 $\chi_n\ge c\sum_{j\ge0}(1+j)^2G_n(j e_1)$，由一范数壳的位置比较得到。对固定整数 $k$ 用前 $k$ 张平面知 $\Sigma_0\le\chi_n/k+C k^2$。先取序列极限再送 $k\to\infty$ 得 $\Sigma_0=o(\chi_n)$。第三条的期望绝对偏差因而也趋零。

## 只在抽取的远点上用多壳

取任意确定的 $b_n$，使 (5) 的三个极限成立，位移要求同时对每个固定 $u$ 成立。则对任意总荷一的固定 $p,q$，
$$
               \frac{c_n(p-\tau_{b_n}q)}{G_n(b_n)}
                          \longrightarrow a_p(\beta)a_q(\beta).
                                                                    \tag{6}
$$
说明[分离壳论证](separation.md)在此的全部输入。每次只选有限多个固定壳，均取自极限温度 $\beta$ 的零场自由态。在左端和右端各保留一组半强度键，先只动左端。局部矩及有限更改的配分比趋于极限温度相应值。以 $G_n(b_n)$ 为分母，(5) 正给出[固定壳公式](coherence.md#固定壳只用极限温度)最后一行所需的平移比。对 $K_{zw}$ 先取局部极限，其单端中性误差由 $C G_\beta(z)G_\beta(w)$ 控制。于是[二访顺序与多壳下界](separation.md#保留顺序的二访界)给减半图的各单端下界，按原始单点展开取等，得到各单端极限。

双端时，固定 $z$，远端的平移 $z-b_n$ 同样满足 (5)。故已经得到的单端极限可用于右端。两团交换给[双端公式 (8)](separation.md#固定局部更改下的短程项)，其中 $G(z)$ 用极限态值，所有固定腿向远端的平移均可用 (5)。两端中性团因子化的误差为 $O(G_n(b_n)^2)$。其余同样用多壳和预留键取等。所有系数的支配一致，因为固定近邻移点的二点比由孤边下界和三角乘积控制，而温度在正紧区间内。这就给出 (6)。

返回随机点 $b_n$。由可数对角子列，任意子列均可再取一列，使 (5) 在一个共同概率空间上几乎处处成立。因此 (6) 依概率成立，且比值由固定支撑下的 $C\|p\|_1\|q\|_1$ 控制。两团同时中性或绝对总荷至少二时，中心化配对的界再多一份 $G_n(b_n)$，来自[两次跨组交换](separation.md#固定局部更改下的短程项)。对 Borel 读数，在两端固定支撑作条件更新，导数界对温度一致，更新核随温度在各阶范数连续，均一致于原读数的上确界单位球。因而可以先把 Fourier 尾在含腿数矩的绝对和中一致截短，再用前述依概率收敛。固定有限个相交或相邻的位移在 (1) 的贡献至多 $C/\chi_n$。这证明 (1)。

周期图中 (2) 的二阶版本由 (1) 直接求和。高阶插值用[奇部的行和](local.md)及[偶部的平方和](even.md)。这两条证明在周期图可原样应用，只须按固定最大度数的冲突图染色，使同类位置的支撑互不相邻。其余操作全在有限图中，移动固定距离只用三角乘积。对应的行和都至多 $\chi_n$，故有全部有限阶范数的一致界。

## 两侧接近时的局部场响应

两个温度方向和周期近似都允许时，[鬼点的单端证明](coherence.md#固定壳只用极限温度)仍然成立。因为任意普通顶点到鬼点的二点恰是 $M$，所以固定平移比恒为一，不需要温带内下界。极限态仍有好壳。于是 $c_{s,h}(p)/M\to a_p(\beta)$ 对任一固定一荷成立。若 $p$ 的绝对总荷至少二，用鬼点作一团，抽两次跨组腿得 $0\le c_{s,h}(p)\le C\|p\|_1^4 M^2$，更直接可预选两根鬼腿。又 $M\to0$，故奇部内除总荷 $\pm1$ 外全部消失。

对固定中性荷 $p$，[近邻增强 (1)](support.md#有限图局部增强)取 $q=4$ 给
$$
           0\le c_{s,h}(p)-c_{s,0}(p)\le C_p M^{3/2},
$$
因近邻点积增量由正场分量比较至多为 $M^2$。这里需避免对任意次数直接求和。对固定有限点集的光滑反号偶测试 $U$，采用[振幅有序耦合 (4)–(5)](quadrupole.md#振幅耦合给出光滑测试界)。那里的耦合上界只涉及有限多个 $X_P,Y_Q$ 的期望差及各点振幅平方增量。每个这样的固定多项式，反号偶部的增量由刚才的中性和高荷界为 $O(M^{3/2})$。故
$$
          |(\mu_{s,h}-\mu_{s,0})U|
                   \le C M^{3/2}\|U\|_{C^l}
$$
对只依赖其支撑的某个固定阶数 $l$ 成立。

最后对整个支撑作 Gibbs 条件更新。将有场条件核换回零场条件核，误差至多为 $C h\|F\|_\infty$。由全局角 Ward 恒等式，$M/h$ 在有限图等于横向核行和，全格自由穷竭至少给出任意固定部分和。所有固定部分和趋于极限温度的零场值，因而 $h/M\to0$。零场更新核保持角的各总荷与反号奇偶性，并给出前述一致光滑界。偶部已经处理，奇部按带腿数矩的一致 Fourier 截断即可，得 (3)。

在 $s>\beta_m$ 时，先令 $h$ 下降到零得到的平移不变 Gibbs 态，其磁化恰为 $m(s)>0$，由[压强割线](../continuity/onset.md#正磁化与右连续)。按[平移不变态分类](../continuity/state.md)它是齐向态旋转的混合，磁化达到最大值只容许原方向。故该极限为 $\mu_s^+$。取对角列应用 (3) 得 (4)。

## 零融合系数时倒数导数消失

在本页开头的两种零场极限中，再设[融合系数](fusion.md) $\kappa(\beta)=0$。记 $H_{uv}^{(n)}(0)=c_n(2\delta_0-u-v)$，则
$$
 \boxed{\qquad
     \frac{\sum_{u,v}H_{uv}^{(n)}(0)}{\chi_n^2}\longrightarrow0,\qquad
     \left|\partial_s\chi_L(s)^{-1}\right|\longrightarrow0
                     \quad\text{在周期极限}.
 \qquad}                                                             \tag{7}
$$
特别，若 $\kappa(\beta_\chi)=0$，则全格高温侧满足
$$
                \boxed{\lim_{s\uparrow\beta_\chi}
                   (\beta_\chi-s)\chi(s)=\infty .}                    \tag{8}
$$
这里未先假设临界指数存在。

证明 (7) 第一式，独立两次按 $G_n/\chi_n$ 抽取 $u,v$。对每个固定 $w$，[背景 Gram](../switch/background.md)中以原点为锚、指标为 $u,w$ 的内积依概率趋于 $1-A_\beta(w)/G_\beta(w)$。这是 (5)–(6) 在一荷 $2\delta_0-w$ 上的应用。$v$ 同理，固定指标内部的内积按局部极限收敛。按[联合小量 (5)](coherence.md#融合系数的上半连续性)的投影论证，两新增向量扣去共同投影后都趋零，因为该投影范数为一。严格地可沿任意子列再抽出全部固定指标几乎处处收敛的子列，再逐样本用 Gram 矩阵。故 $H_{uv}^{(n)}(0)/(G_n(u)G_n(v))$ 依概率趋零，又介于零一之间，取期望即得。

对有限偶周期图，由平移、立方对称及[能量比较 (1)](../embedding/energy.md)，有
$$
 \begin{aligned}
 0\le \partial_s\chi_L
   &=3\sum_{u,v}\operatorname{Cov}_{L,s}
           \big(\cos(\theta_0-\theta_{e_1}),\cos(\theta_u-\theta_v)\big)\\
   &\le \tfrac32\sum_{u,v}c_{L,s}(0+e_1-u-v)
    \le C\sum_{u,v}H_{uv}^{(L,s)}(0).
 \end{aligned}
$$
最后一步只移一个近邻单位荷，常数在固定正紧温区一致。故 (7) 第二式成立。对每个 $\epsilon>0$，在 $\beta_\chi$ 一个足够小的邻域和全部充分大的偶周期盒上，若 $\kappa(\beta_\chi)=0$，该倒数导数绝对值都小于 $\epsilon$。否则可以取违反联合极限的序列。对 $[s,\beta_\chi]$ 积分，再用[周期易感率的固定温度极限](../os/vector/fixed.md)及 $\chi_L(\beta_\chi)\to\infty$，得到 $1/\chi(s)\le\epsilon(\beta_\chi-s)$，即 (8)。

同一第一式也限制自由端点的普通有源链。在周期图上以 $G_n(v)/\chi_n$ 取从原点出发的终点 $v$，再按物理流均匀配对，记 $N$ 为不同访问点数。则
$$
         \frac{\mathbb E N}{\chi_n}
            =\frac{\sum_{x,v}H_{0v}^{(n)}(x)}{\chi_n^2}
            =\frac{\sum_{u,v}H_{uv}^{(n)}(0)}{\chi_n^2}\to0.
$$
第一步用[普通一访](../switch/visit/ordinary.md)，第二步平移。总步数的期望也是 $o(\chi_n)$，由[带重复的单点次数 (6)](../large-charge/twotrail.md)即得。这里只使用均值，未声称有统一的长度尾。

对任意 $\beta\in I$ 若 $\kappa(\beta)=0$，还可在 (3) 的两种正场极限中得到
$$
              \frac{\mu_{s,h} z_0^2}{M^2}\longrightarrow0 ,
$$
这是将同一个新指标换成两次鬼点。于是对于 $s\to\beta$ 的全格零场磁化率均发散的那部分参数，包括固定 $s=\beta$，有 $M_s(h)^3/h\to\infty$。确实[二荷响应下界](../large-charge/companion.md)的逐图证明只须 $s$ 在正紧区间，零场行和无界，并且 $M_s(h)\to0$，给 $\mu_{s,h}z_0^2\gtrsim h/M_s(h)$。

因此在 $\beta_\chi$，若高温侧 $(\beta_\chi-s)\chi(s)$ 有有界子列，或临界 $M(h)^3/h$ 有有界子列，均强制 $\kappa(\beta_\chi)>0$。结合[二荷分支的非高斯条件](fusion.md#两次极限)，只要另有 $\limsup\log X_R/\log R>3/2$ 即得非高斯重构子列。以上均未判定实际发生的是哪一分支。

## 同时趋近的正场倒数

在 $\kappa(\beta)=0$ 的任一点，(7) 也有如下正场版本。沿任意 $L\to\infty$ 的偶周期盒，同时令 $s\to\beta,\ h\downarrow0$，
$$
                \partial_s\big(h/M_{L,s}(h)\big)\longrightarrow0 .   \tag{9}
$$
由[正场逐边平方 (1)](../large-charge/harmonic.md)求和并用周期对称，
$$
 0\le -\partial_s\big(h/M_{L,s}(h)\big)
     \le 6\,\frac{\mu_{L,s,h}(z_0 z_{e_1})}{M_{L,s}(h)^2}
     \le C\,\frac{\mu_{L,s,h}(z_0^2)}{M_{L,s}(h)^2} .
$$
后一比较由单步移荷，右端按上节趋零。因此对任意两个不同的逆温度 $s,t\to\beta$ 及 $h\downarrow0$，全格有
$$
      \left|\frac h{M_s(h)}-\frac h{M_t(h)}\right|=o(|s-t|).          \tag{10}
$$
确实 (9) 在充分小的温度、场强邻域与全部充分大偶周期盒中一致成立。在两个温度之间积分后，固定两温度和场强，取周期极限。周期和自由压强相同，正场磁化由压强割线得到相同值，参见[Lee–Yang 正场](../lee/response.md)。最后缩小邻域即可。式 (10) 没有要求沿某一个场强序列选择温度。
