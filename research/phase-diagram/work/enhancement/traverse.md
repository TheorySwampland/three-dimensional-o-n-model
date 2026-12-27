# 异强两块及正交场下的整边与端点磁化

研究推导，待复核。直接使用[沿路添入场腿](reed.md)、[单角的磁响应](../turn/sine.md)和[两块格条件](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)。这里允许两块耦合的次序任意，另付正场下界的代价。

三、四分量有限图，$P=(X,Y)$，另一块 $Q$ 为一轴 $Z$ 或圆周 $(Z,W)$。取两块平方长度之和为一，两块角独立均匀，一轴时用公平号。允许各点活动平方的先验任意且逐点独立。作用为
$$
       \sum_{ij}\left[J_{ij}^P P_i\cdot P_j+
                         J_{ij}^Q Q_i\cdot Q_j\right]
                  +\sum_i (h_i X_i+g_i Z_i)
$$
且所有系数非负。度数至多 $\Delta$，每点的场及入射强度之和至多 $B$。任取非负系数纵坐标多项式 $F=F((X_i)_i)$，其次数不受限制。对 $0<c\le1$ 有
$$
 \boxed{\begin{aligned}
  \inf h_i\ge c\quad&\Longrightarrow\quad
      0\le\operatorname{Cov}(F,P_i\cdot P_j)
               \le C c^{-3}\operatorname{Cov}(F,X_i+X_j),\\
  \inf g_i\ge c\quad&\Longrightarrow\quad
      0\le-\operatorname{Cov}(F,Q_i\cdot Q_j)
               \le C c^{-3}[-\operatorname{Cov}(F,Z_i+Z_j)] .
 \end{aligned}}                                                       \tag{1}
$$
$C$ 只读 $B,\Delta$。测试对 $i\ne j$ 无须是真边。两行所要求的正场下界只在相应块上。此处没有得到撤去场底的估计。

## 一份圆周图的振幅导数

取一块圆周，给定实际长度 $r_i\in(0,1]$，单位坐标 $x_i,y_i$，$C_{ij}=\cos(\theta_i-\theta_j)$，场和边的实际系数为
$$
       H_i=h_i r_i,\qquad K_{ij}=J_{ij}r_i r_j,
                \qquad c\le h_i\le B,\quad\sum_j J_{ij}\le B .
$$
置 $A_{ij}=\operatorname{Cov}(x_i,x_j)$，
$M_i=r_i E x_i$，$T_{ij}=r_i r_j E C_{ij}$，$D_k=r_k\partial_{r_k}$。我们证明
$$
       0\le D_k T_{ij}\le C c^{-3} D_k(M_i+M_j) .                     \tag{2}
$$
所有导数在原强度 $J,h$ 固定时取。由圆周 Ginibre，
$$
         D_k M_i\ge \mathbf1_{i=k} M_i+r_i H_k A_{ik}.                 \tag{3}
$$
若 $k$ 是一端，比如 $k=i$，则 $M_k\ge c_B c r_k^2$，只留本点场即可。$E C_{ij}\le C_B r_k$，这是给定其它角后本点入射总强度至多 $B r_k$ 的结果。因此乘回 $r_i r_j$ 后，直接求导及所有协方差项总计至多 $C_B r_k^2$。只须处理 $k\ne i,j$。

