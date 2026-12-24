# 辅助揭示的行和与匹配高斯

**研究推导，待复核。** 取[一份实际历史后的弱报告](../positive/endpoint.md)。这里允许未来窗口半径和到过去的距离成固定正比例。为使额外报告对开关的预测有负幂增益，给出一个充分条件，涉及与额外报告无关的一次[逐点辅助揭示](../arrival/bracket.md)。记这次揭示中各窗条件均值的二次变差矩阵为 $Q$。只须控制其绝对权版本的行和平方和。允许少数行大，不需对 $Q$ 本身作 Hilbert–Schmidt 范数的集中假设。

## 一份条件律

先在一份确定的先验下作估计。实信号 $q=(q_j)$ 有界，给定任意逐点严格正权的乘积以后正关联。设
$$
       A_i=\sum_j w_{ij}q_j,\qquad
       \bar A_i=\sum_j |w_{ij}|q_j,\qquad 1\le i\le m\le C_0 n^2 .
$$
令 $X=A-\mathbb E A$，$C=\operatorname{Cov}(X)$，$\bar C=\operatorname{Cov}(\bar A)$，从而 $|C_{ij}|\le\bar C_{ij}$。选择一份辅助观测，按
$$
                 dZ_j(l)=\sqrt{\lambda_j(l)}q_j\,dl+dW_j(l)
$$
把 $q$ 逐点读完，其中 $W$ 是独立标准布朗运动，与原信号独立。$\lambda_j$ 为非负有界可预测量，要求在终局 $q$ 已知。可以全部取一，$0\le l<\infty$。以下上帽表示给定辅助记录的预测。记
$$
    Q_{ik}=[\widehat X_i,\widehat X_k]_\infty,\qquad
    \bar Q_{ik}=[\widehat{\bar A}_i,\widehat{\bar A}_k]_\infty,\qquad
    r=\bar Q\mathbf1 .
$$
各预测都有连续版本。由创新表示，$\bar Q$ 每个瞬时增量都逐项非负并逐项支配 $Q$ 的相应增量的绝对值。两张表都半正定，$\mathbb E Q=C,\ \mathbb E\bar Q=\bar C$。对任意函数 $F$，若振幅在正向改变时
$$
        |F(q')-F(q)|\le\sum_i c_i (\bar A_i(q')-\bar A_i(q)),
                             \qquad q'\ge q,\quad c_i\ge0 ,
$$
则 $\sum_i c_i\bar A_i\pm F$ 都递增，故
$$
                 [\widehat F]_\infty\le c^{\mathsf T}\bar Q c .        \tag{1}
$$
这一逐增量比较也适用于停止了的辅助过程。以下允许其它能给出上述逐项支配、(1) 及预测鞅连续性的完整揭示。

取 $0<\delta<1/4$，$0<\epsilon<\delta/1000$。假设在所给先验下
$$
        \max_i\sum_j \bar C_{ij}\le n^\epsilon,\qquad
                \mathbb E\max_i|X_i|^p\le n^{\epsilon p/2}
                        \quad\text{对一固定的 }p>100/\epsilon .
                                                                    \tag{2}
$$
定义事件 $\mathcal G$ 为
$$
     \max_i\sup_l|\widehat X_i(l)|\le n^\epsilon,\qquad
     \mathbf1^{\mathsf T}\bar Q\mathbf1\le n^{2+\epsilon},\qquad
     \max_i r_i\le n^{1+\epsilon},\qquad
     \boxed{\ \sum_i r_i^2\le n^{3-\delta}.\ }                      \tag{3}
$$
设 $G$ 是与上述一切独立的标准高斯向量。对于
$0<t\le n^{-1+a},\ 0<a<\delta/100$，有
$$
 \boxed{\quad
 d_{\rm TV}\big(\mathcal L(G+\sqrt t X),\ {\cal N}(0,I+tC)\big)
       \le C_{\delta,C_0}\big(\Pr(\mathcal G^c)^{1/2}+n^{-\delta/25}\big).
       \quad}                                                       \tag{4}
$$
这里用事件差的上确界。更换先验时可以逐份使用这一式，再对先验的选择取期望。

## 二次型和迹

