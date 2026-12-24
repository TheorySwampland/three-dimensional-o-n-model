# 磁极点上自适应删除的各时段删量有独立增量

**研究推导，待复核。** 同时推进各点的剂量，删除比例可随已知历史选择。利用[路径乘积的漂移](chain.md)，未改权过程在各个预定时段的删量联合收敛到一个有独立增量的过程。固定时刻重新抽取的真实磁窗与该时刻以前这些增量渐近独立。本页只读这些剂量窗上的总删量，未把任意历史筛选放入独立性结论。

## 取限和结论

取[改权前的磁极点程序](unweighted.md#取限与结论)及该页的取限次序。即三维最近邻、偶周期磁化率端点 $\beta_*$、固定有限 $N\ge3$、W、可积二荷牛顿纪录、[增边图与磁极点窗 $F,H$](../arrival/puncture.md#两份多项式)。先送偶周期热力学及格距，再送 $\delta\downarrow0$。用 $\kappa=N/2,\ a=1+1/\kappa$。每点的速率参数是 $v_i(s)=H_i$，其比例可按[可预测的规则](flow.md#可依历史的程序)选择，也可用[零比例程序](flow.md#连续减小本点半径的版本)。记
$$
       D_s=H\cdot(\mathbf1-q(s))/N,\qquad c_s=(1+a s)^{-1}.
$$
令 $\mathcal N$ 是 $(0,\infty)^2$ 上的 Poisson 点过程，强度为
$$
               (\kappa+1)e^{-(1+a s)x}\,ds\,dx,\qquad
       D_s^0=\frac1\kappa\int_{(0,s]\times(0,\infty)}
                                                    x\,d\mathcal N .
$$
对固定 $0=s_0<s_1<\cdots<s_m=t$，未改权的联合律满足
$$
  \boxed{\quad
       \big((D_{s_j}-D_{s_{j-1}})_{j=1}^m,\ s_F\big)
            \ \Longrightarrow\
        \big((D^0_{s_j}-D^0_{s_{j-1}})_{j=1}^m,\ \sqrt{c_t}\,Z\big) .
           \quad}                                                   \tag{1}
$$
左侧的 $s_F$ 在 $q(t)$ 上按当前 Gibbs 律另抽自旋，右侧 $Z$ 是独立于点表的标准 $N$ 维正态向量。这包括对磁向量任意固定阶多项式的联合测试。结论适用于任意一列策略，无需比例沿格距一致远离零。时刻增量的 Laplace 变换为
$$
         \mathbb E e^{-\lambda(D_s^0-D_r^0)}
          =\left(\frac{1+\lambda c_s/\kappa}
                         {1+\lambda c_r/\kappa}\right)^\kappa
                                  \qquad(s\ge r\ge0,\ \lambda\ge0).
                                                                    \tag{2}
$$
由所列强度直接积分即可。特别是 $D_t^0$ 在零点有质量 $(1+a t)^{-\kappa}$。

## 初始的路径乘积

以下用[乘子与标记](chain.md#乘子与标记)中的 $Y,E(Y),d(Y)$ 及 $\mathcal I_q$。先证对每个固定乘积，
$$
     \boxed{\quad
          \mathcal I_{\mathbf1}(Y)\to1,\qquad
          \mathcal I_{\mathbf1}(\mathcal C(Y))
                          +\mathcal E_j(Y;\mathbf1)\to0
                                      \qquad(j\ge1).
         \quad}                                                     \tag{3}
$$
其中 $\mathcal C,\mathcal E_j$ 是该页的两种接触量。

按[全删程序的极限 (11)](adaptive.md#全删程序的极限)抽所有有编号的普通 $F,F$ 桥，并在剩余半径抽真空。记桥或圈的长度 $x=H\cdot T/2$。每个开链因子 $C_b$ 读对应桥上的 $x^b/b!$，每个闭圈因子 $P_n$ 读一枚指定圈上的 $x^n/[\kappa(n-1)!]$，不同圈因子按有编号且两两不同的圈求和。由实际时间的 Laplace 变换即得，具体是将 $m$ 换成 $m-sH$，开链在 $F^{\mathsf T}(L-sH)^{-1}F$ 中取 $s^b$ 项，单圈在 $-\kappa\log\det(L-sH)$ 中取 $s^n$ 项。多圈用阶乘矩。

这些读数的所有固定矩可在该极限中使用。确实长链因子的乘积和指定圈的和均由 $\sum x^2$ 的固定多项式上控，因闭圈只用 $n\ge2$，开桥条数固定。桥数 $b_0$ 为正时，如在[开桥的足迹控制](adaptive.md#全删程序的极限)中，再加一份 $\tau' FF^{\mathsf T}$，$0<\tau'<1$ 固定，限制此类边恰有 $b_0$ 枚且分别在不同圈上。这个限制的归一化费用有界，切开这些圈即得到所要的联合律，全部平方长度和不变。新图上 $H$ 与新余量的权只差固定倍数。故由[未删以前的圈](../arrival/law.md#未删以前的圈)中平方长度和的高矩得到一致可积。极限的开桥长度是独立率一指数变量，闭圈长度表为强度 $\kappa e^{-x}dx/x$ 的独立 Poisson 表。所选各个归一化恰使乘积均值为一。得 (3) 第一式。

## 两段同点接触的改接

在初始平方半径一处可先把每个 $W_i=A_{\cdot i}A_{i\cdot}/A_{ii}$ 里的分母去掉，或去掉 $\mathcal E_j$ 中的另外一枚 $A_{ii}$ 分母，费用只有固定常数。确实一共要去掉 $l=1$ 或 $2$ 个分母。把相应项的读数乘 $q_i^l$，在初始点仍等于原值。变换后即在含真空配分的乘子上作 $(-2\partial_{m_i})^l$。原来每一项按 $A=A^{[i]}+W_i$ 展开，在 $A_{ii}$ 上是次数有固定上界、非负系数的多项式，系数不读 $m_i$。在 $\mathcal E_j$ 的最后一个分母处使用[合并两个到点段](chain.md#单点乘子的正展开)。因此导数只在每项上多乘 $A_{ii}^l$ 和有界正常数。

去掉分母后，各接触段在 $i$ 被切成两段。记
$$
        V_l(i)=[A(HA)^l]_{ii}\quad(l\ge1),\qquad
                U_b(i)=[A(HA)^b F]_i\quad(b\ge0).
$$
在不含其它未改接因子的记号下，只须控制下列三种乘子乘 $H_i$ 后求和，
$$
         V_l(i)V_{l'}(i),\qquad
         V_l(i) U_b(i)U_{b'}(i),\qquad
                         \prod_{c=1}^4 U_{b_c}(i).                  \tag{4}
$$
逐种说明为什么没有单独的 $V_0$。

* 在同一枚圈中切两段，两种走向之间各有至少一处 $H$ 标记，所以得到两份正下标 $V$。在不同圈中各切一段，每圈也各有时间标记。
* 在同一条开链中切两段，中间至少一个 $H$ 标记，外面两段各有一端 $F$。一枚圈和一条开链分别切一段也给出这类项。
* 在不同开链中各切一段，留下四条到 $F$ 的臂。
* 在 $\mathcal E_j$ 已有的 $V_j$ 或 $V_l V_{j-l}$ 处，下标按定义都为正。前一种只须再切一段。

将 $V_l(i)$ 读作一枚指定圈上的 $T_i x^l/(2\kappa l!)$。该式用 $2\kappa[(L-sH)^{-1}]_{ii}$ 取 $s^l$ 项。$U_b(i)U_{b'}(i)$ 可合成一条 $F,F$ 桥在 $i$ 的一次时间，分别在切口前后再取 $b,b'$ 次标记，故由这条桥上的 $T_i x^{b+b'}/2$ 上控。确切地，在切口前后各自展开 $(L-sH)^{-1}$，所乘的是前后长度各自的幂再除以相应阶乘。四臂可按原开链两两合并。所有这些指定圈及开桥仍用同一份时间预算。

于是对所抽桥和圈的整份表，只剩证明两枚不同成分在同点的时间乘积有小的 $H$ 权。先在无开桥的原真空及上述再增边图上，用[不同圈的交叠 (5)](sample.md#独立根切到的圈)，
$$
                Z_2=\sum_{\gamma\ne\eta}x_\gamma x_\eta
                            \sum_i H_i T_i^\gamma T_i^\eta
                                         \longrightarrow0
                                          \quad\text{于一次平均}.
$$
且 $Z_2\le 2\sum_\gamma x_\gamma^3$，由 $2x_\gamma x_\eta\le x_\gamma^2+x_\eta^2$ 和单点总时间一。故可乘任何固定次的 $1+\sum x^2$，仍在一次平均趋零。切开固定数目的桥后，$Z_2$ 的结论照旧。第一种 (4) 的两枚圈各自至少带一次长度，已足够。后两种的每条开桥可能没有长度因子。先限它们的长度都大于 $\epsilon$，补上因子至多付 $\epsilon^{-2}$。若一条开桥的长度小于 $\epsilon$，它与另一开桥的同点时间乘积在求和后至多 $2\epsilon$。与一枚带一次长度、还须对编号求和的圈相遇时，所给的上界为 $2\epsilon\max_\gamma x_\gamma$，仍由单点总时间一。其余因子有统一的多项式矩界。先取极限再送 $\epsilon\downarrow0$，得 (3) 第二式。

## 带删量的闭合积分式

对任意固定 $0\le r\le s\le t$，取 $0\le J_0\le1$ 为时刻 $r$ 以前的可测读数。先在有限图上记
$$
   m_Y(s)=\mathbb E\!\left[J_0\, e^{-\lambda(D_s-D_r)}
                                             \mathcal I_{q(s)}(Y)\right],
                      \qquad 0\le\lambda<\kappa.
$$
先不假定各个 $m_Y(r)$ 的极限。由前述非负上鞅和 (3)，在所用极限中 $m_Y$ 上极限至多一。以下比较只在 $[r,t]$ 进行。

对指数的跳跃差 $e^{-\lambda\Delta}-1$ 用前 $p$ 次 Taylor 多项式，误差至多
$\lambda^{p+1}\Delta^{p+1}/(p+1)!$。乘上末状态的非负 $\mathcal I_{q'}(Y)$，在各时刻作补偿。连续减小的部分只用一次导数。由[两个条件漂移式 (1)](chain.md#条件漂移和带跳量的条件漂移)，对固定 $p$，
$$
 \begin{aligned}
  m_Y(s)-m_Y(r)
      &=\int_r^s
       \left[-a\sum_{e\in E(Y)}m_{Y^{+e}}(l)
            +(\kappa+1)\sum_{j=1}^p
                      (-\lambda/\kappa)^j m_{Y P_{j+1}}(l)\right]dl
           +\mathcal R_{p,Y}(s),\\
  \limsup\sup_{s\in[r,t]}|\mathcal R_{p,Y}(s)|
      &\le(t-r)(\kappa+1)(\lambda/\kappa)^{p+1}.
 \end{aligned}                                                      \tag{5}
$$
确实每个固定阶的接触余项由 (3) 及非负上鞅控制，因 $q_i\le1$，各时刻的均值至多为相应初值。Taylor 余项只需用 $j=p+1$ 的漂移估计和 $m_{Y P_{p+2}}$ 的上界。所有这些误差也能将 $t-r$ 换成当前积分区间长度，固定阶接触费用的系数只需取图上的初值。

所以对每个固定 $Y$，$m_Y$ 在该区间有一致 Lipschitz 界，直接在 (5) 的证明中用 $p=1$。乘积表可数，取共同子列令全部 $m_Y$ 一致收敛，极限仍用同一记号。送 $p\to\infty$，得到
$$
          m'_Y=-a\sum_{e\in E(Y)} m_{Y^{+e}}
                   +(\kappa+1)\sum_{j\ge1}
                            (-\lambda/\kappa)^j m_{Y P_{j+1}} .
                                                                    \tag{6}
$$
级数在有界族上一致绝对收敛。对任意一列策略和任意给定共同极限初值，这里的推导都相同。

## 有界解唯一

在 $0\le m_Y\le1$ 的解中，(6) 的初值问题唯一。对两个解在共同起点后长度 $d_0$ 的区间作差并迭代 $n$ 次。每次从段数 $d$ 的项出发，第一和的总绝对系数是 $a d$，段数增一。第二和的总绝对系数是常数 $b=(\kappa+1)\sum_{j\ge1}(\lambda/\kappa)^j$，段数按 $j+1$ 增加。用独立正整数变量 $J_l$，分布按 $(\lambda/\kappa)^j$ 归一取值 $j+1$，$\lambda=0$ 时取常数一。每步若在第一和中选择一项，新段数的增量一不超过 $J_l$，若在第二和中按绝对系数选，则增量正是 $J_l$。因此段数 $d$ 处的差至多
$$
       \frac{d_0^n}{n!}
             \mathbb E\!\left[\left(a\left(d+\sum_{l=1}^n J_l\right)+b\right)^n\right] ,
$$
其中期望取在整个 $n$ 次幂外。确实把每一步的绝对系数和作为乘数，再按这些系数的比例选择下一项，所有 $n$ 个乘数都不超过方括号。选 $\rho>0$ 使 $\mathbb E e^{\rho a J_1}<\infty$，由 $x^n/n!\le e^{\rho x}/\rho^n$，上界至多
$$
            e^{\rho(a d+b)}
                \left(\frac{d_0\,\mathbb E e^{\rho aJ_1}}{\rho}\right)^n.
$$
取小的 $d_0$，与 $d$ 无关，再分段即得唯一性。

若所有初值为 $m_Y(r)=C c_r^{d(Y)}$，则解为
$$
             m_Y(s)= C c_s^{d(Y)}
                      \left(\frac{1+\lambda c_s/\kappa}
                                  {1+\lambda c_r/\kappa}\right)^\kappa .
                                                                    \tag{7}
$$
代入 (6) 时，第一和恰给 $c_s^{d(Y)}$ 的导数。第二和除以 $m_Y$ 后为
$(\kappa+1)\sum_{j\ge1}(-\lambda/\kappa)^j c_s^{j+1}$，等于所列比例的对数导数。

## 多个时段

第一段取 $J_0=1$，用 (3) 给出 $C=1$。以后每段把已有各段的删量 Laplace 因子乘积当作 $J_0$，在各段分别用 (7)。这给出对任意固定乘积 $Y$，
$$
   \mathbb E\!\left[\mathcal I_{q(t)}(Y)
          \prod_{j=1}^m e^{-\lambda_j(D_{s_j}-D_{s_{j-1}})}\right]
         \longrightarrow
        c_t^{d(Y)}\prod_{j=1}^m
                 \left(\frac{1+\lambda_j c_{s_j}/\kappa}
                        {1+\lambda_j c_{s_{j-1}}/\kappa}\right)^\kappa
                                                                    \tag{8}
$$
当 $0\le\lambda_j<\kappa$。这里可以对任意给定有限个参数一起取子列，唯一性说明不再依赖子列。

取空乘积可得各增量的极限，因 $D_t$ 的一次平均有界，见[去掉路径改权](unweighted.md#去掉路径改权)，非负向量的 Laplace 变换在正开盒上唯一确定其概率律。取 $Y=C_0^k$，得到用增量的 Laplace 因子加权后各阶磁矩的极限。高阶矩由初值及非负上鞅控制，旋转不变性还原全部分量，极限高斯矩唯一。由此得 (1)。
