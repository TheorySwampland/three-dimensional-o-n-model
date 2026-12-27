# 分层稀疏改写与真实回拉的交换

**固定共形聚点上的推导，待复核。** 用[每格低次数的正通道](../pruning/degree.md)、[有限表的积分公式](../pruning/filter.md)和[逐相位的实际补读 (1)](../comparison/step.md#记号与结论)。以下在同一份分块网格上先作改写、再平均相位，得到一组与原来等价的临界势。新势可把每枚固定宽度以内的输入层全部消去。暂未控制新势尾对这个宽度的增长。

## 允许的位集

令 $J_b=B_{(b-1)/2}$，$b$ 为足够大的奇数。约定 $qK=q$，$B$ 为条件测试回拉，每个母格读自己的 $b^3$ 个子格。只要求每项输出概率是每个单项各读至多 $D$ 个细位的有限和，其中 $2\le D<b$。不要求这些单项非负。写 $\alpha=\log_b D$。取一串相位 $\theta=(a_0,a_1,\dots)$，$a_j\in J_b$。第 $j+1$ 层的位 $v$ 管辖第 $j$ 层 $bv+a_j+J_b$，故第 $n$ 层每格在原层管辖一个边长 $b^n$ 的胞。相位平均时各 $a_i$ 独立均匀。记 $\theta'$ 为丢弃一个首项的串。

取非负数列 $L_k\ge1$，$k\ge1$。对任意有限位集 $X$ 从下向上给每个胞 $Q$ 赋值
$$
 c_Q(X)=
 \begin{cases}
      \mathbf1_{Q\cap X\ne\varnothing}, & Q\ \text{在第零层},\\
      \max\{\mathbf1_{Q\cap X\ne\varnothing},
                  D^{-1}\sum_{T\ {\rm child\ of}\ Q} c_T(X)\},
                               & Q\ \text{在更高层}.
 \end{cases}
$$
定义 $\mathcal A_{\theta,L}$ 为在每个高度 $k\ge1$ 的胞上都有 $c_Q(X)\le L_k$ 的全部有限位集。它对子集封闭，包含空集和单点。若 $L_k\le L_* b^{\delta k}$，其中 $0\le\delta<1-\alpha$，则
$$
             |X\cap(x+B_r)|\le C_b L_* (1+r)^{\alpha+\delta}
                  \qquad (X\in\mathcal A_{\theta,L}).              \tag{1}
$$
事实上 $|X\cap Q|\le D^k c_Q(X)$，取 $k$ 使 $b^k$ 与 $2r+1$ 同阶。用固定数目的胞覆盖即可。也有 $c_Q(X)\le|Q\cap X|$。

给定各细位统一的替换概率 $\pi$，记 $P_i$ 为在位 $i$ 以 $\pi$ 积分，$J_X=\prod_{i\in X}(1-P_i)$。对局部测试 $F$ 及不读 $i$ 的改字差 $h_{i,c}$ 分别写
$$
 \begin{aligned}
    E_{\theta,L,\pi} F
       &=\sum_{X\in\mathcal A_{\theta,L}}(-1)^{|X|}J_X F ,\\
    e_{\theta,L,\pi} h_{i,c}
       &=\sum_{Y\subset\mathbb Z^3\setminus i}
             (-1)^{|Y|}\left(\mathbf1_{\mathcal A_{\theta,L}}(Y)-
                   \mathbf1_{\mathcal A_{\theta,L}}(Y\cup\{i\})\right)J_Y h_{i,c}.
 \end{aligned}                                                       \tag{2}
$$
第二行只遍历有限集。对任一位的两种改字差 $\nabla_{i,c}$ 有
$\nabla_{i,c} E F=e\nabla_{i,c} F$，因为 $\nabla_{i,c}P_i=0$。

## 整棵低次数树上的精确合并

记 $\mathscr B_a$ 为以 $a+b\mathbb Z^3$ 作块中心的条件回拉，$\mathscr T_a$ 为同一核作用在逐位改字差上，即[相位传回](../comparison/step.md#记号与结论)的 $T_r$ 呈整张表的写法。在细位 $i\in Q_v$ 处，它取 $K_v$ 在 $i$ 的两次取值之差，以此向量对粗位 $v$ 的各分量求和，并对其余粗位取条件平均。令 $L'_k=L_{k+1}$，$\pi'$ 为 $b^3$ 枚独立同律 $\pi$ 的输入经 $K$ 后的单格概率。则
$$
 \boxed{\begin{aligned}
      E_{\theta,L,\pi}\mathscr B_{a_0}
            &=\mathscr B_{a_0}E_{\theta',L',\pi'},\\
      e_{\theta,L,\pi}\mathscr T_{a_0}
            &=\mathscr T_{a_0}e_{\theta',L',\pi'} .
 \end{aligned}}                                                     \tag{3}
$$
第二式允许给每位一份不同的改字差，只要求各分量不读本位。

把 $F$ 分成粗格原子的线性组合，每个原子回拉成各胞 $K_v$ 的乘积。在第一式左边，若某一胞有 $|X\cap Q_v|>D$，则该项为零。其余项的 $c_{Q_v}(X)$ 只是这一胞有无占位的指标。设占位的母格集合为 $Z$，则 $X\in\mathcal A_{\theta,L}$ 恰好等价于 $Z\in\mathcal A_{\theta',L'}$。在每个占位的胞里可重新补上所有超过 $D$ 个位置的零项，合并为
$$
            \sum_{\varnothing\ne U\subseteq Q_v}(-1)^{|U|}J_U K_v
                    =\left(\prod_{i\in Q_v}P_i-1\right)K_v
                    =\pi'-K_v .
$$
这就是在粗测试中用 $-(1-P_v^{\pi'})$ 后再回拉。各胞相乘求和即得第一式。

在第二式细位 $i\in Q_v$ 处，第 (2) 式中的 $Y$ 在本胞至多用 $D-1$ 位，否则与 $\nabla_{i,c}K_v$ 相乘的项已为零。故将 $i$ 加入 $Y$ 后底层仍满足次数限制。如果 $Y$ 已用本胞其它位，两个指标相同，贡献为零。余下情形 $Y$ 避开本胞，两个指标恰是顶层位集 $Z$ 与 $Z\cup\{v\}$ 的指标，其余胞按上一段求和。即得第二式。

若 $q$ 有共同单点条件概率下界 $\kappa_0>0$，则每次 $P_i$ 在 $L^p(q)$ 至多付 $\kappa_0^{-1/p}$，不依赖 $\pi$。由 (1)，对读 $x+B_r$ 的测试，两个算子的 $L^p$ 费用均至多
$$
           \exp\!\big(C_{b,p}L_* (1+r)^{\alpha+\delta}\log(2+r)\big).
                                                                    \tag{4}
$$
所以在有指数层尾的测试及改字差上仍可使用 (3)。对每一固定的迭代深度 $n$，先截断输入，再按 (4) 用指数尾取极限即可。结果中的 $\pi_n$ 恰为各细位从独立 $\pi$ 出发经 $n$ 层所得的单格概率，$L^{(n)}_k=L_{n+k}$。在顶层直接用 (4)，代价中的 $L_*$ 只须换成 $\sup_{k\ge1}L_{n+k} b^{-\delta k}$。特别在 $L_k\equiv L_*$ 时，此代价与 $n$ 无关。

## 相位平均和实际根的势

以下固定 $p>1$，$q$ 平移不变。假设每个时间 $j\ge0$ 的闭合根 $h_j$ 与补读势 $D_j$ 都有相同速率的 $L^p(q)$ 指数层尾，范数常数至多 $M_j$。允许 $M_j$ 至多次指数增长。要求有[逐相位等式](../comparison/step.md#记号与结论)
$$
      h_{j,i}=\sum_{v\in\mathbb Z^3}
                         \nabla_i\tau_{bv+a}D_j
                             +(\mathscr T_a h_{j+1})_i,
                               \qquad a\in J_b.                   \tag{5}
$$
其中 $h_{j,i}=\tau_i h_j$，省略改字值指标。向量值可逐分量使用。以下令 $F_j=b^{-3}D_j$，$R=b^{-3}B$。令 $\bar e_{L,\pi}$ 表对独立均匀相位的平均，$\widehat E_{L,\pi}$ 表固定 $a_0=0$ 而更高相位独立均匀时的平均。对 $L_k\equiv L_*\ge1$ 有一份 $L^p$ 指数层尾的势 $G$，使
$$
   \boxed{\qquad
     h_0=\partial G+\sum_{n\ge0}\partial R^n
                                    \widehat E_{L,\pi_n}F_n .
           \qquad}                                                 \tag{6}
$$
右侧按单个根分量在 $L^p$ 绝对收敛。$\pi_n$ 的选择也可统一，若 $\pi$ 取单格概率单纯形上连续更新 $\pi\mapsto\pi'$ 的固定点即可。通过对称不变的单纯形截面取固定点，可保留相同有限群对称性。

先在第零层按[位集的积分 (1)–(2)](../pruning/filter.md#每一组位置的权)给 $h_0$ 定出 $B_X$。本处 $B_X$ 是该文的改写项，非条件回拉。令
$$
     G=\mathbb E_\theta
          \sum_{\substack{X\ni0\\X\in\mathcal A_{\theta,L}}}
                    \frac{(-1)^{|X|-1}}{|X|}\, B_X .
$$
(4) 及 $h_0$ 的指数尾给 $G$ 的指数层尾。位集权按相位平均后平移不变，因为在任意有限层，胞中心模 $b^k$ 的总平移均匀，而不同高度按同一余数逐级相容。故该文 (2) 给
$$
                 h_0-\partial G=\bar e_{L,\pi} h_0.
$$

迭代 (5)，同一条相位串用于 $e$。第 $n$ 项是以 $b^n$ 为步长的回拉总和，其中心另移 $b^n a_n$；每项先用 $\nabla_i E=e\nabla_i$，再用 (3) 移过前 $n$ 层。余下过滤的相位串从 $a_n$ 起，故要处理第 $n$ 项自身的 $b^n a_n$，不能当作与 $E$ 独立。
对第 $n$ 层中以 $z=bv+a_n$ 为中心的一项，移到 $z$ 重新定坐标后，$a_n$ 在该坐标下为零，更高相位仍独立均匀，因只需将它们的共同余数减去 $v$。所以 (3) 中顶层对 $D_n$ 用的是 $\widehat E_{L,\pi_n}$。平均所有 $a_n$ 后 $z$ 遍历整层且每项带 $b^{-3}$。再平均前 $n$ 个相位，整格平移恰各带 $b^{-3n}$，即 (6) 的第 $n$ 项。

有限步展开中，交换各项与过滤只需 (4)、各项的指数尾及每个固定步长的有限传播。余根经 (3) 后是 $\mathscr T_{a_0}\cdots\mathscr T_{a_{n-1}} e_{\theta^{(n)},L,\pi_n}h_n$。按 (4) 其顶层各位范数至多 $C_{L_*} M_n$。改一枚细位沿唯一路径传到顶层，概率向量变化至多 $C\kappa^n$，其中 $\kappa<1$ 是单点影响。其它顶层字母用条件 Jensen，边缘仍为 $q$，故余项在 $L^p$ 至多 $C_{L_*}M_n\kappa^n$。同理对 (6) 各项用[单根回拉 (6)](../weakform/private.md#在临界三次方权中求和)，即可绝对求和。这里 $\kappa$ 与单点概率下界 $\kappa_0$ 含义不同。

## 已经消去的项和临界代价

分解 $F_n=\sum_{r\ge0}F_{n,r}$，$F_{n,r}$ 支在 $B_r$，$\|F_{n,r}\|_p\le M_n e^{-c r}$。若 $(2r+1)^3\le L_*$，则 $B_r$ 的所有子集都在 $\mathcal A_{\theta,L}$，故
$$
           \widehat E_{L,\pi_n}F_{n,r}
               =\left(\prod_{i\in B_r}P_i^{\pi_n}\right)F_{n,r}
$$
是常数，在 (6) 中完全消失。特别地，**若每步补读势都有统一有限半宽，可直接得到指数层尾的根势**，只需取一次足够大的 $L_*$。

还可放宽到每一层总次数次线性。假设 $h_j$ 的指数尾如前，$M_j$ 至多多项式增长，每个 $F_{n,r}$ 可以写成有限个单项之和，每个单项只读至多 $C(1+r)^\beta$ 位，某个 $0<\beta<1$。**不要求单项范数之和受控。** 则 $h_0$ 有[临界三次方势](../weakform/upgrade.md#三次方权的势和根)，即能写成 $\partial H$，其中 $\sum_l(1+l)^3\|H_l\|_p<\infty$。不对 $h_j$ 本身另加次数条件。

事实上置 $L_k=\log(2+k)$。任取 $0<\delta<1-\alpha$，(1) 有效。第 $n$ 层用 $L^{(n)}$，(4) 中的 $L_*$ 至多 $C_\delta\log(2+n)$。在 $h_n$ 上把 (4) 与原有指数尾相乘，对一切 $r$ 由
$$
       C\log(2+n)(1+r)^{\alpha+\delta}\log(2+r)
                 \le c r/2+C'(\log(2+n))^{C''}
$$
知范数仍至多 $M_n e^{o(n)}$。故 (6) 仍成立，每项用 $\widehat E_{L^{(n)},\pi_n}$，余项仍趋零。

对 $F_{n,r}$ 用 (2)，若 $|X|>C(1+r)^\beta$，则 $J_X F_{n,r}=0$。故在 (4) 中可把全部费用改为 $\exp(C'(1+r)^\beta\log(2+r))$，完全不依赖 $n$。当 $C(1+r)^\beta\le\log(3+n)$ 时，对每个单项的全部子集都允许，故过滤结果仍为常数。对更大的 $r$，按指数尾求和后，去常数的顶层势在三次方权的范数至多
$$
                  C M_n \exp\big(-c'(\log(3+n))^{1/\beta}\big).
$$
$1/\beta>1$，临界回拉 $R^n$ 只把支撑扩大 $b^n$ 倍并补 $b^{-3n}$，故可在三次方权求和。

若 $\beta<1-\alpha$，还可取 $\beta<\gamma<1-\alpha$，用 $L_k=(1+k)^\gamma$。此时取 $\delta>0$ 足够小，使 $\alpha+2\delta+\gamma<1$。在 $h_n$ 上的额外费用至多 $\exp(C(1+n)^{\gamma/(1-\alpha-2\delta)})=e^{o(n)}$；在 $F_{n,r}$ 上非常数部分有 $r\ge c(1+n)^{\gamma/\beta}-1$。所得势有某个严格高于三的层权，允许 $M_j$ 按充分小的固定指数增长。

实际的补读势虽有指数层尾，还未证实每一层可按如此次数展开。对一般指数层尾，用 $L_k=\log(2+k)$ 时，常数项以外只必有 $r\gtrsim(\log(3+n))^{1/3}$，而 (4) 此时可能大于 $e^{cr}$。低次数条件只由正向通道取得时，(3)、(6) 仍成立，上述势提升尚缺这一步。