记 $D_*=n^{2-\delta/8}$。以下尾界都先和 (3) 取交，不是给定 (3) 后作鞅估计。令 $U_i$ 是 $X_i$ 截到 $[-n^\epsilon,n^\epsilon]$ 后所得。对确定的对称阵 $B$，写 $r_i^B=\sum_k|B_{ik}|$。则 $U^{\mathsf T}B U$ 适用 (1)，$c_i=2 n^\epsilon r_i^B$。又在 $\mathcal G$ 上 $U=X$。若 $\sum_i r_i^B\le n^4$，由 (2) 得
$$
   \left|\mathbb E U^{\mathsf T}B U-\operatorname{Tr}(BC)\right|
         \le 2n^4\mathbb E[\|X\|_\infty^2;\ \|X\|_\infty>n^\epsilon]
         =o(1).
$$
因此在 $\mathcal G$ 上，
$$
   |X^{\mathsf T} C X-\operatorname{Tr} C^2|\le D_*                \tag{5}
$$
除概率至多 $C'\exp(-n^{\delta/2})$ 外。确实 (1) 的右边至多 $4 n^{2+5\epsilon}$，可用连续鞅指数界。又
$$
    X^{\mathsf T} C X-\operatorname{Tr}(CQ)
                 =2\int_0^\infty (C\widehat X)^{\mathsf T}d\widehat X .
$$
右端的二次变差在 $\mathcal G$ 上也至多 $4 n^{2+5\epsilon}$。这里用了 $\|C\widehat X\|_\infty\le n^{2\epsilon}$，且 $d\bar Q$ 逐项支配 $dQ$ 的绝对值。因而令
$$
    \mathcal G_*=\mathcal G\cap\{\text{(5) 成立}\}
                     \cap\{|\operatorname{Tr}(CQ)-\operatorname{Tr} C^2|
                                                          \le 2D_*\},
$$
其与 $\mathcal G$ 只相差上述指数小的概率，改变常数即可。这两步只用了 (3) 的前两项。

取另一份独立的 $Y$ 及它的辅助揭示，先验及揭示规则都不变，用撇标其矩阵和事件。固定第一份在 $\mathcal G_*$ 上的样本，以 $B=Q$ 对第二份作二次型估计。因为 $\|\bar Q'\|_{\rm op}\le\max_i r_i'$，在 $\mathcal G_*'$ 上有
$$
      4n^{2\epsilon}(r^B)^{\mathsf T}\bar Q' r^B
      \le 4n^{2\epsilon}\max_i r'_i\sum_j r_j^2
                 \le 4n^{4-\delta+3\epsilon}.
$$
于是
$$
   \Pr\big(\mathcal G_*,\mathcal G_*',
         \ |Y^{\mathsf T}Q Y-\operatorname{Tr} C^2|>3D_*\big)
                      \le C'\exp(-n^{\delta/2}).                    \tag{6}
$$
这里第二份的中心是 $\operatorname{Tr}(QC)$，所以需要第一份的迹估计。指数小的例外将在两份平移的密度乘积中使用。

## 相对匹配高斯的二次矩

取 $J=C(I+2t C)^{-1}$，$w=(I-tJ)Y$。两份平移高斯密度的乘积除以 $\mathcal N(0,I+tC)$ 的密度并积分，得
$$
    \frac{\det(I+t C)}{\sqrt{\det(I+2t C)}}\
      \exp\!\left(t X^{\mathsf T} w
             -\tfrac12 t^2(X^{\mathsf T}J X+Y^{\mathsf T}J Y)\right).
                                                                    \tag{7}
$$
在 $\mathcal G_*,\mathcal G_*'$ 上，取对数后这是
$$
          t X^{\mathsf T} w-\tfrac12 t^2\operatorname{Tr} C^2
                                     +O(t^2 D_*).                   \tag{8}
$$
事实上 $\|C\|_{\rm op}\le n^\epsilon$，行绝对和也有此界，$t\|C\|_{\rm op}=o(1)$。行列式的对数等于 $\tfrac12 t^2\operatorname{Tr} C^2+O(t^3 n^{2+3\epsilon})$。两个二次型可把 $J$ 换成 $C$，每项在乘上 $t^2$ 后只耗 $O(t^3 n^{2+4\epsilon})$，再用 (5)。由于逆阵还可在最大行绝对和范数下作级数展开，
$$
       \|w-Y\|_\infty\le C' t n^{2\epsilon},\qquad
              |w^{\mathsf T} Qw-Y^{\mathsf T}QY|
                    \le C' t n^{2+4\epsilon}=o(D_*).
