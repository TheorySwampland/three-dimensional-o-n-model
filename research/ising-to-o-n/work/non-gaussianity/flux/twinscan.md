# 两个独立输入的和按面读取

**研究推导，待复核。** 结合[两个输入的和报告](../reconnect/twin.md)与[逐列减速](stripprice.md)。在同一份顺序实验上，对差的核始终是非负鞅。这样异常点对可追溯至观察以前的随机核。以下先处理两份梯度差在不同终点的费用。

## 先验和速率

用[一侧磁窗](../discovery/slab.md#设置和结论)的三维最近邻 $N=3,4$、偶周期磁化率端点、该温度周期热力学极限。取任意 $1<\rho<3/2$ 的二荷纪录，$b=b_R,\ n=R^3,\ Y=n b^2$，$\beta=3-2\rho$。$q$ 为第一块平方振幅减均值，$P$ 表 $F,G$ 之一，$D=\operatorname{Cov}(F,G)$，$h_i=\operatorname{Cov}(P,q_i)\asymp b$ 于测量盒 $I$。取两份独立的完整样本，加撇区分。对原图读数 $L$ 置
$$
     L^\pm=(L\pm L')/\sqrt2,\qquad U_i=q_i^+,\quad V_i=q_i^- .
$$
只报告 $U$，各面依次读一个单位时段。记当前后验下的矩
$$
 \begin{gathered}
      R_{ij}=\widehat{V_i V_j},\qquad a_i^P=\widehat{P^- V_i},
                   \qquad v_i^P=\operatorname{Cov}_s(P^+,U_i),\\
            K^P_{ij}=\operatorname{Cov}_s(P^-V_i,U_j).
 \end{gathered}
$$
$R$ 有下标时专指对差的核。取 $0<\gamma<\beta,\ \delta>0$，用[全部未来点](stripprice.md#设置与判据)的 $E_l(k),B_l(k),t=l/R$，在第 $k$ 面
$$
 \begin{gathered}
    T_{jl}^2=\sum_P\sum_{i\in E_l(k)}(K^P_{ij})^2,\\
    \frac{\tau}{\lambda_j}
       =Y+\frac Yb\sum_P a_j^P
          +\sum_l t^{-\gamma}\!\!\sum_{v:\,v_1\in B_l(k)} R_{jv}
          +\frac{n\sqrt\tau}{Y}\sum_l t^{-\delta}T_{jl}^2 ,
                    \qquad j\in J_s .                               \tag{1}
 \end{gathered}
$$
$v$ 限于 $I$。给定历史，先验乘逐点因子
$\exp(O_i U_i-\tfrac12 u_i U_i^2)$，其中 $u_i$ 是累计精度。由[和与差 (2)](../reconnect/twin.md#先验与试验)的证明，后验对 $(q,-q')$ 满足格条件且交换两个输入不变。因此 $R_{ij},a_i^P$ 均为非负鞅，而且
$$
        |\operatorname{Cov}_s(U_i,U_j)|\le R_{ij},\qquad
               |v_i^P|\le a_i^P,\quad
             a_i^P-v_i^P=-2\operatorname{Cov}_s(P,q'_i)\ge0 .
                                                                    \tag{2}
$$
这些陈述先在有限周期图证明，涉及有限份报告似然 的积分可传到周期热力学极限。每个固定尺度的速率由有界信号的后验量给出，分母有正下界，对有限个报告参数局部 Lipschitz。

## 不同时刻的一份交叉费用

对每个对齐二进块 $B$，长 $l$，仍有[顺序时钟 (2)](../discovery/tilt/clock.md#伴随估计)，取 $u=\tau t^\gamma$ 和信号 $U$。确实对偶积分展开中，在较晚时刻把协方差取绝对值并换成 $R_{ij}$，再按非负鞅条件回较早时刻即可。特别地对任何读数 $L$，
$$
       \mathbb E\int\sum_j\lambda_j
                \operatorname{Cov}_s(L,U_j)^2\,ds
                   \le \tau\operatorname{Var}(L).                   \tag{3}
$$
这里取整个时程。令 $e_i$ 为第 $i_1$ 面的终点。则
$$
         \sum_i\mathbb E \int_{e_i-1}^{e_i}(a_i^P-v_i^P)\,ds
                                                 \le C\tau n b .    \tag{4}
$$
事实上在任一时刻 $s$，(2) 的差的均值是
$2\operatorname{Cov}(\widehat P_s,\widehat{q'_i}_s)$，初始两份样本独立。按创新等距写成交叉变差。在 $[e_i-1,e_i]$ 积分后，同一时刻 $r$ 的交叉变差系数多出确定权 $\chi_i(r)=|[r,\infty)\cap[e_i-1,e_i]|$。由交换性及 (2)，
$$
        \left|\sum_i\chi_i(r)\operatorname{Cov}_r(q'_i,U_j)\right|
                             \le 2^{-1/2}\sum_i R_{ij}.
$$
于是用 Cauchy，第一份平方积分由 (3) 至多 $C\tau$，第二份至多
$$
       C\mathbb E\int\sum_j\lambda_j(\sum_i R_{ij})^2\,dr
        \le C\tau\sum_{i,j}\mathbb E R_{ij}(0)\lesssim \tau nY .
$$
末步用每个位置只启用一段及原图行和界。得 (4)。

由[对差梯度的重合费用](../reconnect/twin.md#对差梯度的重合费用)，终局有
$\operatorname{Cov}_{\rm 终}(F^+,G^+)\ge-\widehat{F^-G^-}_{\rm 终}$。因而
$\mathbb E\int\sum_j\lambda_j v_j^F v_j^G\,ds\le2D$。用 (2)、(4) 和 $\lambda_j a_j^P\le\tau b/Y$，逐因子换回非负的 $a$，得到
$$
          \boxed{\quad
             \mathbb E\int\sum_j\lambda_j a_j^F a_j^G\,ds
                                         \le2D+C\tau^2 .\quad}      \tag{5}
$$
这里无需把各面上的交叉费用分别当成一次全程方差。

## 所需的列平方和

对每个目标 $i$，$da_i^P=\sum_j\sqrt{\lambda_j}K_{ij}^P\,dW_j$，$W_j$ 是创新。由 (1) 及 Doob，
$$
        \sum_{i,P}\mathbb E\sup_{s\le e_i}
                        |a_i^P(s)-h_i|^2\le C\sqrt\tau\,Y .          \tag{6}
$$
确实每个时刻 $\lambda_j\sum_l t^{-\delta}T_{jl}^2\le\sqrt\tau Y/n$。在 $D/\tau\to0,\ \tau\to0$ 下，按[逐列论证](stripprice.md#在读到自己以前保住响应)，(5)、(6) 使 (1) 的左侧除以 $Y$ 在均匀活跃位置和时刻上依概率趋于无穷。前三项除以 $Y$ 的平均仍有界，因 $R$ 是鞅且薄层初值行和至多 $C Y t^\beta$。所以
$$
      \tau^{1/4}\sum_l t^{-\delta/2}B_t\longrightarrow\infty,\qquad
       B_t=\frac1{\sqrt n\,Y}\mathbb E\int\sum_{j\in J_s} T_{jl}\,ds .
                                                                    \tag{7}
$$
特别可取同一档 $B_t\ge\tau^{-1/4}t^\delta$。以下在这份实验中始终只观测和，未把对差当作输入。
