# 有荷表中逐对自选单位

**研究推导，待复核。** 把[逐对换单位](../splice/gauge.md)传给保留割计数、可见场和辅助磁腿的半图。每一对的尺度可由整份记录选取。辅助磁腿的行不要求稀疏。

## 结论

取[有荷包围层的设置](enclosure.md#设置与结论)，$N\ge3$ 任意固定有限，$\beta_*$ 的指定周期极限态 $\pi$。仍先取柱长和横截面极限，再沿宽二荷纪录取 $R$。记 $\theta$ 为向右再深一格的中心割反射，$h_2$ 为该割所见的右辅助窗。记 $G(f,g)=\pi(z_f\bar z_g)$。取新割右侧 $k\ge1$ 对非负窗 $(f_i,g_i)$，令
$$
      c_i=G(f_i,g_i)>0,\qquad
      f_{i+k}=\theta g_i,\quad g_{i+k}=\theta f_i,\quad
      c_{i+k}=c_i,\qquad
      Q_{ij}=\frac{G(f_i,g_j)}{\sqrt{c_i c_j}} .
$$
对这 $2k$ 对要求
$$
 \begin{aligned}
 &\max_i\sum_{j\ne i}(Q_{ij}+Q_{ji})\le\delta ,\\
 &\max_{i,\,u\in\{h_2,\theta h_2\}}
             \frac{G(f_i,u)+G(g_i,u)}{\sqrt{c_i}}\le\delta .
 \end{aligned}                                                       \tag{1}
$$
则有绝对常数 $\eta_0>0$，对任意 $B>0$ 和 $0<\rho\le1$，$\delta$ 取足够小后，一致于原割的水平转移时间及 $0<\alpha\le1/2$，
$$
 \boxed{\quad
   \mathcal M\left\{
      \exists I\subset\{1,\ldots,k\},\ |I|\ge\rho k,\
      \inf_{a_i>0}\sum_{i,j\in I}
        \left(\frac{a_i A(f_i,g_j)}
                  {a_j\sqrt{c_i c_j}}\right)^\alpha
                            <\eta_0 |I|\right\}
               \ \lesssim_{B,t,\rho}\ e^{-Bk}.
       \quad}                                                       \tag{2}
$$
$A$ 是给定整份割记录和辅助次数的有向核。窗可取格点。若是格点且深度至多 $R^{1-\gamma}$，$\gamma>0$ 固定，则 (1) 第一项自动给第二项于充分大的 $R$。事实上 $Q_{i,i+k}$ 和 $Q_{i+k,i}$ 是沿法线的自反射二点除以 $c_i$。由[轴值比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，$g_R/c_i\lesssim R^{-\gamma}$，这里 $g_R$ 为轴值。点腿到辅助窗的二点至多 $C\sqrt{g_R}$，由窗的正定标间隙及[普通增长](../twoplane/regular.md#结论)即得。

## 给定记录的检验

在 (2) 的事件上，取一份使和严格小于门槛的 $I$ 和尺度表。删掉幂次后行和或列和超过 $\eta$ 的编号，其中 $\eta<1$ 为[保留常数项 (2)](../splice/gauge.md#在另一张表上保留常数项)的充分小常数。取 $\eta_0=\eta/4$，至少一半编号留下，记 $J$ 为保留集，$l=|J|$。在子表内各项都小于一，改成平方根时和只会更小。

在 $\nu$ 内采用正腿 $a_i z_{f_i}/\sqrt{c_i}$ 和负腿 $\bar z_{g_i}/(a_i\sqrt{c_i})$。固定可见资料及角表后的齐次多仿射式仍实稳定，见[有荷表的同号选择](../splice/charged.md#在固定记录下只保留同号选择)。因此引文的常数项下界对各独立符号都成立。按符号平均，得到
$$
        \nu(U_J)\ge 2^{-l},\qquad
        U_J=\prod_{i\in J}\left(1-\frac{z_{f_i}\bar z_{g_i}}{c_i}\right).
                                                                    \tag{3}
$$
这一步完全去掉了自选的 $a_i$。

## 镜像平方

用 $b$ 表辅助对数，$d_b=t^{2b}/(b!)^2$。按[镜像中的额外标签 (3)](../splice/charged.md#反射平方中的额外标签)，
$$
  \int_{\{b\}}|\nu(U_J)|\,d\mathcal M
       \le C_t d_b
          \big(\pi[U_J\theta\bar U_J
                         |z_{h_2}|^{2b}|z_{\theta h_2}|^{2b}]\big)^{1/2}.
                                                                    \tag{4}
$$
在 $U_J=1$ 时，根号项至多 $(C\max(1,b))^b$。故可先丢掉
$b>b_0=\lceil C_{B,t} k/\log(2+k)\rceil$ 的记录，代价 $O_{B,t}(e^{-Bk})$。

对其余次数，把 (4) 的平方内读数用两侧各自的独立符号展开，再取 $2l$ 对局部腿和 $2b$ 对辅助腿的齐次多项式。局部对使用 $\sqrt{c_i}$ 作单位，辅助腿分别除以 $1+b$。各局部行、列的非对角和至多 $C\delta$，因为跨到辅助块的一项至多 $\delta/(1+b)$。辅助块内部各项至多 $C/(1+b)^2$，故全表各项总和至多 $C(l+b)$，这不需要辅助行的逐行界。

对局部方向 $(\epsilon_i,-\epsilon_i)$ 和辅助方向 $(u,0)$，$u$ 实且 $|u|\le1$，用[占位对角 (1) 的部分对角版本](../splice/gauge.md#占位的对角)。所得多项式模至多
$$
                 [C(\delta+b/(l+b))]^{l+b}.
$$
取 $u^{2b}$ 系数强制辅助腿，恢复尺度，所失至多 $C^{2b}(1+b)^{4b}$，例如按 $u=\cos v$ 取最高频率。局部方向同时乘 $\mathrm i$ 只多模一系数。故 (4) 至多
$$
       C_t\, d_b C^b(1+b)^{2b}
                             [C(\delta+b/(l+b))]^{(l+b)/2}.
$$
前面各因子对 $b\le b_0$ 求和至多 $\exp(o(k))$。因 $l\ge\rho k/2,\ b_0/k\to0$，最后一项的指数下降率可先按 $B,\rho$ 任意指定，再取 $\delta$ 小和 $k$ 大。对 (3) 用 Markov 并对至多 $2^k$ 个 $J$ 求并即可。有限范围的 $k$ 由总质量界吸收。
