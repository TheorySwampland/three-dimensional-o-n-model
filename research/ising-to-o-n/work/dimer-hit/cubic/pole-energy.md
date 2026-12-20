# 层次块的逐极点方差下界

## 结论

取整数 $N\ge2$，$d=N-1$，用[层次球面模型](hierarchy.md#构造与结论)的指定非负窗口 $U$。本页先假设各 $U_i>0$，构造只用有限步独立直和、正比例缩放以及径向加热。记 $z=|y|^2/2$，
$$
  Z(z)=\mathbb E e^{y\cdot S_U},\qquad
     \mathbb E_y S_V=y g_V(z),\qquad f=Z'/Z=g_U,\qquad
     R_V(z)=\mathbb E_y|S_V|^2-|\mathbb E_y S_V|^2 ,
$$
其中 $V$ 为任意实列，$y$ 下标代表外场 $y\cdot S_U$，撇号为 $z$ 导数。

存在正数 $r_j$ 和关于 $V$ 的实线性泛函 $a_j(V)$，使得
$$
 \begin{gathered}
       \sum_j\frac1{r_j}<\infty,\qquad
          Z(z)=\prod_j(1+z/r_j),\qquad
       g_V(z)=\sum_j\frac{a_j(V)}{z+r_j},\\
       \min_i\frac{V_i}{U_i}\le a_j(V)\le\max_i\frac{V_i}{U_i},\\
   \boxed{\qquad
            -R_V'(z)\ge d\sum_j\frac{a_j(V)^2}{(z+r_j)^2}
                            \qquad (z\ge0).
           \qquad}                                                     \tag{1}
 \end{gathered}
$$
重根按重数列入。可取同一重根的各 $a_j$ 相同。由 $a_j(U)=1$ 及带权 Cauchy 不等式，(1) 推出[只涉及两个一阶导数的比较](hierarchy.md#构造与结论)。不合并平方的形式使得不同极点的残数可以有不同符号。

本页先证有限多项式的加热规则，再通过近似只在非负实轴上使用矩阵最大值原理。涉及实际方差的部分始终使用真实球面模型，避免假定有限截断多项式本身对应一种自旋概率。

## 根与残数的运动

写 $\alpha=N/2$ 及 $D_\alpha=z\partial_z^2+\alpha\partial_z$。设 $P$ 为根 $-r_i$ 严格负、两两不同的多项式，$P(0)>0$。令
$$
       P_t=e^{tD_\alpha}P,\qquad
       B_t=e^{tD_{\alpha+1}}B,\qquad \deg B<\deg P .
$$
在多项式上两个指数都是有限和。令 $\bar f=P_t'/P_t,\ \bar g=B_t/P_t$，残数为 $a_i$。点代表 $t$ 导数。则
$$
 \begin{gathered}
   \bar f=\sum_i u_i,\qquad
   \bar g=\sum_i a_i u_i,\qquad u_i=(z+r_i)^{-1},\\
   \dot r_i=\alpha+2r_i\sum_{j\ne i}\frac1{r_i-r_j},\\
   \boxed{\quad
       \dot a_i=\sum_{j\ne i}\omega_{ij}(a_j-a_i),\qquad
       \omega_{ij}=\frac{r_i+r_j}{(r_i-r_j)^2} .
      \quad}                                                          \tag{2}
 \end{gathered}
$$
特别地残数的最小值不减，最大值不增。

事实上，根方程由 $P_t(-r_i)=0$ 微分得到。在根仍严格正且分离的时间段内，$\sum r_i$ 为斜率 $\alpha L+L(L-1)$ 的仿射函数，$L$ 是根数。又
$$
   \partial_t\log\prod_i r_i=\alpha\sum_i r_i^{-1},\qquad
   \partial_t\log\prod_{i<j}|r_i-r_j|
                  =2\sum_i r_i\left(\sum_{j\ne i}\frac1{r_i-r_j}\right)^2 .
$$
故有限时间内不能有根到零、碰撞或逃至无穷，根方程全程有效。

对商作微分，得到
$$
      \dot{\bar g}=\mathcal L\bar g+\bar f\,\bar g,\qquad
      \mathcal L=z\partial_z^2+(\alpha+1+2z\bar f)\partial_z .
$$
在 $-r_i$ 附近写 $\bar g=a_i u_i+b,\ \bar f=u_i+c$，其中 $b,c$ 正则。右侧的一阶极点系数为
$$
       b-a_i c+2r_i(a_i c'-b')\quad\text{在 }z=-r_i\text{ 处的值}.
$$
代入另外各根给出 (2)。若初始 $B=P'$，因 $\partial_z D_\alpha=D_{\alpha+1}\partial_z$，全程 $B_t=P_t'$，即所有残数保持为一。

## 残数平方

令 $B$ 依赖实列 $V$ 且线性，取指定列 $\bar U$ 使 $B(\bar U)=P'$。定义
$$
   \bar h=-\bar f',\quad
   \bar c=-\bar g',\quad
   \bar\ell=\bar g-2z\bar c,\qquad
   G=\sum_i a_i(V)^2 u_i,\quad
   C=-G'=\sum_i a_i(V)^2 u_i^2.
$$
由 (2) 对残数平方求导，有
$$
 \begin{aligned}
     \dot G&=\mathcal L G+\bar f\,G-\Gamma,\qquad
     \Gamma=\sum_{i<j}\omega_{ij}(a_i-a_j)^2(u_i+u_j),\\
     \dot C&=\mathcal L C+C'+(3\bar f-2z\bar h)C
                                +\bar h G+\Gamma' .
 \end{aligned}                                                       \tag{3}
$$
第一式也可在任意时刻将残数 $a_i^2$ 作新初值，比较它按 (2) 演化的导数与实际导数，差正是 $-\Gamma$。极化得 $C[\bar U,V]=\bar c_V$。

以下逐项符号是证明的关键，
$$
   \mathcal D[V]=2\bar g\bar c-\bar f C-\bar h G-C'-\Gamma'\ge0.       \tag{4}
$$
确实 $-C'=2\sum_i a_i^2 u_i^3$。余下各项按无序对 $i<j$ 合并为
$$
    (a_i-a_j)^2\left[
       \omega_{ij}(u_i^2+u_j^2)-u_i u_j(u_i+u_j)\right].
$$
将方括号乘以 $(r_i-r_j)^2/(u_i^2u_j^2)$，只剩
$$
      2\left[(r_i+r_j)z^2+4r_i r_j z+r_i r_j(r_i+r_j)\right]>0 .
$$
因而 (4) 是关于 $V$ 的半正定二次型。

## 有限逼近

同时逼近真实模型的两个整函数 $Z$ 和 $Zg_V$。在每一步把多项式 $P,B(V)$ 同除以 $P(0)$ 作归一化。维持以下条件。

* $P$ 正规化后有不同的严格负根，$\deg B<\deg P$。近似列 $\bar U$ 逐点收敛到 $U$，各坐标为正，且 $B(\bar U)=P'$。
* $P\to Z,\ B(V)\to Zg_V$ 在复紧集上收敛，后一收敛对有界 $V$ 一致。对每个极点，$a_i(V)$ 在各 $V_j/\bar U_j$ 的最小值与最大值之间。
* 对每个 $L>0$，在 $0\le z\le L$ 及 $|V|\le1$ 上一致有
$$
                    K[V]-\frac d2 C[V]\ge-o(1),
              \qquad K[V]=-\frac12 R_V'(z).                           \tag{5}
$$

单点从[单点乘积](balance.md#单点的极点展开)截断，参数取 $2U_1^2 z$，并取 $B=(V_1/U_1)P'$。此时 $C=(V_1/U_1)^2(-\bar f')$，故 (5) 由[单点磁化凹性](hierarchy.md#单点与直和)得到。

指定窗口放大 $\lambda>0$ 倍时，$P(z)$ 换成 $P(\lambda^2 z)$，$B(z)$ 换成 $\lambda B(\lambda^2 z)$，根参数除以 $\lambda^2$，残数除以 $\lambda$。因此 $C(z)$ 和 $K(z)$ 都变为原函数在 $\lambda^2 z$ 的值乘 $\lambda^2$。独立直和时 $P$ 相乘，$\bar g$ 相加，$K$ 与 $C$ 也分别相加。为避免两组有限根重合，只需对逼近物的各指定窗口分别作趋于一的正比例微扰，避开有限个比值。原模型保持不变，(5) 在稍大区间上一致成立及原模型 $K$ 的连续性保证微扰无影响。

再做加热。真实模型乘 $\exp(t|S_U|^2/2)$，$0\le t\le T$。未归一化的 $Z$ 满足 $\dot Z=D_\alpha Z$，$Zg_V$ 满足 $\partial_t(Zg_V)=D_{\alpha+1}(Zg_V)$。这是向量变量的热方程分别作用在径向函数和 $y$ 乘径向函数上。故对逼近物用 (2)，根、次数及残数界保持。两族整函数的收敛在 $[0,T]$ 一致，理由如下。

在加热开始时，$P$ 的系数非负，因根全负。又逐系数有 $|[z^k]B|\le A|V|[z^k]P'$，这是把 $B=\sum_i a_i P/(z+r_i)$ 展开所得，其中 $A$ 与逼近次数无关。可以逐步保持如下估计，其中 $A,L_0$ 均为有限常数，
$$
            [z^k]P\le A\frac{L_0^k}{(k!)^2}.
$$
单点由显示级数有此界。缩放与有限乘积保持这种形式，乘积可用 $\binom{k}{j}^2\le 4^k$。而作用 $D_\alpha^l$ 后的第 $k$ 个系数至多
$$
     A\frac{L_0^{k+l}}{(k!)^2}
             \prod_{j=1}^l\frac{k+j-1+\alpha}{k+j}
         \le A\frac{L_0^{k+l}}{(k!)^2}\max(1,\alpha)^l .
$$
故热级数按 $t^l/l!$ 求和后一致受控，$B$ 同理，归一化时 $P_t(0)\ge1$。逐项收敛即得所称的复紧收敛。真实模型的相同级数也由自旋有界直接得到。特别地 $\bar f,\bar g$ 及任意固定阶空间导数在非负实轴紧区间上一致收敛。

## 矩阵比较

尚须证明加热保持 (5)。令 $H[V]=K[V]-d C[V]/2$，用 $H[V_1,V_2]$ 表示其极化。由[真实迹方差的热方程 (3)](hierarchy.md#热方程)，在固定非负紧区间上有
$$
   \dot K[V]=\mathcal L K[V]+(2\bar f-2z\bar h)K[V]
                 +2\bar\ell_V K[\bar U,V]+2d z\bar c_V^2+o(1)|V|^2 .
$$
误差在 $[0,T]$ 一致趋零，仅来自真实系数换成近似系数，包括 $U$ 换成 $\bar U$。从中减去 (3) 的第二式乘 $d/2$，用
$\bar\ell=\bar g-2z\bar c$ 及 $C[\bar U,V]=\bar c_V$ 得
$$
    \dot H[V]=\mathcal L H[V]+(2\bar f-2z\bar h)H[V]
                   +2\bar\ell_V H[\bar U,V]
                   +\frac d2\mathcal D[V]+o(1)|V|^2 .                 \tag{6}
$$

由残数界，$|\bar\ell_V|\le3 A|V|\bar f(0)$，且 $\bar f(0)$ 在有界时间内一致有界。又对 $z>0$ 有
$$
                  C[V]\le A^2|V|^2\bar f(0)/z .
$$
真实 $K[V]\ge0$ 已由[合并后的方差比较](hierarchy.md#构造与结论)证明。给定 $\epsilon>0$，可取固定大 $L$ 使 $H[V]\ge-\epsilon |V|^2/2$ 在 $z=L$ 成立，且这与近似次数无关。

在 $0\le z\le L$ 上考虑 $H_\epsilon[V]=H[V]+\epsilon e^{Mt}|V|^2$，取
$$
                M>1+2\bar f(0)+2|\bar U|\sup_{|V|=1}|\bar\ell_V|
$$
全程一致成立。充分靠后的近似使 (6) 的误差绝对值至多 $\epsilon|V|^2/2$，且由初值 (5) 知 $H_\epsilon$ 初始严格正定。若首次退化，取一单位零方向 $V$，此时 $H_\epsilon[\bar U,V]=0$，且 $\mathcal L H_\epsilon[V]\ge0$，在 $z=0$ 也成立，因为一阶右导数非负、二阶项系数为零。代入 (6) 并用 (4)，得到 $\dot H_\epsilon[V]>0$，矛盾。于是 (5) 全程成立。这里先固定 $\epsilon,L$ 再让逼近次数增大，$M$ 不依赖于 $L$，最后令 $\epsilon\downarrow0$。

## 回到实际模型

按根位置递增排列，重根分开标记。由 $P\to Z$ 的复紧收敛及 $Z(0)=1$，所有根参数有共同的正下界，任一有限区间中按重数收敛至实际根，区间端点避开实际根即可。对残数的线性泛函用一致有界性取子列，使每个有限根的残数收敛，包括在极限中几根重合的情形。

取每个近似根质量 $1/r_i$。其总质量为 $\bar f(0)$，且
$\bar f(z)=\sum_i (1/r_i)\,r_i/(z+r_i)$。在添加无穷远点后取弱极限，若有无穷远质量就会在 $f(z)$ 中出现非负常数。由 $|y| f(z)=|\mathbb E_y S_U|\le\sum U_i$ 知 $f(z)\to0$，故没有该质量。残数一致有界，$\bar g$ 的极限也不含额外常数。由积分恢复 $Z$ 的乘积。逐项非负及 (5) 给出 (1)。同一位置的残数换成其平均不改变 $g$，只使 (1) 的右侧变小。这完成证明。