以下把场接到固定零角，按[单角平方](../turn/sine.md#双角的单项比较)取 $m,W_m,w_m,Z$，写
$$
        L_m(a,b)=\int y_a y_b W_m\,d\theta,\qquad
        Z^2 A_{ab}=2\sum_m w_m L_m(a,b)^2 .
$$
记 $m_{H_u}$ 为 $u$ 处场边次数，$N_k(m)$ 为接触 $k$ 的总次数。非负权 $w_m L_m(a,b)^2$ 下，各 $N_k$ 的任意固定阶矩按归一后都有一致上界。具体地，先给定两份实坐标绝对值及各边各颜色的奇偶，按[场腿转移 (3)](reed.md#在一条路上逐个加实指标)取限奇偶的 Poisson 变量，参数之和有界，涉及的颜色数至多 $4\Delta+1$。下文只用二阶。若原权为零，不等式直接按未归一形式理解。

先有相邻点的比较
$$
                       K_{k\ell} A_{a\ell}\le C A_{ak}.             \tag{4}
$$
在左端保留 $N_k\le C_0$ 的部分，取 $C_0$ 大已保留至少一半。于 $k\ell$ 添一枚，只取 $y_k y_\ell$，则
$$
       L_{m+\delta_{k\ell}}(a,k)
                       \ge\int y_a y_\ell y_k^2 W_m\,d\theta
                       \ge c_{C_0} L_m(a,\ell).
$$
最后一步按实坐标展开，其它点积分后在 $k$ 留下次数至多 $C_0+2$ 的单项式，插入 $y_k^2$ 后每个非零偶矩的比有固定正底。再用 $w_{m+\delta_{k\ell}}/w_m=2K_{k\ell}/(m_{k\ell}+1)$ 和平方求和得 (4)。

## 在另一个端点剥一枚实指标

对任意 $a,b,v$，记
$$
                   B_m(a,b;v)=\int y_a y_b x_v W_m\,d\theta .
$$
对任意 $u$ 有
$$
     \sum_m w_m(1+m_{H_u}) B_m(a,b;v)^2
                            \le C c^{-1} r_v Z^2 A_{ab}.             \tag{5}
$$
在 $v$ 处把 $x_v$ 这枚标记配到某一枚普通边或场边。若 $a$ 或 $b$ 恰为 $v$，它不能配到该处的 $y$ 标记。由单点偶矩的配对公式，
$$
 \begin{aligned}
   (N_v+\mathbf1_{a=v}+\mathbf1_{b=v}+1) B_m(a,b;v)
        ={}& m_{H_v} L_{m-\delta_{H_v}}(a,b)\\
            &+\sum_{w}m_{vw} L_{m-\delta_{vw}+\delta_{H_w}}(a,b).
 \end{aligned}
$$
系数为零的项跳过。配到一枚 $vw$ 后在 $w$ 留下的正是一个 $x_w$。用加权 Cauchy，$B_m^2$ 由右边各 $L^2$ 乘同一行系数再除以左边系数上估，此后可略去分母。在第一项去掉一枚场副本，$w_m m_{H_v}$ 变为 $2H_v$ 乘新权。第二项换成新次数 $n$ 后，$w_m m_{vw}$ 变为 $(K_{vw}/H_w)n_{H_w}w_n$。原先另有的 $1+m_{H_u}$ 至多是 $2+n_{H_u}$。用二阶矩及
$$
                   H_v+\sum_w K_{vw}/H_w\le C_B c^{-1}r_v
$$
即证 (5)。这里 $r_w$ 很小时也没有额外的倒数。

在
$$
             \int\sin(\theta_i-\theta_j)\sin(\theta_k-\theta_\ell)
                         W_m\,d\theta
$$
里把第一个正弦拆成两项，分别接一枚 $x_j$ 或 $x_i$ 到场。平方后用两项 Cauchy，换到新次数 $n=m+\delta_{H_b}$，其中 $(a,b)=(i,j)$ 或 $(j,i)$。原权变成 $w_n n_{H_b}/(2H_b)$。剩下的是 $B_n(a,k;\ell)-B_n(a,\ell;k)$。再用 (5) 得
$$
     \operatorname{Cov}(C_{ij},C_{k\ell})
          \le C c^{-1}\sum_{(a,b)}
                  \frac{r_\ell A_{ak}+r_k A_{a\ell}}{H_b}.           \tag{6}
$$
把第二个正弦直接换成 $y_k$，只用场次数一阶矩，得
$$
            \operatorname{Cov}(C_{ij},x_k)
                   \le C\sum_{(a,b)} A_{ak}/H_b .
$$
在 (6) 乘 $K_{k\ell}$ 并对 $\ell$ 求和。第一项用 $\sum_\ell K_{k\ell}\le B r_k$，第二项逐个用 (4)。故 $D_k T_{ij}$ 至多为
$$
             C c^{-1}r_i r_j\sum_{(a,b)}
                            \frac{r_k A_{ak}}{H_b}.
$$
用 $H_b\ge c r_b,\ H_k\ge c r_k$ 和 (3) 得 (2)。

## 一轴的变化

若另一块是一轴，(2) 也成立，$x_i$ 换成符号 $\sigma_i$，$C_{ij}$ 换成 $\sigma_i\sigma_j$。端点和 (3) 同前。写 $m_k=E[\sigma_k\mid(\sigma_v)_{v\ne k}]=\tanh(H_k+\sum_\ell K_{k\ell}\sigma_\ell)$。对 $a\ne k$，
$$
          A_{ak}=\operatorname{Cov}(\sigma_a,m_k)
                         \ge c_B\sum_\ell K_{k\ell} A_{a\ell},
$$
因为在场值有界区间上 $\tanh'$ 有正底，减去相应的线性函数后可用 Ising FKG。对 $k\ne i,j$，
$$
 \begin{aligned}
       |\operatorname{Cov}(\sigma_i\sigma_j,\sigma_k)|
        &\le A_{ik}+A_{jk},\\
       |\operatorname{Cov}(\sigma_i\sigma_j,\sigma_k\sigma_\ell)|
        &=|\operatorname{Cov}(\sigma_i\sigma_j,m_k\sigma_\ell)|\\
        &\le\sum_{a=i,j}
           \bigg(\sum_v K_{kv} A_{av}+C_B r_k A_{a\ell}\bigg).
 \end{aligned}
$$
这里用各自坐标 Lipschitz 常数的非负线性和加减函数本身都不减。对两个函数都这样处理，将同号的两份 FKG 不等式相加、再将异号的两份相加，即得绝对协方差上界。$m_k\sigma_\ell$ 的坐标常数至多是 $K_{kv}+C_B r_k\mathbf1_{v=\ell}$。乘 $K_{k\ell}$ 后求和，再用前述 $A_{ak}$ 下界和 (3) 即可。

## 恢复表律

第一圆周上还需给定表的角协方差。对任意非负系数 $x$ 多项式 $F$，有
$$
     0\le\operatorname{Cov}(F,C_{ij})
            \le C\sum_{(a,b)} \operatorname{Cov}(F,x_a)/H_b .         \tag{7}
$$
确实将 $F$ 的每一单项式按[双角后只接一枚](fold.md#双角后只接一枚)的奇子集展开。单角积分里除 $\sin(\theta_i-\theta_j)$ 外只余实 $x,y$ 标记及 $W_m$。对正弦的两项用 Cauchy，仍将一枚 $x_b$ 接到场。余下平方的权正对应 $\operatorname{Cov}(F,x_a)$，多出 $m_{H_b}/(2H_b)$。每个奇子集在展开后只有实坐标非负单项式积分，因而上述限奇偶 Poisson 论证不变，场次数的均值至多 $1+2H_b$，不读 $F$ 的次数。这样证 (7)。

令 $a_i=|P_i|^2$。给定全表后两块独立，$G=E[F\mid a]$ 不减，表边缘满足格条件，依据是各自角配分对长度的非负混合对数偏导。第一块的 $r_i=\sqrt{a_i}$，第二块的 $r_i=\sqrt{1-a_i}$。由 (2)，第一块的
$C c^{-3}(M_i+M_j)-T_{ij}$ 对表不减，第二块的同一差对表不增。对这些函数与 $G$ 用 FKG，即得 (1) 需要的条件均值部分。第一块的条件角协方差用 (7) 乘回 $r_i r_j$ 后由条件的一次项支付，第二块条件协方差为零。表取端点时对各条件函数用连续延拓即可，或先把先验推到内紧区间再取极限。

## 把场底损失降到一次

实际上 (1)、(2) 中的 $c^{-3}$ 都可换成 **$c^{-1}$**。只需改进圆周图上 (6) 求和的步骤。另一块为符号时上面的证明已经只付一次 $H_k$ 的下界。

仍取 $k\notin\{i,j\}$。对两端的任意一种次序 $(a,b)$，令
$$
 \begin{aligned}
    I_m(a;k\ell)&=B_m(a,k;\ell)-B_m(a,\ell;k),\\
    \mu_{ak}(m)&=\frac{2w_m}{Z^2}\left[
       H_k L_m(a,k)^2+\sum_\ell K_{k\ell} I_m(a;k\ell)^2\right],\\
    S_{ak}&=\sum_m\mu_{ak}(m)
            =D_k M_a/r_a\ \ge H_k A_{ak}.
 \end{aligned}
$$
$m_{H_b}$ 在这个测度下没有预设的次数界。将 $\sin(\theta_i-\theta_j)$ 分两项，仍向 $b$ 点的场移入一枚 $x_b$，暂不拆另一个正弦，则
$$
         D_k T_{ij}\le C r_i r_j\sum_{(a,b)}
                                 \frac{1}{H_b}\int m_{H_b}\,d\mu_{ak}.
                                                                    \tag{8}
$$

只在估计二阶降阶矩时拆另一个正弦。将 $I_m^2$ 用两份 $B_m$ 的平方和乘二上界。这时 $L_m,B_m$ 都是实坐标非负项的积分，去掉同一处的两枚场副本只会增加其值，因为逐项非零时偶次不变且 $x_b^2\le1$。又
$$
      m_{H_b}(m_{H_b}-1) w_m=(2H_b)^2 w_{m-2\delta_{H_b}} .
$$
所以由 (5) 去掉场次数的版本及 (4)，
$$
 \begin{aligned}
  \int m_{H_b}(m_{H_b}-1)\,d\mu_{ak}
    &\le C H_b^2
     \left[H_k A_{ak}
             +c^{-1}\sum_\ell K_{k\ell}
                       (r_\ell A_{ak}+r_k A_{a\ell})\right]\\
    &\le C H_b^2 c^{-2} S_{ak}.
 \end{aligned}
$$
用 $n^2\le1+2n(n-1)$ 及 Cauchy，有
$$
       \int m_{H_b}\,d\mu_{ak}\le C(1+H_b/c) S_{ak}.
$$
现在 (8) 中 $r_b(1+H_b/c)/H_b\le 2/c$，即得改进的 (2)。给定表的 (7) 已经只用一次场底。没有要求各点的实际场可比，场底只对未乘长度的参数取。

在 (2) 中当 $i,j$ 未必是真边时，这一次损失一般不能直接去掉。例取三个点，只有 $ik,kj$ 两条正键，$i,j,k$ 长度均为一。无场时 $T_{ij}$ 是两段一次角系数之积，对 $k$ 的长度导数严格正。把三处场同时取为 $c$ 后，$M_i,M_j$ 的长度导数按有限图解析性为 $O(c)$。

## 同一块的整组场与有限改键

任取非负的增键表 $L_{ij}$，设其最大行和为 $a$，增键后局部总强度和度数仍在前面的界内。记 $E_{J,h}$ 为只列出第一块参数的全图均值，$\mathbf1$ 为常数一。允许 $h$ 有零值。存在只读 $B,\Delta$ 的 $a_0>0,C<\infty$，对 $0\le t\le1$ 和 $0\le a\le a_0$ 有
$$
          E_{J+L,h+t\mathbf1} F
                 \le E_{J,h+\sqrt{t^2+C a}\,\mathbf1} F .            \tag{9}
$$
对第二块同样改动，比较方向反过来。特别地，若有正场下界 $t$，新增齐次场至多为 $C\min(\sqrt a,a/t)$。两块的外侧参数全程可以任意固定，不读图的体积。

确实对含场块沿 $J+sL$ 增加强度，改用逐渐减小的场 $h+\sqrt{t^2+C(1-s)a}\,\mathbf1$。先将场上界放大二，根号至多二时可在上述改进的 (1) 中以根号的一半作 $c$。取 $C$ 大于相应常数的四倍，再令 $a_0\le1/C$，即可保证沿路导数非正。第二块用同一条路时，沿路导数非负。$t=0$ 用有限图连续性。
