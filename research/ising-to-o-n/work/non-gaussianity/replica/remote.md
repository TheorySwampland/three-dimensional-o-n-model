# 同一张条件角图中多数内窗看不见全部远层旧势

**研究推导，待复核。** 采用[跨尺度普通响应](harmonic.md)的三维最近邻球面模型，固定有限整数 $N\ge3$，取偶周期磁化率端点 $\beta_*$ 的平移不变选态。先取热力学极限。记 $R=2^n,\ s_i=2^i$，$a_s=X_s/s^3$，$B_s=\max_{l\le s}(l/s)^\rho b_l$，$m(s)=s^3 B_s$，$3/2<\rho<3$。平面振幅 $a_x=|z_x|^2$ 按原图抽取，或在[稀少筛选以后的共同末图](../slow/visit.md#结论)抽取。所有新桥都在这**同一份**条件 XY 图上开出。下文除最后一节的引用外不假设 W。

## 结论

每档一枚固定非负窗 $F_i$，支在 $Q_{Cs_i}(b)$，高度至多 $C/(s_i^3\sqrt{a_{s_i}})$。给定
$$
     \mathcal A_j=\{y:c s_j\le |y-b|_\infty\le C s_j\},\qquad
     V_i=\sum_{j\ge i+H}^{n}\frac{C_*}{m(s_j)}\mathbf1_{\mathcal A_j}.
$$
常数 $C_*,c>0$ 固定，$H$ 稍后取充分大。记 $\mu^a$ 为实际时间平面桥，令
$$
            S_i(a)=\int(1-e^{-T(V_i)})\,d\mu^a_{F_i,F_i}.
$$
对任意 $\eta,\delta,M>0$，可取充分大固定 $H$，使
$$
             \boxed{\quad
                \Pr\{\#\{i:S_i(a)>\eta\}>\delta n\}
                                         \lesssim_M R^{-M}.
                 \quad}                                              \tag{1}
$$
每项同时上控用逐点任意 $0\le V_i'\le V_i$ 时的损失。这里把全部外层放在一起做估计，不需要一条桥上多次到访来自不同的跳。旧路径和切口可以有任意预定的固定幂筛选费用，调整 $M$ 即可。还可以预定多项式多个中心和窗列表，允许在最后选择。

证明有两个方向。在一份给定振幅的 XY 图中，用许多响应很小的窗对把大损失转为许多条**同图**新桥的共同事件。回到原图，给每条被势检测到的桥在任意一处远标记上切开，所有标记都取同一个正号。一个加权反端源会同时支付全部普通腿，无需枚举每条标记与哪一条腿相连。

## 给定角图上的同窗配对

在一张确定的有限零场 XY 图上，给 $k$ 枚非负窗 $f_i$，$G_{ij}=\langle z_{f_i}\bar z_{f_j}\rangle$，
$$
       G_{ii}=1,\qquad
         \sup_i\sum_{j\ne i}\sqrt{G_{ij}}\le\epsilon_0 .
$$
设 $0\le h_i(\gamma)\le1$ 为单条路径权，$\int h_i\,d\mu_{f_i,f_i}\ge\eta_0>0$。若 $\epsilon_0$ 按 $\eta_0$ 充分小，则有 $J\subset[1,k]$，$|J|\ge c_{\eta_0}k$，使
$$
               \int\prod_{j\in J}h_j(\gamma_j)
                      \ d\Pi_{(f_j,f_j):j\in J}
                             \ge e^{-C_{\eta_0} k}.                 \tag{2}
$$
这里 $\Pi$ 的配对逐条指定，同图扣量，只用一次真空配分。

记 $Z_I=\langle\prod_{i\in I}|z_{f_i}|^2\rangle$，
$$
      G_{ij}^I= Z_I^{-1}
              \left\langle z_{f_i}\bar z_{f_j}
                               \prod_{l\in I}|z_{f_l}|^2\right\rangle,
                        \qquad i,j\notin I .
$$
由[普通对的背景递推 (2)](../slow/tower.md#各中心的辅助偶极)，
$$
         |G_{ii}^I-1|\lesssim\epsilon_0^2,\qquad
         \sup_i\sum_{j\ne i,\ j\notin I}\sqrt{G_{ij}^I}
                                                 \lesssim\epsilon_0
                    \quad(i\notin I).
$$
确实起始矩阵取 $\sqrt{G_{ij}}$ 且对角置零，所有允许经过 $I$ 的步列以每个中间点乘二求和，行和至多 $\epsilon_0/(1-2\epsilon_0)$。四标签三角式对角的平方根误差至多这些行和的平方乘固定常数。因而 $Z_I/Z_{I-i}=1+O(\epsilon_0^2)$。

在 $\prod_{i=1}^k z_{f_i}\bar z_{f_i}$ 的正表中按全体配对和路径归一，记 $I=[1,k]$。指定第 $i$ 枚正腿与第 $j$ 枚负腿相连，先读这条桥，余下标号的期望至多为在原半径图上的相应期望。这是条件 XY 图的 Ginibre，缩小半径同时缩小显式振幅和各角耦合。故 $i\ne j$ 的该配对概率至多
$$
             G_{ij}\, G^{I-\{i,j\}}_{ji}\, Z_{I-\{i,j\}}/Z_I .
$$
对 $j\ne i$ 求和至多 $C\epsilon_0^2$。若与同号编号 $i$ 的负腿相连，再以概率 $h_i$ 留下，所损失的概率至多 $(1-\eta_0)Z_{I-i}/Z_I$。因此每个编号成功的概率至少为 $\eta_0/2$。用独立均匀数实施这些保留，至少 $\eta_0 k/4$ 个成功的事件有固定正概率。枚举至多 $2^k$ 个子集，得到一个给定的 $J$ 全部成功的概率 $\ge e^{-C_{\eta_0} k}$。先读它们的桥，再按 Ginibre 用 $Z_{I-J}$ 上控余矩，且 $Z_I/Z_{I-J}\ge 2^{-k}$，便得 (2)。不曾将同图桥换成独立桥。

## 给全部远标记同一朝向

对指标子集 $J$，$m=|J|$，令
$$
          B_J(a)=\int\prod_{i\in J}(1-e^{-T(\gamma_i;V_i)})
                                     \ d\Pi^a_{(F_i,F_i):i\in J}.
$$
这里每档仍是原始 $F_i$。在未筛选的原图振幅律下，对任意固定 $0<\theta<1/2$ 有
$$
                   \mathbb E B_J(a)
                          \le (C_\theta C_* 2^{-2\theta H})^m .
                                                                    \tag{3}
$$
把每个损失换成 $T(\gamma_i;V_i)$ 上界。对每条桥各切一次，指定同一点的两个新标签均为正号。由[实际时间的一访 (5)](../traceaxis/active.md#普通链的绝对时间)，回到原图后的上界为
$$
      2^{-m}\sum_{(y_i)}\prod_{i\in J}V_i(y_i)\,
                \left\langle\prod_{i\in J}
                            z_{y_i}^2\bar z_{F_i}^{\,2}\right\rangle .
                                                                    \tag{4}
$$
每条的两份终端腿都为负。切开的指定配对只占整份正表的一部分，允许所有 $y_i$ 重合。先在给定 $a$ 的 XY 图计算再积分，标签矩正是原图矩。

令 $F=\sum_{i\in J}2^{-\theta i} F_i$。在固定负源 $\bar z_F$ 下，从总荷平衡及[逐组 Rayleigh (2)](../slow/moment.md#用同一反源盖住全部反端)得
$$
 \begin{aligned}
  2^{-m}\prod_{i\in J}2^{-2\theta i}
             \left\langle\prod_i z_{y_i}^2\bar z_{F_i}^2\right\rangle
       &\le \left\langle e^{\bar z_F}\prod_i z_{y_i}^2\right\rangle
                       \le 2^{-m}\prod_i H_{y_i}(F,F),\\
       H_y(P,Q)&=\langle z_y^2\bar z_P\bar z_Q\rangle .
 \end{aligned}                                                       \tag{5}
$$
所需的加权单点界为
$$
                   H_y(F,F)\lesssim_\theta
                             B_{s_j}\,2^{-2\theta j},
                               \qquad y\in\mathcal A_j .            \tag{6}
$$
为证，先取 $i\le l$。若 $s_l\le c' s_j$，$c'$ 充分小，则两枚普通端都在远离 $y$ 的一侧。隔开两组的中间坐标面上用反射 Cauchy，双荷付 $C B_{s_j}$，普通端镜像间每个二点至多 $C a_{s_j}$ 乘相应的窗质量。因此
$$
           H_y(F_i,F_l)\lesssim
                    B_{s_j}\frac{a_{s_j}}{\sqrt{a_{s_i}a_{s_l}}}
                 \lesssim B_{s_j}\,2^{-(j-i)/2-(j-l)/2}.
$$
若 $s_l>c' s_j$，则 $F_l$ 在 $y$ 的固定倍数 $s_l$ 盒内。[非纪录尺度的单腿 (4)](collar.md#不在内尺度要求纪录)给
$$
       H_y(F_i,F_l)
          \lesssim\sqrt{a_{s_l}}\sum_p F_i(p)
                        B_{\min(s_l,1\vee|p-y|_\infty)}
          \lesssim B_{s_j}\sqrt{a_{s_l}/a_{s_i}} .
$$
末步在 $s_i\le c' s_j$ 时用距离，其余用 $B_d\le(s_i/d)^\rho B_{s_i}$ 于 $d\le s_i$、$B$ 不增及 $\rho<3$。上式也至多为 $C B_{s_j}2^{-(l-i)/2}$。两种估计各乘 $2^{-\theta(i+l)}$，作几何求和得到 (6)。现在把 (5)–(6) 代入 (4)，每个 $y_i$ 的求和费用至多
$$
        C_\theta C_*\sum_{j\ge i+H}
            \frac{s_j^3B_{s_j}}{m(s_j)}\,2^{-2\theta(j-i)}
               \lesssim_\theta C_*2^{-2\theta H},
$$
得到 (3)。这里没有按远层数付损失。

## 在条件角图中选取稀疏的窗

先在原图振幅律工作。用[额外平面点 (1)](harmonic.md#结论)，以任意固定负幂的例外删去至多 $\delta n/2$ 个指标。若剩余指标中尚有至少 $\delta n/2$ 个 $S_i>\eta$，它们的普通自配在 $[\eta,C_0]$ 内。将窗除以各自自配的平方根，再按充分大的固定间隔选 $k\ge c_{\delta,\eta,M} n$ 个，使得 (2) 适用，$\eta_0=\eta/C_0$。所需间隔与 $H$ 无关。于是有某个 $|J|\ge c' n$，补回各窗定标后仍有 $B_J(a)\ge e^{-C'n}$。取 (3) 用 Markov，对所有 $J$ 求和至多付 $2^{n+1}$。先固定上述常数，再取 $H$ 大到足够支付所有费用，得到 (1)。转到末图只需[被动平面的分布支配](../slow/visit.md#结论)，可预先在本页增大 $M$。

## 带势的局部试验

另取 W，在[末图多数壳的局部试验 (2)–(3)](../slow/visit.md#结论)所用的正比例尺度上，沿用该处的窗及事件 $\mathcal E_i$。该处要求的纪录和几何均保留。若有一张有限的小胞表，先对各平移同时要求 (1)。于是对任意给定 $\delta,M>0$，除去概率 $O_M(R^{-M})$ 及至多 $\delta n$ 个指标，可取该处的局部窗，使
$$
            \int \mathbf1_{\mathcal E_i} e^{-T(V_i')}\,
                                d\mu^a_{F_i,F_i}\gtrsim1
                                 \qquad (0\le V_i'\le V_i).
$$
取 (1) 的 $\eta$ 为原下界的一半即可。对原先只抽路径而未抽 $a$ 的余图 $q$，也可保留这项下界。按条件期望，除去概率 $O_M(R^{-M})$ 的原路径，抽取 $a$ 后的总坏指标数期望至多 $2\delta n$。故至多 $4\delta n$ 个指标的条件坏概率超过一半。其余在 $a$ 上积分，用[共同染色](../traceaxis/color.md#一份公共的底层测度)，所得正是 $q$ 上同一条新桥的带势质量。若每处在固定有限张窗表中选择，再取最大者只损失该表的大小。

此处的旧势是**新桥**承担的。得到的是同一份已选真实余图上的局部试验，尚未证明原外臂在时间切口以前保留同样的试验概率。
