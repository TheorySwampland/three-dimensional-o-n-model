# 稀疏随机钉扎把真实弱场传给固定半径的符号图

研究推导，待复核。三维最近邻，$N=2,3$。先在零场偶周期立方盒用[同一半径的喷洒](spray.md)及其记号。取非负场表 $h$。记原球面在此场下的单轴均值为 $M_i(h)$，真零场半径律为 $\lambda$，$K$ 为原零场一个坐标的二点。固定 $0<s\le1$。本页给出对每张有限场表的比较及发散点的分数矩结论，不把分数矩发散当成逐环境发散。

## 每个起点的比较

取原符号 FK 图并按参数 $s$ 喷洒，$C_i^s$ 为所得的根簇。另记 $\widehat M_i^t(h)$ 为先用**原零场**的 $\lambda$ 抽半径，然后在耦合 $t r_i r_j$、场 $h_i r_i$ 的 Ising 中取 $r_i\sigma_i$ 均值，再对半径平均。则有
$$
 \boxed{\qquad
  \widehat M_i^\beta(h)\le M_i(h),\qquad
  c s M_i(h)
    \le \mathbb E\left(1-e^{-2\sum_{j\in C_i^s}h_j}\right)
    \le C\,\widehat M_i^{\beta+s}(2h).
 \qquad}                                                             \tag{1}
