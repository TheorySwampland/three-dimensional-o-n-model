# 任意层数的地方试验具有共同常数

**条件推导，待复核。** 接[一次抽样](draw.md)。输入是[微观初势及其地方下界](../analytic/rawlaw.md#结论)、[共同的逐档来源](../analytic/trialsource.md#共同的补读顺序)、[欧氏试验的完整带](../tag/translation.md#得到各层的概率)及[势在自身概率上的共同上盖 (4)](../analytic/triallimit.md#在每一份实际律上有共同上盖)。只需某个预定 $u>2$。末项仍以[有限盒搬运 (1)](../analytic/trialtransfer.md)为条件。下文没有使用驻定律已经有地方试验的假设。

## 结论

令 $(q,G)=(\mu_j,F_j)$，$j\ge0$。按[粗格几何](draw.md#两个半径的选择)取 $C,U,\Lambda,I,J_i$，局部半径 $m(L)=M_0 L^4$，$R\ge C_0 L^4$，$L$ 为充分大奇数。对支在 $y=y'$ 于 $\Lambda\setminus C$ 的质量至多一的表对测度 $\xi$，要求
$$
           \xi_{y'}\le A q_\Lambda,\qquad
           \xi_{y_{J_i}}\le A q_{J_i}
                 \quad (i\in I,\ J_i\subset U),\qquad A\ge1.
$$
记
$$
      S_q=\sum_{i\in I}\delta(\tau_i \Pi_{3L}^{q}G),\qquad
      \ell_q=\log\frac{q_\Lambda(y)}{q_\Lambda(y')},
$$
$\delta$ 为无撇减有撇。则存在与 $j$ 无关的 $K,k,c>0$ 使
$$
           \boxed{\qquad
             \int (S_q-\ell_q)_+\,d\xi
                      \le K A(1+R)^k e^{-cL} .
           \qquad}                                                   \tag{1}
$$
特别在质量至多 $K A(1+R)^k e^{-cL/2}$ 的集合外，$\ell_q\ge S_q-e^{-cL/2}$。目标正驻定概率和[未减势 (1)](../analytic/triallimit.md#未减势)也有这两个结论。关键在于每一步传递正部的一阶积分，最后才由 Markov 换成例外集估计。

## 单步中的联合读数

用[两层记号](draw.md#两个半径的选择) $p,F$ 和 $q,G$。细格按带波浪线的全部半径定义 $S_p,\ell_p$。记
$$
 \begin{aligned}
     A_i&=\sum_{z\downarrow i}\tau_z\Pi_{3\widetilde L}^{p} F
                  +\log k_i-\sum_{e\text{ 在 }i}a_{e,L},\\
     A_i^\infty&=\sum_{z\downarrow i}\tau_z F
                  +\log k_i-\sum_{e\text{ 在 }i}a_{e,\infty}.
 \end{aligned}
$$
含 $\theta$ 的依赖暂不标出。$A_i$ 只读 $i+B_{2L}$ 下的联合记录，因为 $3\widetilde L/B\le6L/5$。先按无限真实联合律，再对 $\theta$ 取平均，记 $a=\mathbf E_\theta E A_i^\infty$。该值与 $i$ 无关。按[来源递推 (1)](../analytic/trialsource.md#一次预测到终端)，正好有
$$
            \mathbf E_\theta E[A_i^\infty\mid Y]-a=\tau_i G,
$$
其中 $Y$ 是全粗表。由[全前缀比较 (1)](order.md#有限截色)及两份势在自己的律上的共同矩和指数尾，有
$$
 \begin{aligned}
        \|A_i\|_u+ e^{c_1 L}\|A_i-A_i^\infty\|_1&\le C_1,\\
        \|\mathbf E_\theta E[A_i\mid Y_\Lambda]-a-\tau_i\Pi_{3L}^qG\|_1
                                     &\le C_1 e^{-c_1 L}
                                        \qquad (i\in I).            \tag{2}
 \end{aligned}
$$
第二行先恢复 $A_i^\infty$ 再用条件期望收缩，因为 $i+B_{3L}\subset\Lambda$。第一行对各 $\theta$ 一致。这里的常数和以下的 $c_1,C_1$ 都允许依赖固定的 $b$。

取 $M=e^{\eta L}$，$\eta>0$ 充分小，$A_i^M$ 表裁到 $[-M,M]$，$S^M=\sum_{i\in I}\delta A_i^M$。对[试验 $T=T_{y,y'}$](draw.md#抽样和对数式)，有
$$
              \int|E_T S^M-S_q|\,d\xi
                        \le C_2 A(1+R)^6 e^{-c_2 L}.                \tag{3}
$$
有撇项直接用 (2)、截幅尾 $C_1^u M^{1-u}$ 及整盒支配。无撇项先在同一粗表 $y=y'$ 和真实粗表分布上作。给定 $y$ 后的试验期望与真实后验期望的差按 $q_\Lambda$ 取一阶，由[同表校准 (4)](draw.md#同表校准)至多 $C M(1+R)^3 e^{-c'L}$。再用 (2) 和同一个截幅尾。把总的一阶误差传到 $\xi$ 时，在距 $C$ 至多 $2m(L)$ 的位置，试验期望与目标预测都只读 $y_{J_i}$，用局部支配。在其余位置两者都可改用 $y'$，见[地方边缘](draw.md#细表的地方边缘)。最后常数 $a$ 在两表间相消。先取 $\eta<c'/4$ 再减小 $c_2$ 即得。

## 正部的一阶递推

令 $\mathcal E(q,G;L,R)$ 为 (1) 左边除以 $A$ 在全部允许的 $A,\xi$ 上的上确界。我们证明
$$
       \boxed{\quad
         \mathcal E(q,G;L,R)
             \le 2\mathcal E(p,F;\widetilde L,2BR)
                           + C_3(1+R)^9 e^{-c_3L}.
       \quad}                                                       \tag{4}
$$
常数对[范围 (1)](draw.md#两个半径的选择)内的一切 $\widetilde L$ 相同。由[准确抽样 (3)](draw.md#抽样和对数式)直接得 $\ell_q\ge E_T H$，因此只须在 (3) 之外上盖
$$
                        \int (S^M-H)_+\,d(\xi T).
$$
$H$ 中的 $h'_e$ 可先换成 $a_{e,L}(\omega')$，记换后为 $H_0$。按[同表校准 (4)](draw.md#同表校准)第二行及有撇边缘，增加的一阶代价为 $C A(1+R)^3e^{-c'L}$。$E$ 中两份 $a_{e,L}$ 逐值相同，因为先决资料都在 $E$，其所读粗表也相同。$I$ 外的整母格在外圈，$k_i$ 不变。细表变化只在 $U$ 下，故 $\widetilde I$ 内除了 $I$ 下的细位，其余细势投影的支撑都不碰变化区，且 $I$ 下的全部细位确实在 $\widetilde I$ 内。这用 $3\widetilde L/B\le 6L/5$ 和 $I=B_{3R+2L}$。于是逐样本有
$$
                \sum_{i\in I}\delta A_i-H_0=S_p-\ell_p .             \tag{5}
$$

在[保留集 (7)](draw.md#细表的地方边缘)上还要求两边所有 $A_i$ 均未截幅，所得事件记为 $D'$。由该处 (6) 对第一种读数的版本和 (2) 的 $u$ 阶矩，
$$
           (\xi T)((D')^c)\le C A(1+R)^6
                                  \big(e^{-c'L}+M^{-u}\big).
$$
在 $D'$ 上用 (5)，且 $\mathbf1_{D'}\,\xi T$ 的细表对子边缘仍满足细格的全部条件，常数为 $2A$。这一部分的正部积分至多 $2A\mathcal E(p,F;\widetilde L,2BR)$。在余集只用
$$
                   |S^M-H_0|\le C (1+R)^3(1+M).
$$
确实 $H_0$ 中 $|\ell_p|\le C(1+R)^3$，因每个细字母的给定其它位正底共同，其余对数均有共同界。这让余集只付一次指数误差，不必对无撇细势在整份试验上要求一阶矩，也不必把继承的细层误差再转成一个小概率。合并即得 (4)。

## 迭代和驻定极限

由[微观初势的一阶版 (3)](../analytic/rawlaw.md#空间平均)，有
$$
            \mathcal E(\mu_*,F_*;L,R)
                          \le K_*(1+R)^{k_*}e^{-c_* L}.
$$
$B=1$ 一步先按 (4) 取 $L/5\le\widetilde L\le L/4$，所以 $\mathcal E(\mu_0,F_0;L,R)$ 满足相同形式，上盖记为 $K_0(1+R)^k e^{-cL}$。固定 $k\ge\max(9,k_*)$，$0<c\le\min(c_3,c_*/5)$。

其余每一步 $B=b$，取固定偶数 $D>0$ 使
$$
                2(2b)^k e^{-cD}\le 1/2.
$$
以 $\widetilde L=L+D$ 使用 (4)。在 $L\ge20D$ 时满足 (1) 所需的半径条件和[抽样半径 (1)](draw.md#两个半径的选择)，且 $2bR\ge C_0(L+D)^4$。若细层已有 (1)，则粗层的常数只需 $K/2+C_3$。故 $K\ge\max(K_0,2C_3)$ 即可对全部 $j$ 归纳。这一方法的空间半径始终为 $M_0 L^4$，无须在每一层取当前地方半径的四次方。选择 $D$ 和最后增大 $L$ 均不改变参数小球。

最后固定 $R,L$ 和目标律 $p_{\rm stat}$ 的任一允许测度 $\xi$。由[固定盒投影的收敛 (3)](../analytic/triallimit.md#未减势)及每个固定字串的正底，所有 $\Pi_{3L}^{\mu_j}F_j$ 在该有限表上逐值收敛到 $\Pi_{3L}^{p_{\rm stat}}F^{p_{\rm stat}}$。概率也逐值收敛，因此对任意 $\epsilon>0$，$\xi$ 至迟在 $\mu_j$ 上满足常数 $(1+\epsilon)A$ 的前提。把 (1) 的有限和送到极限，再令 $\epsilon\downarrow0$，即得目标律的 (1) 及所述例外集版。
