# 一枚格点二荷下活动腿的时间相加

**研究推导，待复核。** 在[分开选终窗](label.md)的试验中，任意一条未走臂的真实边缘与其单独余图律相差总变差小量。若再乘一份实际时间，总变差本身不够。这里保留一枚格点二荷，利用两种 Rayleigh 不等式使所需的一次时间也可以比较。先证一个不分尺度和位置的有限图结论。

## 一枚格点与前三项系数

在一列有限零场铁磁球面图上，取固定 $N\ge2$ 和非负窗 $F$，自旋含实际半径，$z=(X+\mathrm iY)/\sqrt2$，$X,Y$ 为两根实轴各乘 $\sqrt2$。$G_0=V(F,F)$ 有固定的正上下界，$\Delta(F)\to0$。固定有限编号集 $A$ 及任意非负起窗 $u_i$，沿用[活动臂](subtable.md#有限图的条件)的 $W_S$，假定
$$
              W_i=V(u_i,F)>0,\qquad
                        W_A/\prod_{i\in A}W_i\to1 .
                                                                    \tag{1}
$$
故所有 $S\subset A$ 也有同一结论，由同号两腿比较的递减性。以下在足够靠后的图上使用。

取一枚格点 $x$，不放任何尺度因子，令 $r=|S|$，
$$
 \begin{aligned}
    M_S(h,b)&=\frac1{W_S}
           \left\langle z_x^2\prod_{i\in S}\bar z_{u_i}
                                   e^{h z_F+b\bar z_F}\right\rangle ,\\
    a_S&=[h^{r-2}]M_S,\qquad
    b_S=[h^{r-1}b]M_S,\qquad
    c_S=[h^r b^2]M_S .
 \end{aligned}
$$
方括号取两变量的相应单项式系数，负次数给零。三个系数都非负。置
$$
    H_S=a_S,\qquad L_S=b_S-G_0a_S,\qquad
            C_S=c_S-G_0 b_S+\tfrac12G_0^2a_S,\qquad
           D=a_A+b_A+c_\varnothing .
$$
则有
$$
 \boxed{\begin{aligned}
     &\sum_{S\subset A}(a_S+b_S+c_S)\lesssim D,\\
     &C_S=c_\varnothing+o(D),\qquad
                         L_S=\sum_{i\in S}b_{\{i\}}+o(D).
 \end{aligned}}                                                      \tag{2}
$$
误差除以 $D$ 后与格点无关，随 (1) 和磁矩假设趋零。特别可对任意非负权先取各格点误差绝对值再求和。上界只在所给收敛条件下使用，不要求 $D$ 或任何响应有正底。

## 一枚二荷至多留下三项

先以所有 $a_S+b_S+c_S$ 之和为单位 $U$，零值下无需结论。沿任一 $x$ 和图列抽取 $G_0$ 及所有归一系数的极限，用 $H_S,L_S,C_S$ 等相同字母记除以 $U$ 后的极限。则
$$
    M_S(h,b)/U\ \longrightarrow\
          e^{G_0hb}\big(H_S h^{r-2}+L_S h^{r-1} b+C_S h^r b^2\big)
                                                                    \tag{3}
$$
在各复紧集一致，省去负次项。右边三项系数均非负。

为证，沿 $h=b=t$ 先插 $r$ 枚负活动腿，再插两枚 $z_x$。未插入磁配分在 $t^2$ 的根参数平方和趋零。最先 $r$ 次，原点阶每次增一，故根参数往小处交错。随后两次每次原点阶增一或减一，只有减一时可添一枚非消失的根。见[原点阶数变化](../positive/double.md#四次插入只可能多出两根)及[正荷交错](interlace.md#一边沿正荷源交错)。若 $M_S$ 非零，写 $k$ 为最后两次中减一的次数，原点的阶为 $r+2-2k$。去掉相应的 $t$ 幂，除最大的 $k$ 枚根以外的部分连同共同指数项趋向 $e^{G_0 t^2}$，因为所有尾参数和的变化至多是固定倍的初始最大参数。余下次数至多 $k$ 的多项式乘回原点幂后，其系数由 $r+2$ 次以内的原系数上控，除以 $U$ 就有统一界。荷数要求 $h,b$ 的指数差等于 $r-2$，故 $t$ 的每一阶只含一项。这样恢复两变量就得 (3)。若 $M_S\equiv0$ 则三项全零。

## 两份 Rayleigh 约束

任给固定 $\lambda\ge0$，在同一图考虑
$$
   Z(t,s,d)=
      \left\langle (1+\lambda z_x^2/U)
          e^{\mathrm i t z_F+\mathrm i s\bar z_F+
                            \mathrm i\sum_{i\in A}d_i\bar z_{u_i}}\right\rangle .
$$
这是实稳定整函数。确实，增设 $\mathrm i p z_x$，在[普通荷源的实稳定逼近](../../continuity/cone-source.md)上施
$$
       1-(\lambda/U)\partial_p^2
         =(1-\sqrt{\lambda/U}\,\partial_p)
                           (1+\sqrt{\lambda/U}\,\partial_p),
$$
再令 $p=0$。两个一阶算子各自保稳定，因为上半平面变量的对数导数虚部严格为负，除非该变量上恒定。整体的 $\mathrm i$ 号可用全体自旋反向。这里逐图操作，$\lambda/U$ 不需一致界。

令 $Z_S=(\prod_{i\in S}\partial_{d_i})Z|_{d=0}$。在 $t\ne0$ 处，由 (3) 和普通负活动腿的交错，
$$
  \frac{Z_S(t,s)}{\prod_{i\in S}W_i}
             \ \longrightarrow\
 e^{-G_0ts}(-t)^r(1+\lambda D_S(t,s)),\qquad
 D_S(t,s)=-H_S/t^2+(s/t)L_S-s^2 C_S .
$$
可同时取 $s$ 导数。对实数 $t\ne0,s$，取 $i,j\notin S$ 且 $i\ne j$，有
$$
 \begin{aligned}
   Z_S\partial_s Z_{S+i}-Z_{S+i}\partial_s Z_S&\le0,\\
          Z_S Z_{S+i+j}-Z_{S+i} Z_{S+j}&\le0 .
 \end{aligned}
$$
这是先插 $S$ 再对两个变量用实稳定的 Rayleigh 不等式。按上式分别除去 $W$ 乘积再过极限，两式在 $\lambda=0$ 都取等号。因此可取右导数。用 $\nabla_i D_S=D_{S+i}-D_S$ 等记号，得
$$
    \nabla_i L_S-2ts\nabla_i C_S\ge0,\qquad
   -\nabla_i\nabla_j H_S+ts\nabla_i\nabla_j L_S
                           -t^2s^2\nabla_i\nabla_j C_S\le0 .
$$
第一式迫使 $C_S$ 恒等于 $C_\varnothing$，第二式随即给 $\nabla_i\nabla_j L_S=0$ 和 $\nabla_i\nabla_j H_S\ge0$。于是 $L_S$ 相加，$H_S$ 从零及各单点的零值起单调不减。若 $D/U\to0$，归一后的 $C_\varnothing,H_A,L_A$ 全零，故所有归一系数都为零，与总和一矛盾。这证明 (2)。

## 交错以后单臂可以保留一次时间

采用[新桥一访 (1)](argument.md#结论)的全部模型、极限和交错停法假设。所有未走臂的终窗同取 $F$。给出停下时的全部报告，$\mathbb P_A$ 表各活动臂在当前表上的共同续走律，$\mathbb P_i$ 表在同一张表上只让第 $i$ 条走的律，$\mathbb P_A|_i$ 是前者的第 $i$ 条边缘。记 $L_i(v)$ 为该臂从现在直到终点的定标占时，$v$ 为任意固定光滑紧支非负窗。则
$$
 \boxed{\qquad
   \sup_{\text{沿途}}\ \max_{i\in A}
       \int(1+L_i(v))\,|d(\mathbb P_A|_i)-d\mathbb P_i|
                                    \xrightarrow{\Pr}0 .
      \qquad}                                                       \tag{4}
$$
积分先在每份报告上计算，可以测试这条余臂的全部微观资料。若已无未走臂取零。这里仍是一份既定的因果规则。

先在任意停法上，取 $u_i$ 为实际活动点，使用[单质量宽纪录上的交错比较](label.md#条件与结论)和[子表边缘](subtable.md#用于交错停法)，所以 (1) 及磁矩假设依概率成立，且 (4) 中不乘时间的误差趋零。写 $T_i(x)$ 为实际未定标时间，$\Lambda_{ij}$ 为把 $i,j$ 这两根活动腿直接接合、其余各根接向 $F$ 的未归一共表，$T_{ij}(x)$ 为中间那条直接桥的时间，$p$ 为整张表都走完以后的平方半径。按[反向插入的配法 (5)](argument.md)只取一枚二荷，有精确恒等式
$$
 \begin{aligned}
    c_\varnothing &=\int T(x)d\mu^q_{F,F},\qquad
               b_{\{i\}}=2\mathbb E_iT_i(x),\\
    a_A&=\frac2{W_A}\sum_{i<j}\int T_{ij}(x)\,d\Lambda_{ij},\\
    b_A&=2\sum_{i\in A}\mathbb E_AT_i(x)
       +\frac2{W_A}\sum_{i<j}\int T_{ij}(x)V_p(F,F)\,d\Lambda_{ij}.
 \end{aligned}                                                       \tag{5}
$$
公式中的系数均依赖 $x$。$W_A$ 是报告以后全部余臂共同接向 $F$ 的质量，$G_0=V_q(F,F)$。

令 $\phi_x=v(x/R)/(R^3b_R)$。则 $\sum_x\phi_x D$ 依报告概率紧。对 $c_\varnothing$ 用[当前表另开桥的一访](argument.md#直到整批新桥的时间)，对普通余臂的占时用原试验整路的时间矩。对 $\Lambda_{ij}$ 的两项用[两端重读 (5)](meeting.md#把两根已读臂接成一条)，正好消掉分母 $W_A$。重读后的中间时间以整路时间上控且有二次矩界，末表 $V_p(F,F)$ 在一次或二次均值都恢复磁方差，见[完整表的末图恢复](argument.md#只看正活动腿)。特别地，
$$
     \frac1{W_A}\sum_{i<j}
          \int L_{ij}(v)|V_p(F,F)-G_0|\,d\Lambda_{ij}
                             \xrightarrow{\Pr}0 .
$$
这里先把 $G_0$ 换成固定极限值，代价由 $G_0$ 本身的恢复及直接桥时间的紧性控制。由 (2)、(5) 得
$$
        \sum_x\phi_x
         \left|\sum_{i\in A}(\mathbb E_AT_i(x)-\mathbb E_i T_i(x))\right|
                                      \xrightarrow{\Pr}0 .          \tag{6}
$$

给定常数 $K$，将时间 $L_i(v)$ 截在 $K$ 后，按两律积分相差依概率小量。实际边缘上 $L_i(v)$ 超过 $K$ 的部分可由原始整路的二次矩一致控制，先对条件期望再按报告取概率。由 (6)，改用各单臂律后的**总**截断余量与实际边缘的相差依概率小量。余量非负，故每根单独也可去截断，得到 (4)。沿途的版本用误差首次超过给定门槛的停法，和[有限检查表的加密](label.md#推广至整段)相同。在固定有限图上时间有界，总变差的密度也可按共同的步序、停时 Lebesgue 测度写下。在正剩余量上，密度逐几乎处连续且总质量连续，由 Scheffé 可得所需的连续性。

## 直接桥的总和还按二元组相加

有限图 (2) 中还可补上
$$
                    a_S=\sum_{\{i,j\}\subset S}a_{\{i,j\}}+o(D).
                                                                    \tag{7}
$$
只需加强上述第二个 Rayleigh 比较。沿用取极限后的字母。将实稳定的 $Z$ 中每个 $d_i$ 依次只留常数与一次项，缩放 $d_i$ 为 $d_i/W_i$。这仍然实稳定。确实，对其余变量在上半平面的特化，截断的非零新根是原对数导数的负倒数，仍不在上半平面。可在 $d_i=\mathrm i\epsilon$ 处先展开一次，再令 $\epsilon\downarrow0$，依次操作。

固定 $t\ne0,s$ 实数。极限除去共同的指数项后为
$$
  \sum_S (-t)^{|S|}d_S(1+\lambda D_S)
       =\prod_i(1-td_i)
                  \big(1+\lambda\widetilde D(\xi)\big),\qquad
   \xi_i=\frac{-td_i}{1-td_i},
$$
其中 $d_S=\prod_{i\in S}d_i$，$\widetilde D$ 是顶点值 $D_S$ 在立方体上的多仿射延拓。对任意实 $d_i\ne1/t$，同样对第 $i,j$ 两个变量读 Rayleigh，取 $\lambda=0$ 的右导数。乘积项的对数混合导数为零，$\xi_i',\xi_j'$ 同号，所以
$$
             \partial_i\partial_j\widetilde D(\xi)\le0
                   \qquad(\xi\in\mathbb R^A)
$$
由连续性包括全体实数。于是 $\partial_i\partial_j\widetilde H$ 在全实空间非负。多仿射函数若如此就必为常数。$\widetilde H$ 无三次以上项，常数、一次项均为零，故得 (7)。

由此可在交错停法上控制任意子表直接桥的**合计**一访，即 (5) 第二行把 $A$ 换成任意 $S$，乘 $\phi_x$ 后合计相差 (7) 右侧的依概率小量。单独把某两根直接接合并且还留一批指定余臂时，(7) 本身没有分辨出该指定配法。
