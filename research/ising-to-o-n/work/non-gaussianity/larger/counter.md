# 固定第一对后用一个反号源检验稀疏内胞

**研究推导，待复核。** 用[留在一侧的完整路径](../slow/half.md#改动一侧的完整路径)的三维临界最近邻球面模型、偶周期磁化率端点，$N=3,4$。先送热力学极限。以下在一张共同余图检验许多相隔的内胞，对二荷的纪录指数只要求 $3/2<\rho<3$。这里不用 W，也无需二荷平方在三维近点可积。

## 共同终窗

取 $k$ 枚边长 $s_i$、中心 $o_i$ 的格胞 $D_i$，均在固定格点镜面的开正侧。取[宽二荷纪录](../twoplane/regular.md)，即固定 $C_0$，要求
$$
          b_l\le C_0(s_i/l)^\rho b_{s_i}\qquad(1\le l\le s_i).
$$
把所有镜像胞也列入表中，仍用 $s_i,o_i$。令
$$
    e=\max_i\sum_{j\ne i}
                    \frac{(s_i s_j)^{1/4}}{\sqrt{|o_i-o_j|_\infty}} .
$$
另要求任两中心距至少 $100\max(s_i,s_j)$。原来每胞取
$$
    f_i=\frac{\mathbf1_{D_i}}{|D_i|\sqrt{g_{s_i}}},\qquad
                   Q=\sum_{i=1}^k f_i .
$$
以下 $Q$ 不包括镜像。用 $V_q(f,g)$、$\mu^q_{f,g}$ 表[真实时间普通桥](../traceaxis/active.md#普通链的绝对时间)及其质量，$q$ 是扣完固定有限条旧桥后的同一张余图。旧桥两端取格点或总质量一的非负窗，联合未归一测度记为 $\Pi$。以 $E$ 表旧桥全留在镜面开负侧，周期图同时避开对面的另一张镜面。记 $m_s=s^3 b_s$。给定 $a,A>0$，对于任意 $M>0$，只须 $e$ 充分小，各 $s_i$ 充分大，有
$$
 \boxed{\quad
   \Pi\left\{E,\,
       \prod_i V_q(f_i,f_i)\ge a^k,\quad V_q(Q,Q)\le A k,\quad
       \sum_i\frac{1}{m_{s_i}}\int T_{D_i}\,d\mu^q_{Q,Q}\le c k
        \right\}\le C\exp(-Mk).
       \quad}                                                     \tag{1}
$$
$c>0$ 可只依赖 $a,A,\rho,C_0$ 和模型，与 $M$ 无关。门槛允许依赖 $M$，常数不随 $k$ 增长。可以先固定任意有限表再取足够大的偶周期。若 $k$ 不小于 $\log R$ 的固定正倍数，可支付任意固定的多项式筛选、选胞和端点混合费用。对任一子表也可把 $Q$ 改成该子表的和，再用 (1)，对所有正比例子表只需另付 $2^k$。本页的下界测量共同终窗，不将两根 $Q$ 腿强行留在标记胞。

## 每胞一枚随机真点

在各胞独立均匀取真点 $x_i$，用 $\mathbb E_x$ 表平均。写
$$
 P_i=\frac{\delta_{x_i}}{\sqrt{g_{s_i}}},\qquad
 Z_i=z_{P_i}\bar z_{f_i},\qquad
 l_i=\langle Z_i\rangle,\qquad
 c_i=\frac{\langle Z_i^2\rangle}{l_i},\qquad
 U_i=z_{P_i}/c_i,\quad W_i=\bar z_{f_i}.
$$
无下标读数均用原图，$q$ 下用相同的窗和数值 $c_i$。可直接用无限体积常数，以下在周期逼近中允许固定余量。由[同一八分体 (1)](octant.md)及[普通增长 (1)](../twoplane/regular.md#结论)，
$$
                 l_i\asymp1,\qquad c_i\asymp b_{s_i}/g_{s_i}.       \tag{2}
$$
这两式逐个 $x_i$ 成立。普通行和下界可取朝胞内的八分体。对实数 $t$，令
$$
       A(t)=\left(\prod_i Z_i\right)
                    e^{\bar z_Q}\prod_i(1-tU_i),\qquad
       A_q(t)=\langle A(t)\rangle_q .
$$
由荷平衡，$A_q$ 是次数至多 $k$ 的多项式。它的常数项非负。常数项严格正时
$$
                 A_q(t)=A_q(0)\prod_{j=1}^k(1-t\lambda_j),
                         \qquad \lambda_j\ge0.                    \tag{3}
$$
确实在[平面荷源稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)中正源用变量 $p$，负源用 $-v$，得到关于 $p,v$ 的实稳定逼近。固定 $Z_i$ 用正负各一次方向微分，负腿的符号移到外侧。代入负源 $-v=Q$，所有正源从零起。每个新正腿用 $1+u_i\partial_{P_i}/c_i$ 后将原正源置零，仍实稳定，理由见[中心化乘积](../slow/center.md#先截去重复项)或[实稳定微分界](../slow/array.md#实稳定多项式的一项微分界)。令 $u_i=-t$，所有系数在 $-t$ 下非负，有限逼近取极限即得 (3)。背景和新增真点腿分开标号。这里的实根性也逐个 $x_i$ 成立。

## 余图的正参数上界与实根下界

对 $T>0$ 固定，每一张余图和每一真点表上，
$$
 0\le A_q(-T)
  \le 2^k\prod_i\left(V_q(P_i,Q)+
                   \frac{T}{2c_i}\langle z_{P_i}^2\bar z_Q^2\rangle_q
              \right).                                            \tag{4}
$$
为见此，把 $A_q(-T)$ 中每项原有的 $k$ 个负腿 $\bar z_{f_i}$ 去掉，仍保留 $e^{\bar z_Q}$。原来有 $n_i\ge1$ 枚第 $i$ 种负腿的项，现在系数变为原来的 $1/\prod_i n_i$。总数不超过 $2k$，故 $\prod_i n_i\le2^k$，去掉以后多出的项也非负。剩下的量是
$$
                    \left\langle e^{\bar z_Q}
                             \prod_i (z_{P_i}+T z_{P_i}^2/c_i)
                         \right\rangle_q .
$$
按[固定反号源下的同号逐组 Rayleigh 比较](../traceaxis/direction.md#一条可用的多标签比较)，各正号组可以整组拆开取上界。具体地，固定负源以后只需对非负系数实稳定正源多项式依次微分，每次都使其它正方向的对数导数不增。在正实点比较每一组的一次或两次微分与去掉其余组时的比，再令各源降至零即可。未插入任何正腿时配分为一。每组的两次微分保留 $\langle z_{P_i}^2\bar z_Q^2\rangle_q/2$，不将同组两枚腿拆开。这就给出 (4)。

现在才对 $x_i$ 平均。$A_q(0)$ 的原有背景变为 $\prod_i |z_{f_i}|^2$，由[两块的正关联](../../os/vector/cluster.md#振幅单调差与正链权)及角度 Ginibre，
$$
              \mathbb E_x A_q(0)\ge\prod_i V_q(f_i,f_i).
$$
确实给定前两轴振幅，逐个 $|z_f|^2$ 展成非负加权的余弦项，任一乘积仍有同样的展开。先在该块内用角度正关联，再对递增的条件均值用振幅正关联。此步是 $N=3,4$ 的用处。由 (2)、(4) 和一次实际时间切口，
$$
 \begin{aligned}
       \mathbb E_x A_q(-T)
          &\le 2^k\prod_i
          \left(V_q(f_i,Q)+\frac{CT}{m_{s_i}}\int T_{D_i}\,d\mu^q_{Q,Q}\right)\\
          &\le \left[\frac2k
             \left(V_q(Q,Q)+CT\sum_i\frac1{m_{s_i}}
                                      \int T_{D_i}\,d\mu^q_{Q,Q}\right)\right]^k .
 \end{aligned}                                                       \tag{5}
$$
在 (1) 的三个数值条件下，先选 $T$ 大，再取 $c\le1/(CT)$，则 $\mathbb E_x A_q(0)\ge a^k$、$\mathbb E_x A_q(-T)\le [2(A+1)]^k$。取 $B=4(A+1)/a$。真点表满足 $A_q(0)>0$ 和 $A_q(-T)\le B^k A_q(0)$ 的部分对 $\mathbb E_x A_q(0)$ 至少贡献 $a^k/2$。要求 $1+T/2>B^2$。则由 (3) 这些表上至多 $k/2$ 枚 $\lambda_j\ge1/2$。

令 $0<\eta<1/4$。在 $1-\eta\le t\le1+\eta$ 上，对于 $\lambda<1/2$ 有 $|1-t\lambda|\ge3/8$。对任意 $\lambda\ge1/2$，$\log|1-t\lambda|$ 在同一区间的均值至少为 $\log(\eta/2)-1$，因为 $\log|t-r|$ 的区间均值在 $r=1$ 取最小。于是对保留的真点表用 Jensen，再平均得到
$$
          \frac1{2\eta}\int_{1-\eta}^{1+\eta}
                    \mathbb E_x|A_q(t)|\,dt\ \ge\ (c_a\sqrt\eta)^k . \tag{6}
$$
(6) 是对每张符合条件的余图的下界，允许各余图在不同的真点表和不同的 $t$ 上有贡献。

## 原图镜像平方的上界

以下不平均真点。写 $\Theta$ 为镜面反射和复共轭。将镜像胞指标写成 $i'$，规定 $Z_{i'}=\Theta Z_i,\ U_{i'}=\Theta W_i,\ W_{i'}=\Theta U_i$，故 $U$ 总为正腿，$W$ 总为负腿。令
$$
 Z=\prod_i Z_i Z_{i'},\qquad \mathcal L(H)=\langle Z H\rangle/\langle Z\rangle,
           \qquad G_{ij}^Z=\mathcal L(U_i W_j)
$$
其中 $Z$ 的乘积取原来的 $k$ 项，$G^Z$ 的指标遍历加倍表。由[单次背景的递推 (6)–(8)](../slow/double.md#从局部读数到全表)，
$$
       0<\langle Z\rangle\le C^k,\qquad
       \max_i |G_{ii}^Z-1|\lesssim e,\qquad
       \max_i\sum_{j\ne i}
             (\sqrt{G_{ij}^Z}+\sqrt{G_{ji}^Z})\lesssim e .           \tag{7}
$$
说明为何这里允许 $\rho\ge3/2$。每胞恰好一份背景，不用该文的双次。未放背景时，本胞一对的均值由 (2) 上下有界。放好本胞背景以后，仅在本胞计算时 $G_{ii}^{Z_i}=1$ 是定义。各胞在距自身固定倍数 $s_i$ 的六个面上的净一荷反射范数有上界，无背景时只需单腿和体积窗，背景后 $Z_i W_i$ 用普通配对，$Z_i U_i$ 用[分离二荷和体积窗](../offdiagonal/window.md#结论)，镜侧同理。这一比较使用 $c_i\asymp b_{s_i}/g_{s_i}$，不要求荷比有正底。两胞间由[远处预测](../../continuity/prediction.md#结论)有该文 (7) 的平方根费用。其带背景的四标签递推 (8) 将所有经过异胞的费用作步列求和，一步费用的最大行和为 $O(e)$，遂得 (7)。没有在同胞复制两枚二荷，也没有对短距二荷二点求和。

### 在镜像两侧先加源

设 $y=(y^+,y^-)$ 对应 $4k$ 个变量，令
$$
       P(y)=\mathcal L\exp\left(\sum_j y_j^+ U_j-\sum_j y_j^- W_j\right).
$$
由于负源取反，这是实稳定多项式的局部一致极限。被预先加场的指标组 $D$ 为镜像胞的正腿及原胞的负腿，方向 $v$ 在这两类分别为 $1,-1$，其余为零。余下的指标组 $I$ 与 $D$ 按同胞配成一对一。令 $0\le r\le1$，
$$
             K_{ab}(r)=-\partial_a\partial_b\log P(rv),\qquad
                          B_{ab}(r)=\sqrt{K_{ab}(r)} .
$$
$P(rv)\ge1$ 由荷表非负性。由[实稳定三阶微分界 (4)–(5)](../slow/array.md#实稳定多项式的一项微分界)，$K_{ab}\ge0$，并有逐项的
$$
       |B_{ab}(r)-B_{ab}(0)|
          \le\int_0^r\sum_{d\in D}B_{ad}(u)B_{db}(u)\,du .           \tag{8}
$$
符号不同的方向也适用，因为先逐项取绝对值。可用 $K_{ab}+\varepsilon$ 开根再送 $\varepsilon$ 至零。

初值的同号块为零，异号块为 $\sqrt{G^Z}$，根号逐项取。于是 $B_{DD},B_{II}$ 最大行和均为 $O(e)$，$B_{ID}$ 与配对单位矩阵之差的行和及列和也都是 $O(e)$。由 (8)，$B_{DD}$ 最大行和被初值加上自身平方的积分上控，故保持 $O(e)$。继而 $B_{ID}$ 对应的行列和保持有界，且相对初值的变化为 $O(e)$。最后 $B_{II}$ 最大行和有界，其去掉对角后的行和为 $O(e)$，因为 $B_{ID}B_{DI}$ 与单位阵之差的行和为 $O(e)$。对数在零点无一次项，对二阶沿线积分可得
$$
     1\le P(v)\le\exp(Ck e),\qquad
       \partial_i\log P(v)=
         \begin{cases}
                  1+O(e)& i\in I\ \text{为正腿},\\
                 -1+O(e)& i\in I\ \text{为负腿}.
         \end{cases}                                                \tag{9}
$$
后两式中同胞配对的 $K_{id}=1+O(e)$，其余项的行和为 $O(e)$。

### 加源以后只读每胞一个最高次

对 $i\in I$，令 $R_i=U_j$ 或 $-W_j$ 为 $P$ 中带符号的实际腿，$\sigma_i$ 分别为 $1,-1$。记 $\mathcal L_v$ 为以 $P(v)$ 归一的加源泛函。多仿式
$$
      D(p)=\mathcal L_v\prod_{i\in I}
                    \big[1+p_i(R_i-\sigma_i/t)\big]
$$
是实稳定的。先用 $1+p_i\partial_i$ 再在 $v$ 特化，居中用[分式线性代换](../slow/center.md#用实根读最高项)，常数项一。对不同的 $i,j$，$-\partial_i\partial_j\log D(0)=K_{ij}(1)$，对角元为 $(\partial_i\log P(v)-\sigma_i/t)^2$。故
$$
          D(z\mathbf1)=\prod_{l=1}^{2k}(1+\xi_l z),\qquad
             \xi_l\in\mathbb R,\qquad
          \sum_l \xi_l^2\le C k(\eta^2+e^2)
$$
在 $|1-t|\le\eta$ 成立。非对角项用 $B_{II}$ 去掉对角后的每行和为 $O(e)$，故平方和为 $O(e^2)$。几何平均给出最高次系数至多 $[C(\eta+e)]^{2k}$。由 (7)、(9) 得
$$
         \langle A(t)\Theta A(t)\rangle
            =\langle Z\rangle P(v)
                 \left(\prod_{i\in I}(-t\sigma_i)\right)
                           [z^{2k}]D(z\mathbf1)
            \le [C(\eta+e)]^{2k}.                                  \tag{10}
$$
这对所有真点表逐个成立。在有限周期逼近里先将 (7) 的小量门槛留出固定余量，所有表在固定格胞时只有有限种。

## 与旧路径拼合

固定 $x,t$，由[留侧路径的平方界](../slow/half.md#改动一侧的完整路径)及 Cauchy，
$$
        \int_E |A_q(t)|\,d\Pi
                   \le C\sqrt{\langle A(t)\Theta A(t)\rangle}.
$$
确实给定镜面后，正侧用原图对 $A(t)$ 作条件平均，旧路径的密度在镜面上具有一致二阶界。这里原正侧读数可以为复数，反射平方带共轭。先对 $t$ 和真点表平均，再对 (1) 中的事件用 (6)、(10)。取 $e\le\eta$，所得概率质量上界为 $C(C'\sqrt\eta)^k$。先按 $M$ 取 $\eta$ 充分小，再设定几何门槛，就得 (1)。