$$
常数在任意正紧温区统一，场表不受大小限制。第一式是因为给球面加场，半径相对原零场律的密度比为 Ising 配分比。由 Griffiths 它逐坐标非降，而 $r_i\sigma_i$ 的条件均值也非降。用[半径正关联](spray.md#半径的最大外界和最小外界)即可。

## 独立钉扎支配真场

沿与 $X$ 垂直的 $Y$ 方向给原图加场 $h$。给定自旋 $s_i$，在每点独立抽
$$
                  L_i\sim\operatorname{Poisson}(h_i(1+Y_i)).
$$
这些计数可被独立的 $\operatorname{Poisson}(2 h_i)$ 上包络，直接先抽后者再按自旋概率 $(1+Y_i)/2$ 留下即可。记上包络的非零支撑为 $B$。它的分布是各点独立、概率 $1-e^{-2h_i}$ 的点集。

给定所有 $L$，自旋律相对零场律只多乘
$\prod_i(1+Y_i)^{L_i}$，因为 Poisson 的指数抵消外场。$B$ 上全钉成 $Y+$ 所得的任一点 $Y$ 均值不小于这个条件均值。说明所需的比较。在给定 $r_i'=|Y_i|$ 后，上式的单点因子给符号 Ising 加非负场 $L_i\operatorname{arctanh}r_i'$，并乘 $(1-(r_i')^2)^{L_i/2}$。要与全钉扎比较，先给定 $B$ 内所有半径。其余半径的律相对原零场的同一条件律，多出的因素是上述符号加场的配分比，它关于 $B$ 外的半径非降。更直接地，固定 $B$ 内半径，把这些非负符号场升到无穷，$B$ 外的半径及 $Y$ 均值都增加。此步各场强度固定，格条件和配分比单调性适用。再把固定的 $B$ 内半径提高到一，余下的符号是正向边界场增强、正交配分反向，对 $B$ 外半径的密度比非降。最后在 $B$ 内的上界就是一。故以 $m_i(B^c)=1$ 补充 $i\in B$ 的约定，
$$
                    \mathbb E_B m_i(B^c)\ge M_i(h).                \tag{2}
$$

使这份 $B$ 与喷洒图独立。令 $q_i(s)=\Pr(C_i^s\cap B\ne\varnothing)$。由[微分式 (1)](spray.md#一个依赖实际记录律的微分界)，
$$
      q_i'(s)\ge c\,\mathbb E[
               \mathbf1_{\{i\notin A_s\}}m_i(B^c)]
                 \ge c(M_i(h)-q_i(s)).
$$
这里对更大集合钉扎的单调性用的是 $Y$ 方向。积分得到 $q_i(s)\ge(1-e^{-cs})M_i(h)$，即 (1) 的第一步下界。

## 补回外场上的真实半径

给定半径，在较强条件 Ising 图的 FK 表示中再把外场接向同一个点。其内部图支配喷洒图，外场边的条件开率至少为 $\tanh(2h_j r_j)\ge1-e^{-2h_j r_j}$。所以
$$
  \widehat M_i^{\beta+s}(2h)
       \ge\mathbb E\left[r_i\left(1-e^{-2\sum_{j\in C_i^s}h_j r_j}\right)\right].
$$
在喷洒试验给定全部原边及喷洒边的开闭状态后，各个 $r_j$ 给定其它半径时仍有统一正的均值下界，见[闭边和开边的条件密度](spray.md#从外向内揭示)。故每个 $r_i r_j$ 也有统一正的均值下界，包括 $i=j$。对一张固定根簇令 $H=\sum_{j\in C_i^s}h_j$，若 $H>0$，由凹性
$$
      1-e^{-2\sum_{j\in C_i^s}h_j r_j}
         \ge \frac{\sum_{j\in C_i^s}h_j r_j}{H}\,(1-e^{-2H}).
$$
于是得到 (1) 余下的比较。

## 任意一组起点

对 $D$ 上任意非负非零表 $f$，令 $A=M_f(h)/\sqrt{K(f,f)}$。若 $A>0$，则
$$
   \boxed{\quad
       \Pr(C_i^s\cap B=\varnothing\ \text{对所有 }i\in D)
                   \le \left(e^{-cs A}+1/A\right)^2 .
   \quad}                                                            \tag{3}
$$
记左边为 $p(s)$。在钉扎耦合中
$$
       m_f(B^c)\ge\mathbb E_h(Y_f\mid L)=Z .
$$
注意右边只给定保留下的计数，不给定用来上包络的 $B$。对固定的计数表和任何包含其支撑的 $B$，前面的比较逐表成立。$\mathbb E Z=M_f(h)$，且
$$
      \operatorname{Var} Z\le\operatorname{Var}_h Y_f\le K(f,f).
$$
最后一步先由 [D’Ambrosio 推论 1.5(b)](https://hexagonmath.org/pdf/2612.05780v2#page=3) 用单个横向分量支配纵向协方差，再由符号与正交块的格条件得到横向二点受零场二点支配。具体地，沿 $Y$ 加非负场使 $|Y|$ 律随机增大，给定 $|Y|$ 的其余一或二维铁磁块二点相应减小。把这份钉扎耦合独立于喷洒图使用。由同一微分式和 Cauchy，
$$
             -p'(s)\ge c\big(A p(s)-\sqrt{p(s)}\big).
$$
对 $\sqrt p$ 积分即为 (3)，当 $p=0$ 时由单调性即可。

## 每个无磁化发散点

若 $m_*(\beta)=0$、$\beta\in\mathcal D_N$，取原唯一平移不变零场 Gibbs 态的真实半径，再给定它取自由条件 FK 图并喷洒。在齐次 $h\downarrow0$ 下，
$$
      \mathbb E(1-e^{-2h|C_0^s|})\ge c s h^{\eta_N},\qquad
           \eta_2=\tfrac13,\qquad \eta_3=\tfrac5{11}.                \tag{4}
$$
右端使用 [XY 零场端点的弱场下界](../../../ising-to-o-n/work/lee/transverse.md) 和[三分量的弱场下界](../disorder/charge.md#有限图估计)。说明极限。原零场周期图的符号与开闭表局部收敛到该联合律，由[条件符号唯一性](mass.md#无磁化发散点)及给定符号后的独立开边即可。对固定 $h$，在半径 $R$ 截断簇探索，只要簇穿出就已经有至少 $R$ 个点，指数损失至多 $e^{-2hR}$。故有限图的 (1) 传到 (4)。

特别
$$
             \mathbb E |C_0^s|^{\eta_N}=\infty .
$$
否则对 (4) 乘 $h^{-\eta_N}$ 可用控制收敛送到零。由同记录的支配及凹性，固定半径后 $\beta+s$ 的自由条件 Ising 单位自旋磁化率 $\chi^r_{\beta+s}$ 也满足
$$
        \boxed{\qquad
               \mathbb E_\lambda[(\chi^r_{\beta+s})^{\eta_N}]=\infty .
               \qquad}                                              \tag{5}
$$
这里可先在增长的自由盒用支配再取递增极限。由于条件 Ising 和母图联合态在 $\beta$ 唯一，喷洒图用的就是这个极限。即使 $\chi^r_{\beta+s}$ 几乎处处有限，(5) 仍可能成立。