$$

在 (6) 去掉的例外以外，$w^{\mathsf T}Qw\le\operatorname{Tr} C^2+4D_*$。给定第二份样本，第一份的指数鞅给
$$
            \mathbb E_X \exp\!\left(t X^{\mathsf T}w
                              -\tfrac12 t^2 w^{\mathsf T}Qw\right)
                                      \le 1 .
$$
非负性允许在指数补偿后去掉两份限制。结合 (8)，此部分对 (7) 的期望贡献至多 $\exp(C' t^2D_*)$。在例外上，先用 Cauchy。于 $\mathcal G_*,\mathcal G_*'$ 仍有 $w^{\mathsf T}Qw\le C' n^{2+3\epsilon}$，用两倍参数的同一指数鞅，(7) 的二次矩在两份限制内至多 $\exp(C'n^{2a+3\epsilon})$。于是例外项总贡献指数小。

只在 $\mathcal G_*$ 保留信号样本，不再归一，得到的弱报告次概率对匹配高斯的密度记作 $g$。刚证得
$$
        \int g^2\,d{\cal N}(0,I+tC)\le 1+O_\delta(n^{-\delta/10}),
                   \qquad \int g\,d{\cal N}(0,I+tC)=\Pr(\mathcal G_*).
$$
对 $g-1$ 用 Cauchy，再加回去掉的质量，即为 (4)。证明没有把 $Q$ 代入真正的高斯参考，参考协方差始终是确定的 $I+tC$。

## 两个端点

