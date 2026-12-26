# 两份偏移表在对数几率坐标中的二次费用

研究推导，待复核。用[两份偏移表](../centerstep/order.md#同一计划的矩)的三维最近邻模型，$N\ge5$，$m_*(\beta)=0$。先在任意偶周期长方体上固定两个正交平面，$n$ 为体积，$t>0$ 为沿时间在其一加入的化学势。保留其余坐标和每点两平面总平方半径 $d_i$ 为共同资料 $D$，其真实偏移律为 $\gamma_t$。第一平面平方半径记为 $x_i$。令
$$
      v_i=x_i/d_i,\qquad L(v)=\log\frac{v}{1-v},\qquad
      a=4/Q,\quad r=\frac1{1-a},\quad e=\tfrac52 a-3a^2,\quad
                      B=\frac{4a+2e}{3}
$$
其中 $Q>642/31$ 充分接近端点。资料的零半径和 $v_i$ 的端点均为零测集。

## 结论

设 $X,Y$ 分别为第一、第二平面加偏移时的第一平面平方半径表，$\mathbb E_\circ$ 含按点平均。可保留共同资料并令 $X\ge Y$，使任意 $\epsilon>0$ 都有
$$
 \boxed{\qquad
     \limsup_n\mathbb E_\circ
               [L(X_i/d_i)-L(Y_i/d_i)]^2\le C_\epsilon t^{B-\epsilon}.
         \qquad}                                                     \tag{1}
$$
上极限沿各周期都趋于无穷的列。$B$ 可取到 $0.50482$，与[原坐标的二次费用](../response/ladder.md#二次场逐级下降)相同。它同时控制 $\log(X_i/Y_i)$ 和 $\log[(d_i-Y_i)/(d_i-X_i)]$ 的二次费用。这里未给出沿输运直段的熵或映射微分预算。

记 $b=t^4$，
$$
             l(v)=\log\frac{v+b}{1-v+b},
                 \qquad R=\log((1+b)/b).
$$
以下先证 $l$ 版。给定 $D$，$m$ 为零偏移分割律，$p,q$ 为两种偏移的分割律。$m$ 在 $v$ 坐标上满足 FKG 格条件，且在 $v\mapsto1-v$ 下不变，$p/m$ 不减、$q/m$ 不增。用 $\mathbb E$ 表示含共同资料的期望。沿用
$$
       D_{\rm KL}(\gamma_t\Vert\mu_D)\le Cnt^2,\qquad
       \mathbb E D_{\rm KL}(p\Vert m)\le Cnt^2,                    \tag{2}
$$
其中 $\mu_D$ 是普通零场资料律。见[分割与倾斜](../center/exchange.md#半径平方的单纯形)。对 $q$ 同样成立。

## 用有界场逼近对数几率场

引入两类分割扰动，
$$
 m^x_u\propto m e^{u\sum_i d_i(v_i-1/2)},\qquad
 m^l_s\propto m e^{s\sum_i d_i l(v_i)} .
$$
有常数 $K,c>0$ 使得 $0\le s\le c/R$ 时，
$$
         m\preceq m^l_s\preceq m^x_{K R s},\qquad
 \log m e^{s\sum_i d_i l(v_i)}
          \le C\log m e^{K R s\sum_i d_i(v_i-1/2)}.                \tag{3}
$$
序号指随机序。负 $s$ 对应反向。所有常数与 $D$ 无关。

首先，给定其它 $v_j$，$m$ 的单点条件密度相对于 $[0,1]$ 上均匀律有一致正上下界。删去该点的两层角作用后此坐标均匀，放回的能量一致有界。边缘密度也有同样的界。第一处序关系用 FKG。比较第二处时可在相同其余坐标下先看单点条件律。基准下半段事件 $\{v_i\ge w\}$ 的概率在加场 $s d_i l(v_i)$ 时增量至多为 $C s d_i R\, w(1-w)$，因为场斜率的期望导数是与该事件的协方差，且 $sR$ 有界。加场 $u d_i v_i$ 时相应增量至少为 $c_1 u d_i w(1-w)$，只需 $u\le1$。后者用条件密度下界及
$\int_0^w\int_w^1(y-x)\,dy\,dx=w(1-w)/2$。
先定 $K$ 大再定 $c$ 小，单点序关系成立。各律的单点条件随其余坐标不减，故共用分位数作逐点更新并取平衡即得第二处序关系。固定有限图上更新收敛由单点正下界保证。

对边缘密度比 $A=dm^x_{u,i}/dm_i$，FKG 给 $A$ 不减。对任意非减 $A$ 都有
$$
        \operatorname{Cov}_{m_i}(l,A)
             \le C R\operatorname{Cov}_{m_i}(v,A).
$$
按阈值指示函数分解 $A$，用刚才的上下界即可。$m_i l=m_i(v-1/2)=0$，故取 $u=K R s$，由上面的随机序得
$$
        m^l_s\sum_i d_i l(v_i)
                  \le C R\, m^x_{K R s}\sum_i d_i(v_i-1/2).
$$
积分得 (3)。再按 $\gamma_t$ 平均，用熵变分、(2) 及[易平面体增压](../centerstep/axis.md#中段用两层圆周图)，
$$
       \limsup_n n^{-1}\mathbb E
              \log m e^{s\sum_i d_i l(v_i)}
                      \le C\big[t^2+(K R s)^r\big].                 \tag{4}
$$

## 转角速度在小半径处的因子

证明对 $0\le u\le1$，
$$
 \boxed{\quad
    \limsup_n \inf\mathbb E_\circ
       d_i^{-2}\left|l(v_i)-l(v_i')\right|^4
           \le C_\epsilon t^{-\epsilon}(t^2+u^r)^e .
       \quad}                                                      \tag{5}
$$
此处计划两端分别取 $m^x_u,m^x_{-u}$，资料同为 $D$。按[中段旋转](../centerstep/axis.md#中段用两层圆周图)，用 $z_i,z'_i$ 记两面复坐标，在条件球面图加
$$
             u\sum_i |z_i\cos\theta+z_i'\sin\theta|^2,
                        \qquad 0\le\theta\le\pi/2.
$$
按 $\gamma_t$ 恢复 $D$，所得律为 $\rho_\theta$。记
$\displaystyle p_i=\mathbb E_{\rho_\theta}[\Re(z_i\bar z'_i)\mid v,D]$。
它非负。原坐标 $x_i$ 的条件速度为 $-2p_i$，并由[四次谐波的熵界](../response/entropy.md#四次谐波及定心参数)代入所引中段旋转的 (4) 得
$$
             \limsup_n\mathbb E_\circ p_i^4\le C(t^2+u^r)^e.         \tag{6}
$$
所有 $\theta$ 的常数及有限体积余项相同，这是整体旋转和熵变分在同一零场图上的估计。

现在固定 $D$ 除第 $i$ 点外的部分，并固定 $v_{j\ne i}$。记 $d=d_i,\ v=v_i,\ x=dv,\ y=d(1-v)$。角图只用 $d,v$，不用余下分量在此点的方向。记 $p_i(d,v)$ 为相应的条件均值。则
$$
      0\le\frac{p_i(d,v)}{x y}
        \le C_\epsilon t^{-\epsilon}
                \inf_{\substack{1/4\le d'\le1\\1/4\le v'\le3/4}}
                           p_i(d',v')+C t^4 .                       \tag{7}
$$
确实删除第 $i$ 点两层的入射作用及竖边，以余图角配分归一。分母有一致上下界。分子在 $x,y$ 上有非负幂级数，每项含 $x y$。将余图连同入射作用作角 Fourier 展开，竖边非负，插入 $\Re(z_i\bar z'_i)$ 后两面在该点仍分别需正负角次数平衡，故两个平方半径都至少一次。单点作用中不含角的部分在比值里去掉。除去 $xy$ 后超过总次数 $k$ 的尾部一致至多为 $C^{k+1}/k!$，可在 $x=y=1$ 用入射作用的指数级数。超过次数 $k$ 需要至少 $k$ 次入射或竖边，未展开的余图是普通正权角律。取
$$
           k=\left\lceil K_0\log(1/t)/\log\log(1/t)\right\rceil
$$
且 $K_0$ 足够大。在指定中段两变量都离零，比较有限个次数只付 $e^{Ck}$，得 (7)。特别 $p_i/(xy)$ 本身还由统一常数控制。

因 $l'(v)\le1/[v(1-v)]$，
$$
     d^{-2}\left|2 l'(v)p_i/d\right|^4
                         \le 16 d^2 \left[p_i/(xy)\right]^4.        \tag{8}
$$
故小 $d$ 时不需要负矩。要用 (6) 仍需说明 (7) 中的中段值如何平均回原资料。

## 保持真实共同资料的权重

给定 $D$ 在第 $i$ 点外的全部资料，按零偏移分割在删去第 $i$ 点的四轴后再加上述旋转场，取其余 $v$ 的律记为 $\lambda$。这里边强用其余各自的 $d_j$。对任意给定的 $d_i$，$\rho_\theta$ 下 $v$ 全表的条件律同 $\lambda\otimes dv_i$ 之间的密度比有一致正上下界，因恢复的作用只在入射边和本点，且有界。余下坐标的普通作用在固定资料时已消去。

对 $\gamma_t$ 中的 $d_i$，用[真实偏移的分色配对](../centerstep/slope.md#访问数和小半径)。可在给定 $D$ 的其它各点时保留全图的分色访问次数。若四轴以外的坐标方向也在资料中，须先对它们的普通实边只保留实作用。具体地，用两张平面的角 Fourier 展开，余下轴的**整组**半径记为 $\sqrt{1-d_j}$。给定其余点的这些方向，第 $i$ 点余轴方向按均匀先验积分。再在其余各点对两面分割积分。角流计数及余轴实边均非负，给定两面在 $i$ 的总到访数 $m_i$，则 $d_i$ 条件密度正比于
$$
          d^{1+m_i}(1-d)^{(N-4)/2-1}\,b_i(d),
                 \qquad c\le b_i(d)\le C .
$$
这里 $b_i$ 只来自第 $i$ 点余轴的入射边，常数一致。独立角 Fourier 计数在每点须用幂级数的入、出箭头数，在各面平衡后每对给一次平方半径。该 $m_i$ 是第一、第二平面两种颜色的访问数和。

所以条件于其它资料时，有
$$
      \Pr_{\gamma_t}\{d_i\ge1/4\mid D_{\ne i}\}\ge c,\qquad
      \Pr_{\gamma_t}\{d_i<b'\mid D_{\ne i}\}\le C(b')^2
                                      \quad(0<b'<1).                \tag{9}
$$
事实上去掉 $b_i$ 的分布是 $\operatorname{Beta}(2+m_i,(N-4)/2)$，随 $m_i$ 随机序增大，估计对任意次数统一。恢复 $b_i$ 只付固定倍数。

于是对 (7) 的中段下确界的四次方，先在 $\lambda$ 下积分。用 (9) 把 $d_i$ 限在 $[1/4,1]$，再用上述密度比把 $v_i$ 也限制在中段，所付至多为 $C$ 乘真实 $\rho_\theta$ 下 $p_i^4$ 的条件均值。结合 (6) 至 (8)，并缩小所用的 $\epsilon$，得到
$$
         \limsup_n\mathbb E_\circ d_i^{-2}
            |2 l'(v_i)p_i/d_i|^4
                        \le C_\epsilon t^{-\epsilon}(t^2+u^r)^e .
$$
对每个固定有限图和 $D$ 按[逐步重抽条件角](../center/turn.md#平方半径与半径的两种代价)构造两端耦合。对 $l(v_i)$ 的一阶项用上式的条件速度，总二阶余项趋零，因为固定 $t$ 时 $l$ 光滑有界。为避免先对资料取 $d_i^{-2}$ 负矩，先将权截成 $\min(d_i^{-2},K)$，取极限计划后再送 $K\to\infty$，左侧用单调收敛，速度项直接用上述估计。由此得 (5)。

## 逐级减少场

在每份资料上，用坐标 $l(v_i)$ 作[一步格熵 (2)](../response/ladder.md#一步格熵)。这是紧区间上的保序光滑双射，密度变换中的单点因子保留格条件。一步的单向费用取
$\sum_i d_i^{-2}(l(v_i)-l(v'_i))_+^4$。
在该文证明中每点的正权不同不影响互补主子式。基准场改为 $s d_i l(v_i)$，所以格熵中由场支付的项为
$s\sum_i d_i(l(v_i)-l(v_i'))_+$。

从 $s=c/R$ 逐次对半至 $s_0\in[t^{2/r}/R,2t^{2/r}/R)$。每次用当前表和 $m^l_s$ 作这一步，留下逐点较小的表。记 $\Delta_i$ 为本步 $l$ 坐标的向下位移。当前表对 $m$ 的条件熵平均始终至多 $Cnt^2$，并有
$$
                     \mathbb E_\circ d_i\Delta_i\le Ct^2/s .
$$
首步无上级，只用 $\Delta_i\le2R$。由 (9) 得 $d_i<t^{1/2}$ 的概率为 $O(t)$。因此首步的二次费用至多 $C R^2(t+t^{3/2})$。

每个后续步骤的开始表随机序不大于 $m^l_{2s}$，目标表不小于 $m$。最优的单向四次费用至多为在 $m^x_{2K R s},m^x_{-2K R s}$ 间的比较费用，用 (3) 和保序耦合粘合即可。用 (5)，然后用 Hölder，
$$
 \begin{aligned}
       \limsup_n\mathbb E_\circ d_i^{-2}\Delta_i^4
                          &\le C_\epsilon t^{-\epsilon}
                                       [t^2+(2K R s)^r]^e,\\
       \limsup_n\mathbb E_\circ\Delta_i^2
                          &\le C_\epsilon t^{-\epsilon}
                              (t^2/s)^{2/3} (R s)^{r e/3}.
 \end{aligned}
$$
两份费用使用同一计划，且 $(d_i\Delta_i)^{2/3}(d_i^{-2}\Delta_i^4)^{1/3}=\Delta_i^2$。第二行的 $s$ 幂严格为负，故二次范数按级求和只需末级的固定倍数。

最后用 $s=0$ 的格熵一步，实际输出 $m$ 表。其单向四次费用由 (5) 至多为 $C_\epsilon t^{2e-\epsilon}$。逐点较大者 $U$ 相对 $m$ 的条件熵平均至多 $C n t^2$，故用 (4) 在 $s_0$ 处作熵变分，单向一次费用
$\mathbb E_\circ d_i\Delta_i=\mathbb E_\circ d_i[l(U_i)-l(v_i')]$
至多为 $C Rt^{2a}$。这里 $U_i$ 指较大者的 $v$ 坐标，$v'$ 取 $m$，后者的 $l$ 均值零。相同的 Hölder 给二次费用至多为 $C_\epsilon t^{B-\epsilon}$。

交换两面并改用 $1-v$，可把上述单向计划从 $m$ 接到 $q$。按[原计划的可测选择和保序](../centerstep/order.md#最优输运的一条格条件)，在 $l$ 坐标中对两端应用单向平方代价，得保序最优计划。故绝对平方费用也有相同上界。所有中间步骤的计划可先条件于 $D$ 选择，如[格熵递降](../response/ladder.md#二次场逐级下降)，加权单向代价在每个固定资料的紧盒上连续。

## 去掉端点正则化

在实际偏移分色计数下，给定 $i$ 处两面到访数 $j,k$，$v_i$ 服从 $\operatorname{Beta}(1+j,1+k)$。因此 $v_i$ 和 $1-v_i$ 都随机支配 $\operatorname{Beta}(1,1+j+k)$。后者密度至多为 $1+j+k$，平均访问次数一致有界，由[真实偏移的访问数截断证明](../centerstep/slope.md#访问数和小半径)中普通律的指数矩及偏移律的熵界得出。故两端各有
$$
           \mathbb E_\circ |L(v_i)-l(v_i)|^2
                  \le C \int_0^1\log^2(1+b/v)\,dv\le C' b .
$$
同一保序计划满足 (1)。若需要一份计划对任意 $\epsilon$ 适用，固定图上直接取 $l$ 坐标的单向平方最优保序计划即可，因为比较构造只用于给其费用作上界。
