# 两条普通桥的相遇、信息量与剩余配分函数

**研究推导，待复核。** 本文只读**原始普通桥**。有限零场铁磁单位球面图，$N\ge2$，$\kappa=N/2$，$\max_i\sum_j J_{ij}\le B$。取同一非负非零实窗 $f$，$M=s_f^1/\sqrt{\langle(s_f^1)^2\rangle}$。设
$$
       d=1-\langle M^4\rangle/3,\qquad m=1-d\in[1/3,1].
$$
下界由 Cauchy，上界由[磁窗 Lee–Yang 乘积](../common/README.md#用一个固定实场检验)。$P$ 为两份单独抽取的 $f\to f$ 普通桥概率律的乘积。两桥也可在同一张图上指定配对，只除一次真空配分，仍用同一窗方差单位。因三种配对等权，同图质量为 $m$，归一后记为 $Q$。每条桥包含实际步列与时间，$S$ 表两条桥的步列，不含时间。

两桥在各点的实际总时间列记为 $t,u$。设 $K$ 为两条步列共同经过的**不同顶点数**，包括端点。$Z(q)$ 为各点自旋乘 $\sqrt{q_i}$ 后的方向配分。只在 $t+u<\mathbf1$ 上定义
$$
 \begin{split}
 W&=\log\frac{Z(\mathbf1-t-u)Z(\mathbf1)}
                  {Z(\mathbf1-t)Z(\mathbf1-u)},\\
 V&=(\kappa-1)\sum_i
           \log\frac{(1-t_i)(1-u_i)}{1-t_i-u_i}\ \ge0 .
 \end{split}                                                        \tag{1}
$$
这里 $W$ 是两次扣除半径共同产生的对数配分差，无符号假设。本文的 $W$ 不表示高斯反设。

## 两条有限图下界

有仅依赖于 $N,B$ 的 $c>0$，可取 $c=-\log(1-e^{-4B}2^{-2\kappa})$。对 $K$ 也允许只计任意指定子集 $I$ 的共同格点 $K_I$，右边的 $W$ 仍用全图。记 $a=(\kappa-1)/[\kappa(\kappa+1)]$。则
$$
 \boxed{\begin{aligned}
 d+\mathbb E_Q(1-e^{-W_+})
     &\ge \mathbb E_P(1-e^{-cK}),\\
 -\log(1-d)+\mathbb E_Q W
     &\ge D_{\rm KL}(Q_S\Vert P_S)+(c+a)\mathbb E_Q K\\
     &\ge -\log\mathbb E_P e^{-(c+a)K}.
 \end{aligned}}                                                       \tag{2}
$$
第一行左侧的期望还可以乘 $m$，因此即使 $W_+$ 的尾部很大，也只需要在同图概率下控制一个有界量。更具体地，对 $v\ge0$，
$$
 \boxed{\qquad
 Q(W<cK-v)\le e^{-v}/m .
 \qquad}                                                             \tag{3}
$$
因此，若同图桥以正概率有许多共同点，那么要使同窗四点亏损很小，就会在同图样本上付出至少与共同点数成正比的对数配分增益。若只知道独立相遇，用 (2) 第一行就有正概率的增益检验，无须转移交点数。

### 先给定步列

由[绝对时间 (4)](../../traceaxis/active.md#普通链的绝对时间)，单桥的密度是步权乘 $Z(\mathbf1-t)/Z(\mathbf1)$ 再乘 $\prod_i(1-t_i)^{\kappa-1}$。同图两桥则把两个时间相加。因此
$$
             m\,dQ=\mathbf1_{\{t+u<\mathbf1\}} e^{W-V}\,dP .          \tag{4}
$$
给定一条步列，若在 $i$ 有 $l\ge1$ 次停留，固定其它点全部时间，$t_i$ 在单桥中是 $\operatorname{Beta}(l,\kappa)$ 再乘一个有界密度比。确实把 $l$ 个时间加起来给单纯形因子 $t_i^{l-1}/(l-1)!$，只改该点半径时作用改变至多 $2B$，故密度相对 Beta 在 $[e^{-2B},e^{2B}]$。对 $l\ge1$，$t_i>1/2$ 的 Beta 概率至少 $2^{-\kappa}$，由相对 $l=1$ 的密度比递增可见。$P$ 中两桥独立，所以任一共同点的两份时间之和超过一的条件概率至少 $1-e^{-c}$。这个下界对给定两步列及其它点的全部读数一致。依次检验共同点，得到
$$
                P(t+u<\mathbf1\mid S)\le e^{-cK}.                  \tag{5}
$$
不需要假设同一条桥各点的时间独立。

将 (4) 在可行域积分，把质量超过 $P$ 的部分用
$m\,\mathbb E_Q(1-e^{-W_+})$ 上控，得 (2) 第一行。将 (4) 限制到 $W<cK-v$，舍弃 $V$ 并给定 $S$ 用 (5)，得到 (3)。

### 按实际重合点计算径向项

在 $Q$ 中，给定两桥都访问 $i$，**不固定步列**时，$(t_i,u_i,1-t_i-u_i)$ 为 $\operatorname{Dirichlet}(1,1,\kappa)$，见[同点时间律 (4)](../../reconnect/pin.md#真实时间在钉点的分配)。一份单独余量 $1-t_i$ 的对数期望为 $-1/(\kappa+1)$，共同余量的为 $-1/\kappa-1/(\kappa+1)$，直接对密度 $(\kappa+1)s^\kappa$ 与 $\kappa(\kappa+1)s^{\kappa-1}(1-s)$ 积分可知。因此
$$
     \mathbb E_Q V=a\,\mathbb E_Q K,\qquad
     -\log m+\mathbb E_Q W
                     =D_{\rm KL}(Q\Vert P)+a\,\mathbb E_Q K .       \tag{6}
$$
固定有限图上 $W$ 有界，$V$ 可积。相对熵按步列分解，条件熵至少为 (5) 右侧的负对数，因 $Q$ 只在可行域有质量。于是得 (2) 第二行。最后一行对 $e^{-(c+a)K}dP_S$ 归一化后用相对熵非负。

还可把 (2) 中的相遇损失局部化到先验所见的步列事件。任取步列事件 $E$，
$$
 c\,\mathbb E_Q[K\mathbf1_E]
 \ \le\ \mathbb E_Q[W\mathbf1_E]
     + Q_S(E)\log\frac{P_S(E)}{m Q_S(E)}
     -\mathbb E_Q[V\mathbf1_E] .
$$
这是对条件于 $E$ 的两律重复相对熵步骤。空质量按零计。给定 $E$ 后没有理由把 $V$ 用未筛选的 Dirichlet 平均替换。

## 仅由两条桥相互预测也要付出信息

取同图概率 $Q$ 的两条桥完整记录 $L_1,L_2$。令 $n_i,l_i$ 为两者在 $i$ 处各自的停留次数。存在常数 $b=b(N,B)>0$ 使
$$
       \boxed{\qquad I_Q(L_1;L_2)
       \ \ge\ I_Q(t;u\mid S)\ \ge\ b\,\mathbb E_Q K .\qquad}        \tag{7}
$$
这里与 (6) 的区别是互信息自动以同图各自的真实边缘为参考，允许这些边缘与单桥律不同。

首式把步列和时间按链式法则分开即可。固定两步列后，以同一确定顺序给出各点的时间对，有
$$
     I_Q(t;u\mid S)\ge
       \sum_i I_Q(t_i;u_i\mid S,t_{<i},u_{<i}).
$$
先用链式法则逐一分出 $t_i$，在其对应项内按 $u_{<i},u_i,u_{>i}$ 的顺序再分一次，保留中项。固定一个共同点的历史，记 $n=n_i,l=l_i$。由与 (5) 同样的密度比较，这一对时间与余量的律，相对 $\operatorname{Dirichlet}(n,l,\kappa)$ 的密度在 $[e^{-2B},e^{2B}]$。先固定其余所有点再混合，界保持不变。

这个条件律下 $t_i>n/(n+l)$ 及 $u_i>l/(n+l)$ 各自的概率都有统一正底 $b_0$。以第一项为例，用独立单位速率 Gamma 变量，保留形状 $n$ 的变量至少为 $n$，另一个形状 $l+\kappa$ 的变量至多为 $l$。这两个概率分别随正整数参数趋于无穷而趋于 $1/2$，因为整数部分是独立指数和，固定形状的附加量除以标准差趋零。有限剩余项均严格正。因此条件边缘乘积给不可行域至少 $b_0^2$ 的质量，条件联合律却完全避开该域。每个共同点至少付 $-\log(1-b_0^2)$，相加得 (7)。

(7) 对时间记录的细节敏感，不能从宏观弱收敛到独立桥反推出它趋零。特别是，还没有排除 (2) 中的配分增益恰好抵消相遇损失。

## 将正增益定位到不同格点

在 $t+u<\mathbf1$ 上取 $q(r,s)=\mathbf1-rt-su$，$0\le r,s\le1$。记
$$
   W_{\ne}=\sum_{i\ne j}t_i u_j\int_0^1\!\!\int_0^1
               \partial_i\partial_j\log Z(q(r,s))\,dr\,ds ,
$$
导数针对平方半径。若每个点至少有一条强度 $\ge J_0>0$ 的关联边，则有仅依赖 $N,B,J_0$ 的 $\sigma>0$ 使
$$
          \boxed{\qquad W\le W_{\ne}-\sigma\sum_i t_i u_i .\qquad}    \tag{8}
$$
这里保留异点导数的正负号。若 $E_{ij}=J_{ij}\sqrt{q_iq_j}\,s_i\cdot s_j$（自旋仍为单位方向），$E_i=\sum_j E_{ij}$，则直接微分给
$$
       \partial_i\partial_j\log Z(q)=
       \frac{\operatorname{Cov}_q(E_i,E_j)+\langle E_{ij}\rangle_q}
                    {4q_iq_j},\qquad i\ne j .
$$

与[两外段的配分差](../../stair/outer.md#先扣两外段)一样，二次积分给 $W$，且每个同点项非正。为得严格常数，固定 $i$ 以外的半径，转动使该点方向为第一轴，删点后记 $X=\sum_j J_{ij}\sqrt{q_j}\,s_j^1$。则
$$
       F(v)=Z(q_i=v)/Z(q_i=0)=\mathbb E_{\rm 删点} e^{\sqrt v X}
              = e^{a_0 v}\prod_l(1+\lambda_l v)
$$
由[实源乘积](../common/README.md#用一个固定实场检验)，$a_0,\lambda_l\ge0$。若 $q_j\ge1/2$ 对所有邻点成立，删点图相关非负给
$$
       B^2/2\ge a_0+\sum_l\lambda_l=\mathbb E_{\rm 删点}X^2/2
                                    \ge J_0^2/(4N)=:a_* .
$$
取固定大 $T$ 使 $B\sqrt T\le a_* T/2$。由 $|X|\le B$ 及 $\log(1+x)\ge x-x^2/2$，
$$
       a_* T-\tfrac12 T^2\sum_l\lambda_l^2\le\log F(T)\le B\sqrt T .
$$
故 $0\le v\le1$ 时 $-(\log F)''(v)\ge (a_*/T)/(1+B^2/2)^2$。积分方块的 $0\le r,s\le1/2$ 部分所有半径平方都至少 $1/2$，其余部分用非正性，即得 (8)。

例如只有一个孤点时不满足 (8) 的正边条件，但 (4)–(7) 仍可直接核对。此时 $W=0$，独立时间为两份 $\operatorname{Beta}(1,\kappa)$，同图为 $\operatorname{Dirichlet}(1,1,\kappa)$，$K=1$，$m=\kappa/(\kappa+1)$，$D_{\rm KL}(Q\Vert P)=-\log m-a$。
