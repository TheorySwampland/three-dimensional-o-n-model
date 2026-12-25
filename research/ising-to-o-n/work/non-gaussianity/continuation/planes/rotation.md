# 按根点横坐标逐层消去终点律

**研究推导，待复核。** 在[两条旋转式](../response/bulk.md#两条旋转式)中可以按根点的真实横坐标逐层比较二荷、三荷。原律下的质量归一化可以换为逐层归一化，四阶信号仍然完全保留。另给出与异点根检验共用的一份下界。未证三维临界的正底。

## 记号和结论

有限连通图上零场最近邻或一般铁磁边，$N\ge3$，$\sigma=\sqrt2s$，$s$ 为单位自旋，边作用为 $K_{ik}\sigma_i\cdot\sigma_k$。沿用[有限图记号](../response/bulk.md#有限图)，$X,Y,Z$ 为 $\sigma$ 的三个不同坐标，$z=(X+\mathrm iZ)/\sqrt2$，$M=X_f,P=Z_f,F=z_f$，$f\ge0$ 非零，$D\subseteq\{i:f_i>0\}$。用帽号给定全图的 $Y$，置
$$
\begin{aligned}
  V_0&=\mathbb E M^2,& \delta&=V_0^2-\mathbb E M^4/3,\qquad
  r_i=\widehat{X_iM},\quad a_i=\mathbb E r_i,\\
  Q_{ij}&=\widehat{z_i z_j\bar F^2}/2,& C&=rr^\top-Q,\\
  H_{ij}&=\widehat{z_i^2\bar z_j\bar F},&
  T_{ij}&=\widehat{z_i^3\bar z_j\bar F^2},\\
  I_i&=\mathbb E z_i^2\bar F^2,&
  L_i&=\mathbb E z_i^3\bar F^3 .
\end{aligned}
$$
令 $q(y)=1-y^2/2$，$\mu$ 为单点 $Y_i$ 律，即 $[-\sqrt2,\sqrt2]$ 上密度正比于 $q^{(N-3)/2}$ 的概率律，$\mu_k(b)=\mu(q^k b)/\mu(q^k)$。对根 $i\in D$ 任取光滑函数 $u_i,v_i$，用
$$
    h_i'=2y u_i-\frac{4q}{N+3}u_i',\qquad \mu_1(h_i)=0
$$
定义 $h_i$，在 $D$ 外补零。未写自变量时各函数取在各自的 $Y_i$。则
$$
 B_0=\frac{N+2}{8N^2}\sum_{i\in D} f_i I_i^2/a_i.
$$
$$
 \boxed{\displaystyle
  \left(\sum_{i\in D}\left[\frac{I_i}N\mu_2(v_i)-
                 \frac{L_i}{N+2}\mu_3(u_i)\right]\right)^2
    \le (\delta-B_0)\left[9\mathbb E h^\top C h+
        \mathbb E\sum_{i,j\in D}
          \frac{(v_i H_{ij}-u_iT_{ij})^2}{Q_{ij}}\right].}
                                                            \tag{1}
$$
右边的分子可以先在 $i,j$ 间对称化再平方。

特别地 $u_i$ 取常数，取
$$
     v_i(y)=u_i\frac{L_i}{I_i}\frac{N+4}{N+3}q(y).
                                                            \tag{2}
$$
此时 $h_i=u_i(Y_i^2-2/(N+2))$，故 $C$ 项仍有[原来的三次球谐界 (2)](../response/bulk.md#有限图)。由给定 $s_i$ 后其余自旋绕该轴不变，磁向量二、三阶矩中与同号复向量收缩时只有 $s_i^{\otimes k}$ 项留下。再对固定 $Y_i$ 的剩余方向积分，
$$
  \mathbb E[\textstyle\sum_j f_j H_{ij}\mid Y_i]
      =\frac{I_i q(Y_i)^2}{\mu(q^2)},\qquad
  \mathbb E[\textstyle\sum_j f_j T_{ij}\mid Y_i]
      =\frac{L_i q(Y_i)^3}{\mu(q^3)}.
$$
这里终点遍及整个磁窗。因 $\mu_2(q)=(N+3)/(N+4)$，(2) 使加权差的总质量在**每个根、每个横坐标**条件均值为零。(1) 左边仍是
$4(\sum_i u_i L_i)^2/[N^2(N+2)^2]$。这不表示两种消去方式的费用总有确定次序。

## 给定根点的一维公式

先令 $f$ 处处正。用[先解一组点的方程](../response/bulk.md#先对一组点解方程)，得光滑向量场 $c$，在 $D$ 上只读 $Y_D$ 且导数对称。其 [空间平方分解](../../elliptic/space.md#恒等式) 中的 $m=V_0$，于是
$$
 \mathbb E\left[\ell^\top C\ell+\sum_i f_i r_i c_i^2+
       \sum_{i<k}K_{ik}Q_{ik}(c_i-c_k)^2+
       \sum_{i,j\in D}Q_{ij}(\partial_j c_i)^2\right]=\delta .
                                                             \tag{3}
$$
[空间一次式](../../elliptic/space.md#两个独立的旋转参数)为
$\operatorname{Cov}(M^2,b)=\mathbb E\sum_i r_i c_i\partial_i b$，对任意光滑 $b(Y)$ 成立。

给定 $Y_i=y$，有 $\mathbb E[r_i\mid Y_i]=a_i q(y)/\mu(q)$，而 $\mathbb E[M^2\mid Y_i]$ 为 $q$ 的仿射函数，均由给定 $s_i$ 的一、二阶矩得到。对 $k\ge1$，$yq^k\,d\mu/dy$ 的导数是 $q^{k-1}\,d\mu/dy$ 乘 $q$ 的仿射函数，边界值取零的是求导前的函数。因此 $\operatorname{Cov}(M^2,b(Y_i))$ 必为 $\mu(yq b')$ 的常数倍。用 $b=y^2$ 和[二荷旋转式 (5)](../response/bulk.md#两条旋转式)定标，得到
$$
      \mathbb E[r_i c_i\mid Y_i=y]
           =-\frac{I_i}{2N\mu(y^2 q)}\,y q(y).
                                                             \tag{4}
$$
由条件 Cauchy 及 $\mu_1(y^2)=2/(N+2)$，(3) 第二项至少为 $B_0$。

设 $\mathcal R Y=\bar z,\ \mathcal R z=-Y,\ \mathcal R\bar z=0$，其余方向不动。给定全体 $Y$，再固定 $i$ 上的剩余方向，由 $O(N-1)$ 不变性，$\bar F$ 的条件均值正比于 $\bar z_i$，$\bar F^2$ 的条件均值正比于 $\bar z_i^2$。剩余方向均匀，$|z_i|^{2m+2}$ 与 $|z_i|^{2m}$ 的均值比为 $2(m+1)q(Y_i)/(N-1+2m)$，故
$$
    H_{ii}=4q(Y_i)r_i/(N+1),\qquad
    T_{ii}=12q(Y_i)Q_{ii}/(N+3).
$$
将 $\mathcal R$ 用于 $v_i z_i^2\bar F c_i$ 和 $u_i z_i^3\bar F^2 c_i$，取期望即有
$$
\begin{aligned}
 \mathbb E\sum_{j\in D}v_i H_{ij}\partial_j c_i
  &=\mathbb E r_i c_i\left(2Y_i v_i-\frac{4q(Y_i)}{N+1}v_i'\right)
     =-\frac{I_i}{N}\mu_2(v_i),\\
 \mathbb E\sum_{j\in D}u_i T_{ij}\partial_j c_i
  &=3\mathbb E Q_{ii} c_i h_i' .
\end{aligned}                                                     \tag{5}
$$
上行最后一步代入 (4)，并使用分部积分式
$$
 \mu\left(yq^{k-1}\left[2yb-\frac{4q b'}{N-3+2k}\right]\right)
        =\frac4{N-3+2k}\mu(q^k b),\qquad k=2,3 .
$$

在[混合一次式 (6)](../response/bulk.md#两条旋转式)中，$\mathbb E r^\top h=0$，且
$$
 \mathbb E f^\top Qh=\sum_i \mathbb E Z_i P M^2 h_i
      =-\sum_i\frac{L_i}{3(N+2)}\mu_3(u_i).
$$
确实，给定 $Y_i$ 时 $Z_i P M^2$ 的均值形如 $Aq+Bq^2$，由给定 $s_i$ 的三阶矩再积分得出。因 $\mu_1(h_i)=0$，其与 $h_i$ 的积分正比于 $\mu(yq^2 h_i')$，由上面的分部积分式又正比于 $\mu_3(u_i)$。取 $u_i=1$ 时由[三次球谐计算](../response/bulk.md#两条旋转式)定标即可。故
$$
  3\mathbb E h^\top C\ell=\sum_i\frac{L_i}{N+2}\mu_3(u_i)
            +\mathbb E\sum_{i,j\in D}u_i T_{ij}\partial_j c_i.
                                                             \tag{6}
$$
将 (5) 与 (6) 代入 (3) 的直和 Cauchy 即得 (1)。在 $D$ 上 $Q_{ij}$ 有 $f_i f_j\widehat{|z_i|^2|z_j|^2}/2$ 的下界，故[商的可积性](../response/bulk.md#两项费用的可积性)允许给 $f$ 加正底后再去掉。

## 一处变半径的统一比较

以下常数可依赖 $N$、度上界、边强上界以及固定的荷数，不依赖体积、磁窗和其它半径。给定 $Y$ 后只看 $d=N-1$ 维的剩余自旋 $\tau=\sigma^\perp/\sqrt2$，$|\tau_i|^2=q_i=q(Y_i)$，作用为 $2K_{ik}\tau_i\cdot\tau_k$。固定其余半径，将 $q_i=t$ 从零变到一。记 $A(t)$ 为任一有 $p$ 枚正腿 $z$、$p$ 枚负腿 $\bar z$ 的期望，若至少有 $b$ 枚正腿固定在 $i$，则
$$
                t^p A(1)\lesssim A(t)\lesssim t^b A(1).
                                                             \tag{7}
$$
同样允许非负窗，$b$ 也可改用负腿。特别有
$r_i(t)\asymp t r_i(1)$，$Q_{ii}(t)\asymp t^2 Q_{ii}(1)$。
这里的比较到 $t=0$ 也没有额外常数损失。

证明如下。按确定端点证明。删 $i$，令 $g=\sum_k 2K_{ik}\tau_k$，再将 $\exp(\tau_i\cdot g)$ 展开。配分比在两个固定正常数之间。令原来有 $a$ 枚外腿在 $i$，其余 $2p-a$ 枚在删点图。把展开中 $g$ 的各枚标签也视为删点图上的外腿，极化向量均为暂时固定的 $\tau_i$。按[指定配对的绝对时间公式](../../traceaxis/active.md#普通链的绝对时间)分组。若有 $l$ 枚 $g$ 和原外腿相配，另有 $m$ 对 $g$ 自配，则 $g$ 的总数为 $l+2m$。每份 $g$ 自配的向量收缩为 $t$。余下的 $l$ 个收缩在 $i$ 给 $z_i$ 或 $\bar z_i$。原外腿之间必须异号相配。故根点方向积分为常数乘
$$
             t^{(a+l)/2+m},\qquad b\le (a+l)/2\le p.
$$
所有非零项均非负。

固定 $l$、配给 $g$ 的原外腿及其余原外腿之间的配对。与 $m=0$ 相比，标号选择、配对数和指数展开阶乘合计多出因子 $1/(2^m m!)$。先读 $m=0$ 所需的全部链，再读额外的 $m$ 对。在每份余图上，一条 $g,g$ 链去掉向量内积后的总量至多为 $(\sum_k 2K_{ik})^2$，因为它是剩余半径至多一时的单实轴二点，按非负权求和。故所有 $m$ 项之和在 $0\le t\le1$ 上至多为 $m=0$ 项乘固定常数。此论证允许删点后不连通，首项消失时该组全消失。比较所有首项得 (7)。

### 单用二荷时的限制

令 $S_i(y)=\mathbb E[\sum_{j\in D}H_{ij}^2/Q_{ij}\mid Y_i=y]$，$S_i=\mu(S_i(\cdot))$。在 (1) 中只用二荷，按行直接取最优，给
$$
     \delta\ge B_0+
     \sum_{i\in D}\frac{I_i^2}{N^2}
          \mu\!\left(\frac{q^4}{\mu(q^2)^2 S_i(\cdot)}\right),
     \qquad
     \frac1{S_i}\le
          \mu\!\left(\frac{q^4}{\mu(q^2)^2 S_i(\cdot)}\right)
                           \lesssim \frac1{S_i}.
                                                             \tag{8}
$$
确实，$H_{ij}(t)\asymp t^2 H_{ij}(1)$，而 $Q_{ij}(t)$ 在常数乘 $t^2Q_{ij}(1)$ 和 $tQ_{ij}(1)$ 之间。固定其余 $Y$ 后单点 $Y_i$ 密度与 $\mu$ 一致可比，只需去掉其星上的有界作用。于是 $S_i(y)$ 在常数乘 $q^3 S_i$ 和 $q^2 S_i$ 之间。上界随即成立，下界为 Cauchy。取最优可先截断到开区间的紧子集后用光滑逼近。故**只改变二荷根点的横坐标权重，且不做导数对称化**，相对于[原来逐行界](../response/bulk.md#在原来的二荷界上加一项)只会有常数倍的改善。这里没有比较三荷相减后的结果。

## 加入异点根检验

取 $D$ 内正耦合的无向边，赋任意实数 $w_{ik}=w_{ki}$。写
$$
\begin{aligned}
 D_{ik}&=\operatorname{Cov}(M^2,Y_iY_k)
        =\frac{\partial_{K_{ik}} V_0-2\mathbb E Q_{ik}}{N},\\
 A^{ik}_j&=\widehat{z_i z_k\bar z_j\bar F},\qquad
 b_{ik}=\frac{2q_i}{q_i+q_k},\\
 E_{ik}&=b_{ki} r_iY_k-b_{ik}r_kY_i+
           A^{ik}_i\partial_i b_{ik}+A^{ik}_k\partial_k b_{ik}.
\end{aligned}
$$
第一行由四腿正交不变性，$\mathbb E[M^2(X_iX_k-Y_iY_k)]=2\mathbb E X_iM Z_k P$。在 (1) 左方平方内加入 $-2\sum_{i<k} w_{ik} D_{ik}$，右方分子平方内加入 $\sum_k w_{ik} b_{ik} A^{ik}_j$，同时方括号内加入
$$
                \mathbb E\sum_{i<k}\frac{w_{ik}^2 E_{ik}^2}{K_{ik}Q_{ik}}.
                                                               \tag{9}
$$
则所得不等式仍然成立。求和在所选边上，分子修正按有向边求和。

事实上，空间一次式与 $\mathcal R$ 作用在 $z_i z_k\bar F(b_{ik}c_i+b_{ki}c_k)$ 上，给
$$
 2D_{ik}=\mathbb E\left[\sum_{j\in D} A^{ik}_j
       (b_{ik}\partial_j c_i+b_{ki}\partial_j c_k)+E_{ik}(c_i-c_k)\right].
$$
这使用 $b_{ik}+b_{ki}=2$。先以 $q_i+\varepsilon,q_k+\varepsilon$ 构造两份 $b$，再在此恒等式取极限。确实 $0\le A^{ik}_i\le q_i r_k$，因 $|z_i|^2\le q_i$，可先给定各轴绝对值，用条件符号的非负二点。故含导数项有固定有限图上的有界控制。再在 (3) 中同时使用空间边能量即可。分子新增项的平方除以 $Q_{ij}$ 在固定图可积，由 $Q_{ij}\gtrsim f_i f_j q_i q_j$ 和 $|A^{ik}_j|\le\|f\|_1\sqrt{q_i q_k q_j}$ 即得。前一下界可用给定 $Y$ 的有界作用与独立方向比较非负的 $|z_i|^2|z_j|^2$。下面的估计还允许对一般 $f$ 去掉正底。

### 额外边费用只用原对角项支付

若所选边强有固定正下界，则有体积一致的
$$
    \boxed{\quad
    \mathbb E\frac{E_{ik}^2}{K_{ik}Q_{ik}}
       \lesssim \mathbb E\left[\frac{H_{ii}^2}{Q_{ii}}+
                                \frac{H_{kk}^2}{Q_{kk}}\right].\quad}
                                                               \tag{10}
$$
这里 $N=3$ 也成立，直接将 $b_{ik},b_{ki}$ 都置一会碰到单点 $1/q$ 的不可积问题。

先在给定全体 $Y$ 的 $d$ 维图上用[指定配对延长一步](../response/all.md#首达下界中的另一个四阶矩)，有
$Q_{ik}\gtrsim q_k Q_{ii}$。具体地，固定磁端与配对，将 $i$ 上一枚正端沿该边延到 $k$。新外端与边的半径因子合计多出 $q_k$。其它权比为 $2K_{ik}/[(n_{ik}+1)(d+2l_k)]$，$n_{ik}$ 为旧边重数，$l_k$ 为旧点接合数。新副本置末位可逆，按[固定配对重数界 (2)](../../reconnect/edgecount.md#结论)在新表吸收分母。因此常数与该点及其余半径无关。

由 $A^{ik}_i\le q_i r_k$ 及换端式，$|E_{ik}|\lesssim b_{ki} r_i+b_{ik} r_k$。只需估计
$$
       \frac{b_{ki}^2 r_i^2}{Q_{ik}}
             \lesssim \frac{q_k}{(q_i+q_k)^2}\frac{r_i^2}{Q_{ii}}.
$$
固定其余 $Y$，由 (7) 最末一商与 $q_i=1$ 时一致可比。再用
$\sup_{0<a\le1}\mu(a/(a+q)^2)<\infty$，因为在 $q=0$ 附近 $q$ 的密度有界，而 $q\ge1/2$ 时被积函数有界。对 $Y_i$ 积分后即可用 $q_i^2 r_i^2/Q_{ii}$ 的积分支付，后者正比于 (10) 所需的第一项。交换两点即证。固定图上 $r_i^2/Q_{ii}\lesssim \|f\|_1^2/f_i^2$，由 (7) 或直接展开均可，所以上述各式在 $D$ 外磁窗趋零时仍成立。

异点检验使得费用分子可以消去含邻点的部分，且引入了边强导数信号。尚未证明能同时控制剩余的异点商和维持足够大的信号，尤其没有从 (10) 推出单泡界。三维极限的四点问题因此仍未闭合。

### 边强导数的单独下界

实际还可将新增的异点商放大到原来的逐行费用。假设所选边强有正底，令 $d_i=\sum_{k}w_{ik}^2$。则
$$
  \boxed{\quad
   \left(\sum_{i<k}w_{ik}
        (\partial_{K_{ik}} V_0-2\mathbb E Q_{ik})\right)^2
     \lesssim (\delta-B_0)\sum_{i\in D} d_i S_i .\quad}            \tag{11}
$$
确实，仍在给定 $Y$ 的图上，将 $A^{ik}_j$ 的 $k$ 端延至 $i$，得
$q_i A^{ik}_j\lesssim H_{ij}$。而
$$
  \mathbb E\frac{(A^{ik}_j)^2}{Q_{ij}}
   \lesssim \mathbb E\frac{H_{ij}^2}{q_i^2 Q_{ij}}
   \lesssim \mathbb E\frac{H_{ij}^2}{Q_{ij}} .
$$
最后一步固定其余 $Y$，用 (8) 证明中的单项比较，$H_{ij}^2/Q_{ij}$ 在 $q_i=t$ 时至多为 $t^2$ 乘 $t=1$ 时的常数倍，在 $t\ge1/2$ 时又有反向常数界。故 (9)、(10) 和有界度给 (11)。按边优化有
$$
         \delta\ge B_0+c\sum_{i<k}
           \frac{(\partial_{K_{ik}}V_0-2\mathbb E Q_{ik})^2}{S_i+S_k}.
$$
这是同一组 $S_i$ 对异点信号的控制。若要利用不同项之间的抵消，仍需保留 (9) 前给出的联合形式。

## 原来的确定系数不能降低平方和的量级

(7) 还给出强于 (8) 的一项限制。对于[原来的二荷三荷检验 (1)](../response/bulk.md#有限图)，在**未做导数对称化**的费用里，任意确定 $u,v\in\mathbb R$ 都满足
$$
  \boxed{\qquad
    \mathbb E\frac{(u T_{ij}-v H_{ij})^2}{Q_{ij}}
       \asymp u^2\mathbb E\frac{T_{ij}^2}{Q_{ij}}+
              v^2\mathbb E\frac{H_{ij}^2}{Q_{ij}} .
  \qquad}                                                       \tag{12}
$$
这里 $i,j\in D$，允许相同。系数甚至可以依赖除 $Y_i$ 外所有 $Y$，此时放在期望内。证明不要求 $K$ 有正下界。

固定其余横坐标，简写 $T(t),H(t),Q(t)$，其中 $q_i=t$。由 (7)，
$$
   T(t)\asymp t^3 T(1),\qquad H(t)\asymp t^2 H(1),\qquad
      t^2 Q(1)\lesssim Q(t)\lesssim t Q(1).
$$
若有零项则直接处理。否则令 $b(t)=T(t)H(1)/(T(1)H(t))$，则 $ct\le b(t)\le Ct$。取 $0<\varepsilon<\min(1/4,c/(8C))$。在 $t\in[1/2,1]$ 与 $s\in[\varepsilon,2\varepsilon]$ 上，$b(t)-b(s)\ge c/4$。故对 $x=u T(1)$、$y=v H(1)$，
$$
    |xb(t)-y|^2+|xb(s)-y|^2\gtrsim x^2+y^2 .
$$
两段均有一致正的条件概率，且在这两段上 $H^2/Q\gtrsim H(1)^2/Q(1)$。按两段各自的条件律作乘积积分，得左方条件费用至少为常数乘 $(x^2+y^2)/Q(1)$。右方条件费用至多为同一量的常数倍。积分即得 (12)。

因此即使两份在原律下归一的终点律对粗测试非常接近，只要保留这份逐行费用，确定系数相减也不能把发散的平方和降成有界量。特别是[原稿式 (9)](../response/bulk.md#三维下的精确损失)中的 $\mathcal D$ 与把其平方差换成平方和所得的量一致可比。这不排除平方和本身有更好的上界。(2) 的选择正好避开上述限制，因为它给 $H$ 补入一个 $q_i$，使两项在横向半径趋零时有同一消失阶。尚无证据保证剩余的差必有量级改进。

### 非负系数时连对称化也不够

对 $i\ne j$，$u_i,u_j,v_i,v_j\ge0$ 为确定数，则
$$
 \mathbb E\frac{(u_i T_{ij}+u_j T_{ji}-v_i H_{ij}-v_j H_{ji})^2}{Q_{ij}}
    \asymp \mathbb E\frac{u_i^2 T_{ij}^2+u_j^2 T_{ji}^2+
                         v_i^2 H_{ij}^2+v_j^2 H_{ji}^2}{Q_{ij}} .
                                                               \tag{13}
$$
固定除 $i,j$ 外的所有横坐标，写 $(q_i,q_j)=(t,s)$。令 $U=u_i T_{ij}+u_j T_{ji}$，$W=v_i H_{ij}+v_j H_{ji}$，按共同正数缩放使 $U(1,1)+W(1,1)=1$，全零时略去。按 (7) 依次改变两点，$Q_{ij}(t,s)\gtrsim (ts)^2 Q_{ij}(1,1)$，$U+W\lesssim ts$。于是右边的条件值至多为 $C/Q_{ij}(1,1)$。

令 $Z(t,s)$ 为给定 $Y$ 后的剩余方向配分，除以在 $(1,1)$ 的值。由有界星作用 $Z\asymp1$。将所有边展开，$ZU,ZW$ 为 $t,s$ 的非负系数幂级数，系数和共为一。确实根上的总半边数连外腿必须是偶数，且同号腿不能互配，故根上指数至少是该处同号腿数。于是 $ZU$ 只含第一或第二指数至少为三的单项式。另一方面，若 $v_iH_{ij}(1,1)\ge\eta>0$，则 $P=Zv_i H_{ij}$ 满足
$$
    P(t,s)\gtrsim \eta\,t^2 s^2,\qquad
    P(t,s)=\sum_{a\ge2,\ b\ge1} p_{ab} t^a s^b .
$$
先除 $t^2$ 令 $t\downarrow0$，由于 $\sum p_{ab}\le1$，选仅依赖 $\eta$ 和固定常数的充分小 $s>0$ 得
$p_{21}s+p_{22}s^2\ge c\eta s^2-s^3>0$，有一致正底。交换两根也成立。故只要 $W(1,1)$ 有正底，$ZW$ 必有一部分系数落在 $ZU$ 完全没有的三个位置 $(2,1),(1,2),(2,2)$。

若左边的条件值乘 $Q_{ij}(1,1)$ 可趋零，由 (7) 上界及双点条件律与 $\mu\otimes\mu$ 一致可比，$Z(U-W)$ 在开方形内的每个紧矩形上依 Lebesgue 二阶均方趋零。若 $W(1,1)\to0$，则 $W\to0$ 一致成立，而 $U\gtrsim (ts)^3 U(1,1)$，矛盾。否则在子列上 $W(1,1)$ 有正底。再对所有系数取对角子列，由系数和界，幂级数在开单位双圆盘的紧子集上一致收敛。两个解析极限在实开方形相同，故各系数相同，与上面三个位置矛盾。这样得到一致的反向比较，再积分得 (13)。

因此[原来的三维检验](../response/bulk.md#三维下的精确损失)取全正根权时，即使把导数对称性完全用于两份终点律，单靠此消去也不会获得量级改善。若系数依赖各自的横坐标，上述幂级数的支撑可改变，(13) 的证明就不适用。
