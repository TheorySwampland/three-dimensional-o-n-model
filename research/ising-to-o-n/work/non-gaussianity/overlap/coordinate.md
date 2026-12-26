# 一枚二荷的实轴检验与双接合

**研究推导，待复核。** 取[两对直接连接](cross.md)的假设。在固定有限 $N\ge3$ 下改沿一根实轴加磁场。因为它横向至少有两根实轴，两个直接连接可以分别辨认。代价是贴在一条直接桥上的时间要和其余图磁方差一起读。本页不据此直接消去[三分量的余项 (2)](cross.md#记号与结论)。

## 实轴和零方向

取 $Z$ 为一根实色，其余实色组成向量 $Y$，都用 $\sqrt2$ 的单位及实际半径。给每个 $i\in A$ 和额外标号 $0$ 各取 $\mathbb R^{N-1}$ 中一个单位方向 $e_i$，写
$$
       n_i=Z+\mathrm i e_i\cdot Y,\qquad
       a_{ij}=1-e_i\cdot e_j,\qquad b_i=1-e_i\cdot e_0 .
$$
于是 $n_i\cdot Z=1$，$n_i\cdot n_j=a_{ij}$，$n_i\cdot n_0=b_i$。

写 $G_0=G(F,F)$，$W=\prod_{i\in S} W_i$，$r=|S|$，定义
$$
  M_S(t)=\frac{\langle e^{t Z_F}\prod_{i\in S}n_i(y_i)\rangle_q}{W},
  \qquad
  L_{S,x}(t)=\frac{\langle n_0(x)^2 e^{t Z_F}
                                      \prod_{i\in S}n_i(y_i)\rangle_q}{W}.
$$
以下以
$$
         \phi_x=v(x/R)/(R^3 b_R),\quad
           H_p(t)=\langle e^{t Z_F}\rangle_p,\quad
           B_p(t;x)=\int T(x)H_{p-T}(t)d\mu^p_{F,F},\quad
           c_x=B_q(0;x)
$$
记号计算。$T(x)$ 为未定标格点时间，$T$ 是整条桥的扣量。取 $s=t^2$ 时，$B_p(t;x)$ 是 $s$ 的整函数。以下 $\approx$ 表对 $x$ 先取绝对值，再乘 $\phi_x$ 求和，结果依报告概率趋零。含 $t$ 时可先在固定复紧集取上确界。

## 结论

先取任意四枚未走编号组成 $S$，其它未走编号全部不用。把这四枚分为两对，$\pi=\{ij,kl\}$，用 $d\nu_\pi=d\Lambda_{ij,kl;S}/W$，$h_\pi=\|\nu_\pi\|$。令
$$
 \begin{aligned}
    \mathcal B_\pi(t;x)&= e^{-G_0t^2/2}\int B_p(t;x)\,d\nu_\pi ,\\
    \mathcal T_{ij;\pi}(t;x)&=
              e^{-G_0t^2/2}\int T_{ij}(x)H_p(t)\,d\nu_\pi .
 \end{aligned}
$$
有
$$
 \boxed{\begin{aligned}
       e^{-G_0t^2/2}\int H_p(t)\,d\nu_\pi
             &\simeq h_\pi,\\
       t^2\left(\mathcal B_\pi(t;x)-h_\pi c_x\right)
             &\approx 2\left(\mathcal T_{ij;\pi}(t;x)
                                      -\mathcal T_{ij;\pi}(0;x)\right)\\
             &\approx 2\left(\mathcal T_{kl;\pi}(t;x)
                                      -\mathcal T_{kl;\pi}(0;x)\right),\\
       \sum_\pi\big(\mathcal B_\pi(t;x)-h_\pi c_x\big)&\approx0 .
 \end{aligned}}                                                      \tag{1}
$$
第一行不用格点求和，最后一行取这四枚的三种配法。若 $N\ge4$，末行可逐个 $\pi$ 成立。任意 $N\ge3$ 时，固定 $t>0$ 先取格距极限，再让 $t\to\infty$，每一项也在格点一次范数中消失，误差为 $O_{\Pr}(t^{-2})$。在 $t=0$ 则得到
$$
  \mathcal B_\pi(0;x)-h_\pi c_x
               \ \approx\ \int T_{ij}(x)(V_p(F,F)-G_0)\,d\nu_\pi,  \tag{2}
$$
可换为 $kl$。式 (2) 是由 (1) 的 $t^2$ 系数而来，不是直接令 $t$ 等于零。

## 有限格点费用与多项式

给任意 $S\subset A$，写 $a_\pi=\prod_{\{i,j\}\in\pi}a_{ij}$，$U_\pi$ 表未匹配集合，$m=|\pi|$。空积为一。逐个收缩给出
$$
 \begin{aligned}
   M_S(t)&=\sum_\pi t^{r-2m}a_\pi
                      \int H_p(t)\,d\Lambda_{\pi,S}/W,\\
   L_{S,x}(t)&=\sum_\pi t^{r-2m}\int
       \Big( t^2 a_\pi B_p(t;x)
           +2 a_\pi\sum_{i\in U_\pi} b_i T_i(x)H_p(t)\\
         &\hspace{40mm}
           +2\sum_{ij\in\pi} b_i b_j a_{\pi\setminus\{ij\}}
                                T_{ij}(x) H_p(t)\Big)d\Lambda_{\pi,S}/W .
 \end{aligned}                                                       \tag{3}
$$
即两根 $n_0$ 接两枚磁端、接一枚活动端和一枚磁端、或接两枚活动端。各项系数在实单位向量上均非负。

在每个 $x$ 取费用 $U_x$，把 (3) 第二行右侧所有 $S$、所有配法、从常数项至 $t^{|S|+2}$ 次的非负系数相加，省去方向因子 $a_{ij},b_i$。再加上[格点二荷的费用](marker.md#一枚格点与前三项系数)。则
$$
                        \sum_x\phi_x U_x\quad\text{紧}.              \tag{4}
$$
同理 (3) 第一行读到 $r$ 次的相应系数紧，无需 $\phi_x$。说明如下。$H_p(t)$ 的 $t^{2a}$ 项是再开 $a$ 条普通 $F\to F$ 共表的质量除以 $2^a a!$。$B_p$ 的同一项则再多一条读一访的桥。可在[直接接合的紧性](direction.md#所有系数都紧)中把这些 $F$ 作附加活动起窗，沿用原来的当前表。具体地：

* 额外正荷插入 $a$ 枚 $F$ 后，任何 $W_S$ 变为 $W_S(G_0^a+o_{\Pr}(1))$，由[带新编号的交错](fresh.md)。新起窗也只要求非负，各方向的锥证明不变。
* 证明紧性只需全表在 (2) 型展开中读有限阶的界，以及单枚活动腿的时间界。前者添上这些新编号后仍从两头重读。新编号与旧编号接合只给旧活动点接一枚 $F$，新编号彼此接合给另开普通桥。单枚新腿的时间界见[另开桥的一访](argument.md#直到整批新桥的时间)。

所以每一项都可用该紧性。格点二荷部分见[单臂比较 (5)](marker.md#交错以后单臂可以保留一次时间)。

取
$$
 \begin{aligned}
   P_{S,k}&=(-1)^k[t^{r-2k}]e^{-G_0t^2/2}M_S(t),\\
   X_{S,k}(x)&=(-1)^k[t^{r+2-2k}]e^{-G_0t^2/2}L_{S,x}(t),
 \end{aligned}
$$
其中 $k\ge0$，负次数给零。以下沿有界紧量及小误差的确定性报告列推导，如[零方向的选列](direction.md#交错和选择活动腿)。对 $P_{S,k}$ 取子列极限；对任何另选的一列 $U_x>0$ 的格点，可对 $X_{S,k}(x)/U_x$ 也取极限。$U_x=0$ 时二荷式恒为零。仍用 $P_S(\delta),X_S(\delta)$ 记用相应极限系数组成的多项式。由[原点阶交错的论证](direction.md#交错和选择活动腿)，在复紧集一致有
$$
 \begin{aligned}
          M_S(t)&\longrightarrow e^{G_0t^2/2}t^r P_S(-1/t^2),\\
          L_{S,x}(t)/U_x&\longrightarrow e^{G_0t^2/2}t^{r+2}X_S(-1/t^2).
 \end{aligned}                                                       \tag{5}
$$
这里第二行只多两枚普通零方向的微分。不含 $t$ 的格点费用足够。

## 从逐格次数限制得到可以求和的次数限制

令 $P,X$ 是以 $P_S,X_S$ 为顶点值的多仿射延拓，选择变量为 $\xi_i$。对每个 $\delta>0$ 和 $\lambda\ge0$，$P-\lambda X$ 满足实点 Rayleigh 不等式。事实上在有限图加因子
$$
                      1+\lambda\delta\, n_0(x)^2/U_x .
$$
它保持所用变量的实稳定，理由同[单点的两个一阶算子](marker.md#两份-rayleigh-约束)。在 (5) 取 $t=\mathrm i/\sqrt\delta$，除去共同指数、活动腿的公因子及选择多项式的乘积，正给出上述差。选择变量的截断与变换同[选择多项式 (5)](direction.md#交错和选择活动腿)。

先看未加二荷的 $P$。有
$$
          P_{S,0}\simeq1,\qquad
          P_{S,1}\simeq-\sum_{\{i,j\}\subset S}a_{ij}h_{ij}.       \tag{6}
$$
确实全表及各单点的常数项为一。全表在 (3) 用两头重读后用 $e^{G_0t^2/2}$ 换末图；单点用普通单腿交错。各表常数项非负，由 (5) 第一行在取限后送 $t\to+\infty$ 即可。因此如[倒场平方前两项](join.md#关于倒场平方的一次系数)，利用选择变量实稳定性先传常数，再传一次。二元表的一次系数直接由 $t^0$ 项给出，用了[单对接合的质量](direction.md#记号与结论)。

下面证明可按 $\approx$ 使用的两个首项
$$
 \begin{aligned}
    X_{S,0}(x)&\approx c_x ,\\
    X_{S,1}(x)-c_x P_{S,1}
                 &\approx -2\sum_{i\in S}b_i\mathbb E_i T_i(x).
 \end{aligned}                                                       \tag{7}
$$

先付单点的零次项。由 (3) 有
$$
   X_{\{i\},0}(x)
       = \mathbb E_i B_p(0;x)+
              b_i\mathbb E_i[T_i(x)(V_p(F,F)-G_0)].
$$
其中 $\mathbb E_i B_p(0;x)\le c_x$。两根从 $x$ 到 $F$ 的共表质量恰为 $B_q(0;x)$，添一条同终窗活动臂再除以其质量，只会减小，见[同号比较 (4)](meeting.md#反号腿与有限图比较)。两边乘 $\phi_x$ 求和后都趋向 $C$，因为[零角的同号插入](direction.md#交错和选择活动腿)在 $S=\{i\}$ 和空表可以各读一枚追加标记。因此这两个格点量按 $\approx$ 相同。取 $b_i=2$ 时，右侧整份正是[一枚二荷 (2)](marker.md#一枚格点与前三项系数)的 $C_{\{i\}}$，只需把 $V_q(F,F)$ 换成 $G_0$，代价由单臂时间积分紧控制。故任意 $b_i$ 都有 (7) 第一行的单点式。

在全表上，(3) 用[完整表换末图](argument.md#只看正活动腿)，先乘 $\phi_x$ 求和。得到
$$
 \begin{aligned}
        \sum_x\phi_x X_{A,0}(x)&\simeq C ,\\
        \sum_x\phi_x X_{A,1}(x)&\simeq C P_{A,1}-2\sum_i b_i l_i .
 \end{aligned}                                                       \tag{8}
$$
这里只取有号和。确实 $\sum_x\phi_x B_p(t;x)$ 对应一条带一访的追加桥加若干普通追加桥，$H_p(t)$ 对应若干普通追加桥。走法中已有的中间时间或余臂时间可留作权重。换掉末图后，$X_{A,0}$ 只用空匹配的第一项；$X_{A,1}$ 用一对的第一项与空匹配的第二项。

按[实零点引理](critical.md#一份多仿射引理)，每份逐格极限的 $X_0$ 只能在常数、一次之外多一份非负的二次项。即
$$
  X_{S,0}(x)=c_x+\sum_{i\in S}\big(X_{\{i\},0}(x)-c_x\big)
                     +\sum_{\{i,j\}\subset S}d_{ij}(x)+o(U_x),
     \qquad d_{ij}(x)\ge0 .
$$
$d_{ij}(x)$ 可取二阶差分的正部。误差对格点一致，否则选取一列违例格点再取上述极限即可。将全表式乘 $\phi_x$ 求和，由单点式、(4)、(8) 第一行以及 $\sum\phi_x c_x\simeq C$ 得所有非负项求和皆消失。故每张子表都得到 (7) 第一行。

因此可在 (5) 中要求 $X_0=c=\lim c_x/U_x$。严格地，在今后的格点选择中去掉一批 $\sum\phi_x U_x$ 质量趋零的格点，使所有已得 $\approx$ 小误差除以 $U_x$ 同时一致趋零。只涉及固定有限项，用门槛依次减小即可。删掉部分的系数都由 $O(U_x)$ 控制，(5) 的复紧集界也同样成立。

现在对 $Y=X-cP$ 再用同一引理。$Y_1$ 最多多出非负的二次项。空表的 $Y_1$ 为零，单点所用的 $X_{\{i\},1}(x)$ 就是 $-2 b_i\mathbb E_i T_i(x)$，$P_{\{i\},1}=0$。按 (8) 第二行及[单臂的余时](marker.md#交错以后单臂可以保留一次时间)再作一次全表求和，所有额外二次项都消失。这证明 (7) 第二行，也可再去掉一批小费用格点，使逐格极限有 $Y_1$ 仿射。于是
$$
                  \deg_\xi P_k\le2k,\qquad
            \deg_\xi (X_k-cP_k)\le2k-1\quad(k\ge1)                 \tag{9}
$$
适用于其余每一列格点的极限。

## 提取四枚不同的活动端

定 $S=\{i,j,k,l\}$。在多项式中令每个 $e_a$ 取一根预定的单位方向或其反向，取关于这四个正负号各一次的部分，等于每枚 $n_a$ 都只留 $\mathrm i e_a\cdot Y$，总因子 $\mathrm i^4=1$。建立 (9) 时可同时用这十六份固定选择。一个选择次数小于四的系数在全体处的值是若干真子集处的值的线性组合。每个真子集缺少至少一个方向，故这些次数的四重符号系数都为零。

先取 $i,j$ 的单位方向为 $e_0$，$k,l$ 的方向同为另一根正交轴。由 (9)，未插二荷的 $P$ 只剩 $k=2$ 次项，这里次数指标 $k$ 与活动编号无关。按 (5) 即
$$
                 \int H_p(t)\,d\nu_\pi\simeq h_\pi e^{G_0t^2/2}.
$$
所选的两种横色各只能直接相接，所以分开了这一种配法。

再对 $X-cP$ 作同样操作。按 (5) 这相当于在
$$
              e^{-G_0t^2/2}\big(L_{S,x}(t)-c_x t^2 M_S(t)\big)
$$
取四重符号系数。次数零、一、二的选择部分全消，故原 $t$ 变量中只许剩常数项。按实际接法，插入的 $n_0(x)^2$ 若用两根 $Z$ 腿接场，给 $t^2\mathcal B_\pi(t;x)$；若用两根 $e_0$ 方向横腿接 $i,j$，给 $-2\mathcal T_{ij;\pi}(t;x)$。同点自接因 $n_0\cdot n_0=0$ 消失。于是该符号系数在 $\approx$ 下为
$$
                 t^2\big(\mathcal B_\pi(t;x)-h_\pi c_x\big)
                                     -2\mathcal T_{ij;\pi}(t;x)
$$
且等于它在零点的值。交换两对即得 (1) 中间两行。若两对都用同一根与 $e_0$ 正交的横色，则三种配法都有贡献，但格点二荷均不能接向活动端。用同一证明得到 (1) 末行。若另有两根与 $e_0$ 正交的正交横色，分开这三种配法即可。

最后对正实 $t$ 使用 $\mathcal T_{ij;\pi}(t;x)\ge0$。由 (1)，每份 $\mathcal B_\pi(t;x)-h_\pi c_x$ 的负部求和至多 $2\sum_x\phi_x\mathcal T_{ij;\pi}(0;x)/t^2$ 加依概率小量。右侧分子按 (4) 紧，与 $t$ 无关。由三份之和的控制，正部也得同样阶数。这是先固定 $t$ 后取限的估计。