取[未来面](../reconnect/array.md#平面与结论)及[开关先验](../cascade/switch.md)，三维最近邻，周期磁化率端点，$N=3,4$。置 $n=1/h$，$X_*=hR$，$\rho=1+\eta$，在法向距离至少 $X_*$ 的时刻停下，历史为 $\mathcal Y$。中心数至多 $C_0 n^2$，彼此相隔至少 $c X_*$。在每个中心以半径 $c' X_*$ 的权 $p_i$ 取
$$
           A_i=q_{p_i}/B,\qquad B=b_R n^\rho ,
$$
总绝对权至多一，高度至多 $C X_*^{-3}$，$c'$ 充分小。允许带号及窗口为单点的情形。取 $H=P$ 或 $Q_{\rm sw}$ 为一枚二值开关。以下辅助揭示从给定 $\mathcal Y,H$ 的律出发。该律是有格条件的后验的一份切片，再给任意逐点正权仍有正关联。写
$$
               V=G+\sqrt t A,\qquad
               0<t\le n^{-1+a}.
$$

假设对某个 $0<\delta<1/4$，有某一套如上揭示使
$$
        \boxed{\qquad
                \Pr\!\left(\sum_i r_i^2>n^{3-\delta}\right)
                                \lesssim n^{-\delta}.
              \qquad}                                               \tag{9}
$$
概率包括实际历史、开关及辅助观测，不需对历史取上确界。则对 $\eta,a>0$ 充分小，只依赖 $\delta$，存在 $c_\delta>0$ 使
$$
       \mathbb E\big|\Pr(H=1\mid\mathcal Y,V)
                     -\Pr(H=1\mid\mathcal Y)\big|^2
                                \lesssim n^{-c_\delta}.             \tag{10}
$$
可先固定 $c_\delta$，再减小 $\eta,a$。

事实上取 $\epsilon=\delta/2000$，$\eta<\epsilon/100$。对给定 $\mathcal Y$ 的两份端点律用下标 $0,1$，以 $p=\Pr(H=1\mid\mathcal Y)$。设 $\chi=p(1-p)$。除去 $\chi<n^{-\epsilon/4}$，损失至多 $n^{-\epsilon/4}$，因为 (10) 的条件期望至多为 $\chi$。以下所说的超多项式小都允许预先指定任意负幂。

先在未给 $H$ 的实际后验下用[未来面行和 (1)](../reconnect/arrayline.md#未来整面条件协方差的行和)于绝对权窗口以及[开关和目标的协方差 (2)](../discovery/tilt/delay.md#一份后验)的[开关版本](../cascade/switch.md#一份时钟)，得
$$
  \max_i \sum_j \operatorname{Cov}(\bar A_i,\bar A_j\mid\mathcal Y)
                           \le n^{\epsilon/3},\qquad
  \max_i \operatorname{Cov}(H,\bar A_i\mid\mathcal Y)
                           \le n^{-1+\epsilon/3}                    \tag{11}
$$
除概率超多项式小外。后一估计的用法是先对每个真实点应用该页的整段对偶论证，开关有界且保留格条件，给定开关后在过去带有密度高矩的磁倾斜，故真实过去的单点预测仍可按该页取矩。未给开关时在无序对中同样保留两个开关的无序值。首值由[初始两点](../cascade/switch.md#两个相反方向的开关)给 $O(b_R)$。按法向距离下界 $c X_*$ 截断，取该页损失参数为 $\eta$，实际点的条件协方差固定阶范数至多 $C_p b_R n^{5\eta}$。平均后除以 $B$，再对至多 $C_0 n^2$ 个中心用足够高的固定阶，得到 (11)。给出 $H$ 后的有序性还保证
$$
     p_b \bar C_b\le\operatorname{Cov}(\bar A\mid\mathcal Y)
$$
逐项成立，$p_1=p,\ p_0=1-p$。这是全协方差公式，另一端及两端均值的协方差都逐项非负。故在上述历史上两端都满足 (2) 的行和界。

(2) 的高矩界由[窗口总量 (2)](../reconnect/array.md#窗口总量)、条件 Jensen 及 Markov 得到，所需矩阶再取大即可。对 (3) 的前三项，无须 (9)。第一项用 Doob，第二项用鞅平方函数不等式于 $\sum_i\bar A_i$，其任意固定阶范数至多 $C_{p,\zeta} n^{1+\zeta}$，$\zeta>0$ 任意。第三项用
$$
                    r_i^2\le\bar Q_{ii}\ \mathbf1^{\mathsf T}\bar Q\mathbf1
$$
并对单枚 $\bar A_i$ 同样估计 $\bar Q_{ii}$。故三项对实际联合样本的失败概率超多项式小。由 (4)、(9) 与 Jensen，在 (11) 保留的历史上，各端报告对各自匹配高斯的距离以 $p_b$ 加权平均为 $O(n^{-\delta/25})$。

再比较两份匹配高斯。按[端点有序耦合](../positive/endpoint.md#一份端点估计)，两端样本可取 $q^1\ge q^0$。于是
$$
    \mathbb E[|A_i^1-A_i^0|\mid\mathcal Y]
             \le \mathbb E[\bar A_i^1-\bar A_i^0\mid\mathcal Y]
             \le n^{-1+\epsilon/3}/\chi \le n^{-1+\epsilon}.
$$
相应的两列均值记为 $m_b$。由 (2) 的高矩，在两端把中心化 $A$ 截到 $n^\epsilon$，逐个协方差的误差小于 $n^{-10}$。故
$$
     \|m_1-m_0\|^2\lesssim n^{2\epsilon},\qquad
     \max_{ij}|(C_1-C_0)_{ij}|\lesssim n^{-1+2\epsilon},\qquad
     \|C_1-C_0\|_{\rm HS}^2\lesssim n^{1+3\epsilon}.
$$
最后一项以 (2) 的行和界支付所有条目的绝对和。两份高斯的相对熵至多
$$
      C'\big(t\|m_1-m_0\|^2+t^2\|C_1-C_0\|_{\rm HS}^2\big).
$$
这由高斯密度直接积分，对协方差之比的特征值用 $x-1-\log x=O((x-1)^2)$，因为两阵都在 $I$ 与 $2I$ 之间。取 $a<\delta/100$ 后，Pinsker 给出的距离为 $O(n^{-1/3})$。给定历史时，(10) 的条件期望至多为 $2\chi$ 乘两端报告的总变差距离，因为左侧平方可换成绝对值再用 Bayes 公式。综合各项即得 (10)，可取 $c_\delta=\epsilon/4$。

于是 (9) 若在[额外读数的两端检验](../positive/probe.md#一段报告和额外读数)所需的各个实际末时刻成立，便能控制其中的 $D$。选固定充分大偶数 $k$，使 $a=1/k$ 足够小。[对数似然](../arrival/likelihood.md)中 $23a$ 和 $1-\gamma+a$ 都可小于 $c_\delta/8$。至于 (9)，直接用 (3) 的第二、第三项只有 $n^{3+2\epsilon}$。这里尚未得到所需的严格改进。
