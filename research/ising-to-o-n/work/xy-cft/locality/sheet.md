# 临界二维采样与单侧薄层的信息率

**研究推导，待复核。** 沿用[极点识别](jet.md)的三维最近邻自由 XY 伸缩协变场，$1<q=2\Delta<2$。固定一个平面小方片 $D$，$\mathbf n$ 是其一侧单位法向。令 $r_n=2^{-n}$。只在距离该面 $3r_n$ 的平行片上按 $r_n$ 网格布点，各点读半径 $r_n$ 内的局部磁窗。故每层用 $O(r_n^{-2})$ 个位置，支撑全部严格在同一侧。也可用光滑曲面的一个小图，网格点按图坐标取样，沿指定单位法向偏移。

对不共形场及极点不同、在指定片邻域无极点的变换 $g,h$，用上述磁窗和[同一套公开门槛的一位回答](jet.md#一位读数的熵指数)。则任意充分靠近该片的 $M$ 个不同层，无论层间间隔如何，两种报告律满足
$$
        \boxed{\quad D(\mu_{g,M}\Vert\mu_{h,M})\ge c M .\quad}      \tag{1}
$$
交换两律也成立。特别，在任意小片的一侧，若原场与非平凡球反演场有一向次线性的这种熵子列，就必有完整磁共形协变。此结论对固定该片的球反演也适用。其极点可从**任意单侧薄层的芽**几乎必然识别，即使逐一去掉任意有限批较厚的层。

## 一阶量在各个层上的方差

取[小窗正多项式](jet.md#一次放大) $F$。写 $z_i$ 为观测中心，$r_i$ 为相应层半径。定义
$$
              G_{ij}=\left(\frac{\sqrt{r_i r_j}}
                              {r_i+r_j+|z_i-z_j|}\right)^q
                    \quad(i\ne j),\qquad G_{ii}=0 .
$$
任意两窗的磁腿配对至多 $C G_{ij}$。当两窗靠得很近时先对较大窗积分，利用 $q<3$ 即可。以下只用每层半径 $r$ 的网点在 $u\ge r$ 的任意球中至多 $C(u/r)^2$ 个。记半径 $r,s$ 的两层为 $I_r,I_s$，$r\ge s$，则
$$
\begin{aligned}
    B_{rs}&=(s/r)^{q-1},\\
    \sum_{j\in I_s}rsG_{ij}^2&\le C r^2 B_{rs}\quad (i\in I_r),\\
    \sum_{i\in I_r}rsG_{ij}^2&\le C s^2 B_{rs}\quad (j\in I_s),\qquad
    \sum_{i\in I_r,j\in I_s}rs G_{ij}^2\le C B_{rs}.               \tag{2}
\end{aligned}
$$
这是将距离按 $r$ 的二倍数分层，用 $2q>2$。同样允许 $r=s$。

取光滑权 $v$ 支在方片内，$y_i$ 为偏移前的面上网点，令
$$
        A_r=r\sum_{i\in I_r}v(y_i)
                      \big(F_{r,z_i}(\Phi_g)-E F(\Phi)\big).
$$
按[一次放大](jet.md#一次放大)，均值趋向
$\int v(y)K_F\cdot b_g(y)\,dy$，用曲面图时 $dy$ 取网格坐标面积。由[两跨边](../../os/cluster.md#结论)及 (2)，
$|\operatorname{Cov}(A_r,A_s)|\le C B_{rs}$，重合项由固定阶矩界。因此取任意 $M$ 个不同层的均值，方差至多 $C/M$。沿 $M=k^2$ 取几乎必然极限，删去有限层不改变极限。这给单侧芽中的极点识别。取带权可数窗口及权函数即可同时给 $b_g$；这里估计量在给定原场律时定义。必要时如[局部估计](jet.md#真样本的局部估计)一样用相邻两层去掉未知常数。

## 跨层合格集

记 $\mu,\nu$ 为 $g,h$ 下的两份律。在一个更小开片上取 $F$ 使
$K_F\cdot(b_g-b_h)>c_0>0$。先把全表限在该片。令
$V_i=F_{r_i,z_i}/E_\nu F_{r_i,z_i}$，令 $F_i$ 为按[独立门槛](bernoulli.md#条件独立的单比特读数)所得 $V_i$ 的局部无偏读数，即先对原多项式读一位，再在报告值中除去同一确定性期望。则
$$
   E_\nu F_i=1,\qquad E_\mu F_i\ge1+c_1 r_i,\qquad E_\mu F_i^4\le C .
$$
最后一项只需固定阶原磁矩。另有
$$
 \big|\operatorname{Cov}_\mu(F_i F_j,F_k F_l)\big|
      \le C\sum_{a\in\{i,j\},\,b\in\{k,l\}}
                           (G_{ab}^2+\mathbf1_{a=b}) .             \tag{3}
$$
标签不重合时先对门槛取条件均值，再对两组多项式用两跨边，每条跨边系数由 $C G_{ab}$ 控制。重合情形直接用四阶矩。

取 $0<2\eta<q-1$，$\tau_{rs}=\delta(\min(r,s)/\max(r,s))^\eta$。称子集 $I$ 合格若对每对层，包括同层，
$$
        H_{rs}(I)=\sum_{i\in I\cap I_r,\ j\in I\cap I_s}G_{ij}^2
                                              \le \tau_{rs}^2 .     \tag{4}
$$
每块算子范数至多为相应平方和的平方根。故整张 $G_{I,I}$ 的算子范数至多 $C_\eta\delta$，由层之间的行和界。选 $\delta$ 充分小，[正乘积比较 (5)](jet.md#一批小窗的正乘积)仍适用。该处最后的行和只用于控制算子范数；允许各点尺度不同，因为每条内边一致有界，跨边由本页 $G$ 控制。于是
$$
              E_\nu\prod_{i\in I}F_i\le
                         \exp\left(C\sum_{i,j\in I}G_{ij}^2\right)
                    \qquad (I\text{ 合格}).                       \tag{5}
$$

## 条件下的区块平方和

沿用[稀疏重抽](bernoulli.md#截断和重抽)，这次各址独立激活的概率 $p_i=\lambda r_i$，$\lambda>0$ 固定充分小。取 $H_i=\min(F_i,1/(2p_i))$ 和
$$
        t_i=\frac{p_i H_i}{1-p_i+p_i H_i}
                               \le\min(1/2,2p_i F_i).
$$
以 (5) 为参考，把 $p_i$ 下的
$\mathbf1_{I\text{ 合格}}\exp(-C\sum_{i,j\in I}G_{ij}^2)\prod_{i\in I}H_i$
对独立抽样取均值作熵检验。由同一对数估计、(2) 及乘积律正关联，
$$
\begin{aligned}
       D(\mu\Vert\nu)
           &\ge c_2\lambda M-C_2\lambda^2 M
                 +\sum_{r,s} E_\mu\log P_t(H_{rs}(I)\le \tau_{rs}^2).
                                                                    \tag{6}
\end{aligned}
$$
确实每层首项用有 $c r^{-2}$ 个位置，截断及对数余项至多 $C\sum p_i^2$，交互费用至多 $C\sum p_i p_jG_{ij}^2$，两者均至多 $C\lambda^2 M$。

固定 $r\ge s$。给定各报告后，$E_t H_{rs}(I)$ 至多
$$
        W=4\lambda^2\sum_{i\in I_r,j\in I_s} rsG_{ij}^2 F_i F_j .
$$
由 (2)、(3) 有
$$
         E_\mu W\le C\lambda^2 B_{rs},\qquad
         \operatorname{Var}_\mu W\le C\lambda^4 B_{rs}^2 r^2 .       \tag{7}
$$
说明第二界。对 (3) 取定一条边 $a,b$，其端点分别在半径 $u,v\in\{r,s\}$ 的层。先求另外两端的和，在 $a,b$ 两点留下权至多 $C B_{rs}^2 u^2 v^2$。再对 $a,b$ 求 $G_{ab}^2$ 的和，按 (2) 得至多 $C B_{rs}^2 uv\le C B_{rs}^2 r^2$，重合同界。

在 $W\le\tau_{rs}^2/2$ 时，(6) 的该项损失至多 $2 W/\tau_{rs}^2$。另一事件上只要求较粗层全空即可满足 (4)，故损失至多 $2\sum_{i\in I_r} t_i$，其 $\mu$ 下二阶范数至多 $C\lambda/r$。由 (7)，选 $\lambda$ 小使 $E_\mu W\le\tau_{rs}^2/4$，后一事件的概率平方根至多
$C\lambda^2 B_{rs} r/\tau_{rs}^2$。合计
$$
         - E_\mu\log P_t(H_{rs}(I)\le \tau_{rs}^2)
                        \le C(\lambda^2+\lambda^3)B_{rs}/\tau_{rs}^2 .
$$
因 $q-1-2\eta>0$，求和至多 $C\lambda^2 M$。取 $\lambda$ 再小即得 (1)。公开抽取共同窗口编号及反向检验与[单层熵下界](jet.md#一位读数的熵指数)相同。关键是用较粗层的空集费用抵消 (7) 的 $r$，从而不必假设各层资料条件独立。
