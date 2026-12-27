# 一次粗化的地方抽样，同时保留细表对子

**研究推导，待复核。** 接[有限截色和共同外圈](order.md)。采用[一次外圈试验](../trial/color.md)的做法。下文把粗化拆成逐次 Jensen 不等式，以便使用[各层势的共同矩 (4)](../analytic/triallimit.md#在每一份实际律上有共同上盖)。$\delta$ 为无撇减有撇。每次只对一组细表调用一次地方下界。

## 两个半径的选择

以 $p,q$ 分别表示细、粗字母律，$B$ 表粗格边长与细格边长之比。可以是 $\mu_i\to\mu_{i+1}$、$B=b$，也可以是 $\mu_*\to\mu_0$、$B=1$。后一情形母格输入是已经组合的一个大字母。细、粗势分别记 $F,G$，取[微观初势](../analytic/rawlaw.md#结论)及[准确的来源递推 (1)](../analytic/trialsource.md#一次预测到终端)。粗格上用
$$
   C=B_{2R},\quad U=B_{3R},\quad\Lambda=B_{8R},
        \quad I=B_{3R+2L},\quad J_i=i+B_{m(L)},\qquad
        m(L)=M_0 L^4,\qquad R\ge C_0 L^4 .
$$
取 $L$ 充分大的奇数。细格上按相同公式定义 $\widetilde C,\widetilde U,\widetilde\Lambda,\widetilde I,\widetilde J_z$，换用
$$
       \widetilde R=2BR,\qquad
       \begin{cases}
         L\le\widetilde L\le 21L/20,& B=b,\\
         L/5\le\widetilde L\le L/4,& B=1,
       \end{cases}                                                  \tag{1}
$$
$\widetilde L$ 同样取奇数。$B=1$ 时 $\widetilde J_z$ 和细格允许的最小 $\widetilde R$ 用初势的原常数，$B=b$ 时两层共用 $M_0,C_0$。先取 $M_0$ 再取 $C_0$ 足够大。因此两种情形都有
$$
         \operatorname{rad}(\widetilde J_z)/B\le m(L)/2,\qquad
                       3\widetilde L/B\le 6L/5 .
$$
用[共同外圈](order.md#共同外圈的先决记录)的单代版本，各处增读至末档交出本格全部细输入。$E$ 为外圈 $\Lambda\setminus U$ 下的所有任务以及由该处 (2) 补上的先决项。要求其 (3) 给出的全部位移至多 $m(L)/10$，并令 $C_0>100 M_0$。这样也能用在任意多次的同一套参数上。

## 抽样和对数式

细表记 $X$，取遍 $\widetilde\Lambda$。另取 $\Lambda$ 内的整批私有读数，含粗表 $Y_\Lambda$。整份记录记作 $\omega$，记 $z\downarrow i$ 表细位 $z$ 属于粗位 $i$。末档交出的 $X$ 只记一次。于是
$$
          Q(\omega)=p_{\widetilde\Lambda}(X)\prod_{i\in\Lambda} k_i,
               \qquad Q_{Y_\Lambda}=q_\Lambda .                     \tag{2}
$$
取 $y,y'$ 在 $\Lambda\setminus C$ 上一致。独立选[截色相位](order.md#有限截色) $\theta$，按以下步骤抽样，所得律记 $T_{y,y'}$。

* 按 $Q(\,\cdot\mid Y_\Lambda=y')$ 抽有撇整份 $\omega'$。
* 无撇顶表用 $y$。共用 $E$ 内所有任务读数，及 $\widetilde\Lambda$ 内不属于 $\Lambda$ 下的细字母。合称共同记录为 $S$。
* 其余任务按档、截色的顺序，以 $\exp a_{e,L}$ 的地方条件概率逐个填写。同色可用独立私有数同时作。

每个 $E$ 中的任务已有本位的全部先前各档，所用的零档 $y$ 与 $y'$ 相同。未共用的一个读数只须和本母格的旧前缀相容，未填的子表可在末档取任一相容串。细表任一有限串都有正概率。因此 $S$ 在两种顶表条件下的可取值集合相同，地方补读在其余相容的整份记录上均有正概率。

对固定 $\theta$，取有撇样本上的 $h'_e$ 为[真实顺序核的对数](order.md#共同外圈的先决记录)。令
$$
      H=\delta\log p_{\widetilde\Lambda}(X)
                  +\sum_{i\in\Lambda}\delta\log k_i
                  -\sum_{e\notin E}\big(a_{e,L}(\omega)-h'_e(\omega')\big).
$$
则有
$$
            \boxed{\qquad E_{T_{y,y'}} e^H
                            =q_\Lambda(y)/q_\Lambda(y').\qquad}     \tag{3}
$$
确实写 $r,r'$ 为两份未共用读数。给定 $\theta$，有撇密度为 $Q(y',S,r')/q_\Lambda(y')$，无撇补读密度为 $\prod_{e\notin E}\exp a_{e,L}$。乘 $\exp H$ 后只剩
$$
             \frac{Q(y,S,r)}{q_\Lambda(y')}
                           \prod_{e\notin E}\exp h'_e.
$$
末项就是 $Q(r'\mid y',S)$。先求和 $r'$ 再求和 $(S,r)$ 即得，继而可以平均 $\theta$。没有将两种顶表下 $S$ 的边缘概率视为相同。

## 同表校准

固定相位，在 $y=y'\sim q_\Lambda$ 的试验中有
$$
 \begin{aligned}
     d_{\rm TV}(\mathcal L(\omega),Q)
                        &\le C'(1+R)^3e^{-cL},\\
     E_Q\sum_{e\notin E}|h_e-a_{e,L}|
                        &\le C'(1+R)^3e^{-cL}.                       \tag{4}
 \end{aligned}
$$
逐项使用[真实前缀比较 (4)](order.md#共同外圈的先决记录)及其中的平均总变差。把真实顺序核从最后一项开始换掉，每次之前的历史仍是真实的，全部任务数为 $O_b((1+R)^3)$。第二行直接用一阶。该处校准只用一次，未要求地方试验生成的整表可被真律以密度控制。

## 细表的地方边缘

要用的无撇局部读数有两种。

* $i\in I$，读取 $i+B_{2L}$ 下的全部记录，包括粗、细字母和私有档。
* $z\in\widetilde I$ 且 $\widetilde J_z\subset\widetilde U$，读取 $\widetilde J_z$ 上的细表，以 $z$ 所在的粗格 $i$ 标记中心。

给定 $\theta$，从一项读数用到的补读任务向前追溯，每次所用的先前任务都满足[先决关系 (2)](order.md#共同外圈的先决记录)。遇到 $E$ 即停止。加上初始半宽至多 $2L+2+m(L)/2$，所有所需的地方读数和粗表都留在 $i+B_{3m(L)/4}$ 下。前提是所碰细位都由 $\Lambda$ 下的母格产生。若第二种读数的窗口伸到该范围之外，则因 $m(L)\ll R$ 它完全不碰变化区，逐值等于有撇读数。

若 $\operatorname{dist}_\infty(i,C)\le 2m(L)$，则 $i\in I$ 且 $J_i\subset U$。上述依赖不碰 $E$，给定 $y,y'$ 和 $\theta$，该项读数在 $T_{y,y'}$ 的分布与在 $T_{y,y}$ 的相同，只读 $y_{J_i}$。其余位置所需的粗表值都与 $y'$ 的相同，若用到共用资料也从有撇后验取得。故该项读数与 $T_{y',y'}$ 中分布相同。这种比较逐项使用，不断言各处联合独立。

给表对一份质量至多一的测度 $\xi$，支在上述外圈一致的对上，要求
$$
      \xi_{y'}\le A q_\Lambda,\qquad
      \xi_{y_{J_i}}\le A q_{J_i}
              \quad(i\in I,\ J_i\subset U),\quad A\ge1 .             \tag{5}
$$
按 $\xi T_{y,y'}$ 取两份表、相位及补读。有撇 $X'$ 在整个 $\widetilde\Lambda$ 上被 $A p_{\widetilde\Lambda}$ 支配。无撇 $X$ 在 $\widetilde\Lambda\setminus\widetilde C$ 上严格等于 $X'$，因为变化只在 $U$ 下，其半宽至多 $3BR+(B-1)/2$。对上列第二种无撇边缘 $\rho_z$ 有
$$
      \sum_x\big(\rho_z(x)-A p_{\widetilde J_z}(x)\big)_+
                              \le C' A(1+R)^3e^{-cL}.                \tag{6}
$$
按两种位置先将该项换成同一记录试验，以 (5) 换到真实粗表的 $A$ 倍，再用 (4)。第一种局部读数相对于 $Q$ 的相应边缘同样成立，甚至可把 $\theta$ 一并记录。

在 $\xi T$ 上删去第二种任一 $z$ 的局部密度超过 $2A$ 的事件。按 (6) 每个事件质量至多右侧的两倍。因此有共同保留集 $D$ 满足
$$
       (\xi T)(D^c)\le C'A(1+R)^6 e^{-cL},\qquad
       \big(\mathbf1_D\,\xi T\big)_{X,X'}
                \text{ 在细格满足 (5)，常数为 }2A .                 \tag{7}
$$
这里只删一次，适用于细格上的所有窗口。这个结论仍允许无撇细表在整盒上非常集中。
