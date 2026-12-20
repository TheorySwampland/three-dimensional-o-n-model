# 只改一条边上的中间记录

[正臂的位移界](gap.md)从延长柱的相对熵出发，对偶数位移 $2h$ 可在每步扣去中心代价后留下 $R_h-V_0$。这里改用原柱中的局部变分。**位移只有一格时也能在单臂上留下该位置的完整单层差额 $V_i-V_0$**。不必给出[同一个中层](echo.md)或[一个整数标签](anchor.md)。

## 一　令一条边上的中间记录具有指定的边缘

取[层边缘变分](action.md#记号)的柱，保持原来的两个端权、横截面和长度 $2L$。沿正臂从中心向外按 $0,\ldots,L$ 编号真实层 $X_i$，记
$$
 \begin{gathered}
   p_i=\operatorname{Law}(X_i),\qquad
   V_i=V_T(p_i),\qquad s_i=S_T(p_{i-1},p_i),\\
   a_i=(V_{i-1}+V_i)/2+s_i,\qquad
       R_i=i^{-1}\sum_{\ell=1}^i a_\ell,\qquad H_i=R_i-V_0 .
 \end{gathered}
$$
本页 $a_i$ 是一步代价。取[有向正分解](directed.md#一半步及其两种自耦合)
$$
       T(x,y)=\int A(x,z)B(y,z)d\tau(z),\qquad
       K_{x,y}(dz)=A(x,z)B(y,z)d\tau(z)/T(x,y).
$$
$C_A,C_B$ 是该文 (1) 的半步代价。先取紧空间上严格正连续核，也允许该文的高斯情形。按 $K_{X_{i-1},X_i}$ 抽出的记录记为 $Z_i$，边缘为 $\rho_i$。

对任意中间边缘 $\zeta$，在不改动第 $i$ 条边的两端联合律 $\Gamma_i=\operatorname{Law}(X_{i-1},X_i)$ 下，定义使中间记录改为 $\zeta$ 的最小代价
$$
   D_i(\zeta)=\inf_{\Gamma_i Q=\zeta}
      \int D(Q_{x,y}\Vert K_{x,y})d\Gamma_i(x,y).
$$
$Q$ 是任意概率核，约束只规定其平均。设 $i<j\le L$，则
$$
 \boxed{\begin{aligned}
   D_i(\rho_j),\ D_j(\rho_i)
       &\ \ge\ \sum_{\ell=i+1}^{j-1}a_\ell+
                C_T(p_i,p_{j-1})-(j-i)V_0,\\
   C_T(p,q)&=\tfrac12[V_T(p)+V_T(q)]+S_T(p,q).
 \end{aligned}}                                                      \tag{1}
$$
特别 $D_i(\rho_{i+1})$ 和 $D_{i+1}(\rho_i)$ 各至少为 $V_i-V_0$。一般地 (1) 的右侧至少为 $(j-i)H_i$，因为 $V_\ell\ge R_\ell$ 且 $R_\ell$ 不减。这里 $D_i$ 比 $D(\zeta\Vert\rho_i)$ 多一道保留原两端联合律的要求，后者不能直接作同样的下界。

**证明。** 对每个 $Q$，三元组 $(X_{i-1},Z,X_i)$ 的新律相对于原律的熵恰为上述平均条件熵。新旧实层两端边缘相同，原律密度为两个半步核乘以实层上的两个单侧因子，故此熵是两段自由能之差。把新律在给定 $Z$ 后的两端改为条件独立，只减去条件互信息。再对两段分别按固定边缘取最优耦合，给出
$$
              D_i(\zeta)\ge C_A(p_{i-1},\zeta)+C_B(p_i,\zeta)-a_i .
                                                                    \tag{2}
$$
原律的这两段是最优的，合计代价恰为 $a_i$。上述推导可只看条件熵有限的试验，若对 $\zeta$ 无这种试验，则下界自动成立。

在原柱中删去 $p_{i-1}$ 与 $\rho_j$ 之间的所有中间位置，直接用一个 $A$ 半步接上，中心处增加 $j-i$ 个 $p_0$ 的整步停留。得到的路程不变，给定实层后仍可按原正分解补中间记录。由[原柱的最优性](action.md#二固定边缘后的精确极小)，
$$
 C_A(p_{i-1},\rho_j)+(j-i)V_0
       \ge \sum_{\ell=i}^{j-1}a_\ell+C_A(p_{j-1},\rho_j).
                                                                    \tag{3}
$$
代入 (2) 并取 $\zeta=\rho_j$。右侧留下
$C_A(p_{j-1},\rho_j)+C_B(p_i,\rho_j)$，它至少为 $C_T(p_{j-1},p_i)$，因为固定实层边缘后仍可对中间边缘取极小。$C_T$ 对称，得到 (1) 的第一个下界。

反向用一个 $B$ 半步从 $\rho_i$ 接到 $p_j$，同样在中心增加 $j-i$ 个整步停留，得到
$$
 C_B(p_j,\rho_i)+(j-i)V_0
       \ge C_B(p_i,\rho_i)+\sum_{\ell=i+1}^{j}a_\ell .
$$
代回第 $j$ 条边的 (2) 即得第二个下界。这里没有假设 $A=B$，只要求两个位置使用相同朝向的分解。

## 二　高斯记录的平方输运

取真实球面层间核，$N\ge2,\ \beta>0$。在横截面自旋的环境欧氏空间取任意可逆实矩阵 $C$，置
$$
   M_\ell=\sqrt\beta(C X_{\ell-1}+C^{-\mathsf T}X_\ell),\qquad
   \omega_{\ell,v}=\operatorname{Law}(M_\ell+\sqrt v\,G)
$$
其中 $G$ 为独立标准高斯。则对任意 $0\le v<1$，
$$
 \boxed{\begin{aligned}
  \frac{W_2^2(\omega_{i,v},\omega_{j,v})}{2(1-v)}
     &\ge \sum_{\ell=i+1}^{j-1}a_\ell+C_T(p_i,p_{j-1})-(j-i)V_0\\
     &\ge (j-i)H_i ,
                     \qquad 1\le i<j\le L .
 \end{aligned}}                                                      \tag{4}
$$
特别地，
$$
         W_2^2(\omega_{i,v},\omega_{i+1,v})
                                 \ge 2(1-v)(V_i-V_0) .               \tag{5}
$$

按[高斯分解](latent.md#二高斯分解和平方输运)，给定实层两端的记录核正是均值 $M_\ell$、方差一的高斯。取 $\omega_{i,v},\omega_{j,v}$ 的任意耦合 $(W,W')$。按第 $i$ 条边给定 $W$ 后的原条件律补入两端，它们的联合律就是 $\Gamma_i$。给定两端后，原记录核可以按 $W$ 的条件律对高斯 $\mathcal N(W,(1-v)I)$ 混合得到；将其换成按 $W'$ 的条件律混合 $\mathcal N(W',(1-v)I)$ 的新核，平均后正好是 $\omega_{j,1}=\rho_j$。故相对熵的共同凸性给出
$$
                 D_i(\rho_j)\le \mathbb E|W-W'|^2/[2(1-v)] .
$$
合并 (1) 即得。任意耦合只须补第一份的两端，未固定两组实层中可能重复出现的层。

若取 $C=I_d,\ v=0$，令 $\mu_{a:b}$ 为实层 $a$ 至 $b$ 的路径律，则对 $1\le a\le b,\ b+k\le L,\ k\ge1$ 有
$$
      W_2^2(\mu_{a-1:b},\mu_{a-1+k:b+k})
                  \ge \frac{k}{2\beta}\sum_{i=a}^b H_i .             \tag{6}
$$
在整段耦合上逐对使用 (4)，每一层的平方位移在相邻和中至多付四倍，再取下确界。$k=1$ 时每个 $H_i$ 均可换成 $V_i-V_0$。

在[频带截断](band.md#一结论)的固定中心异常假设下，$H_i\ge c\log i$ 对全部充分大的 $i$ 同时成立。(5) 因而给出**每个位置**、单臂、无条件的一格对数下界，(6) 在 $a\ge c_1L$、$b-a\ge c_2L$ 时给出 $c' k L\log L$。实际下界还保留 $H_i$ 本身，不需要把它降到对数阶。这里没有用端部量的上界，也没有例外位置。

## 三　只改实层

保持第 $i-1,i+1$ 层的联合律，改动中间第 $i$ 层的条件律，使其边缘变为 $p_j$，$i<j\le L$。对原条件律的平均相对熵至少为
$$
 \begin{aligned}
 C_T(p_{i-1},p_j)+C_T(p_j,p_{i+1})-a_i-a_{i+1}
    &\ge \sum_{\ell=i+2}^j a_\ell+C_T(p_j,p_{i+1})-(j-i)V_0\\
    &\ge (j-i)H_{i+1}.
 \end{aligned}                                                       \tag{7}
$$
第一行由实层版本的 (2) 和从 $p_{i-1}$ 直达 $p_j$ 的删层比较，最后用 $V_\ell\ge R_\ell$。$j=i+1$ 时下界可用 $V_{i+1}-V_0$。

对实际三维最近邻球面模型，若 $\beta\le0.2529 N$，令
$$
   \Lambda_\ell=\operatorname{Law}(X_{\ell-1}+X_{\ell+1}),
   \qquad \chi=\sup_{h}\|\operatorname{Cov}_{\gamma_h}(X)\|_{\rm op},
$$
其中 $\gamma_h$ 为带全套水平键及任意外场 $h$ 的一张真实层的 Gibbs 律。由[横层混合](../center-plane/layer.md)，$\chi$ 有与截面积无关的上界。对 $j<L$，
$$
   \boxed{\quad
   \frac{\chi\beta^2}2 W_2^2(\Lambda_i,\Lambda_j)
       \ge \sum_{\ell=i+2}^j a_\ell+C_T(p_j,p_{i+1})-(j-i)V_0 .
   \quad}                                                            \tag{8}
$$
事实上取两份和的任意耦合 $(u,u')$，把 $\gamma_{\beta u}$ 换成给定 $u$ 后用 $u'$ 混合的 $\gamma_{\beta u'}$；新边缘正是 $p_j$。由单层对数配分的二阶导数为协方差，
$D(\gamma_{\beta u'}\Vert\gamma_{\beta u})\le\chi\beta^2|u-u'|^2/2$。与 (7) 合用即得。

## 四　尚缺的一步

在[共用的层距](alternate.md#三一个对所有分解都适用的判据)上，原来相邻层的配平差之和至多为 $o(H_i)$。由[单层噪声比较](gaussian.md#结论)，同一张层与其相邻位置各自加方差 $1/\beta$ 的独立高斯后，平方输运也至多为 $o(H_i)$。而 (5) 要求每一对相邻层按任意给定的 $C$ 组合后，即使保留方差 $v<1$ 的噪声，其一格平方输运仍至少为 $2(1-v)H_i$。尚未证明两种现象不能在真实最近邻柱中同时出现。
