# 宏观旋转导数与随机核的二次配对

取[分离预测](../plane-stiffness.md#有限盒的预测)中的 $H_S=\nu(F\mid s_S)$，$F=Z_R(u)$。可以允许取任意与记录区相隔的固定光滑流窗及磁窗的线性组合。置
$$
 H_R=\mathbb E_{\rm cut}H_S,\qquad G_R=\lambda_t H_R,\qquad
 B_g=R^{-1/2}\sum_i g(i/R)\partial_{\theta_i},\qquad
 \Gamma_R(g)=R^{-1/2}\sum_i g(i/R) v_i\partial_i G_R ,
$$
其中 $g$ 光滑紧支。$B_g$ 是对真实自旋角作有号旋转，$\Gamma_R(g)$ 用的是给定象限角后的无符号导数及速度。取[两色核](../macro-potential.md)的任意有限组 $C_R^a(f,b)$，$f,b$ 均为实光滑紧支测试。用 $\Psi_R$ 表示它们的任一固定多项式。

**结论。** 有
$$
   \boxed{\qquad
     \mu[\Gamma_R(g)\Psi_R]-\nu[(B_g H_R)\Psi_R]\longrightarrow0 .
         \qquad}                                                   \tag{1}
$$
而 $B_g H_R$ 的任意固定阶范数都一致有界。更一般地，对任意固定个宏观旋转及 $p<\infty$，
$$
              \sup_{R,S}\|B_{g_1}\cdots B_{g_n} H_S\|_p<\infty .      \tag{2}
$$
所以 (1) 的右侧可以使用对平滑真实角变换具有统一正则性的测试。这里不需要对 $\Gamma_R(g)$ 本身假定这样的正则性。

## 一、真实旋转

由[局部 Ward 等式](diffusion.md#二全部起点的梯度)，任意光滑局部 $U$ 满足
$$
      B_g\nu(U\mid s_S)=
        \nu(B_g U\mid s_S)-
            \operatorname{Cov}(U,J^\nabla_R(g)\mid s_S).            \tag{3}
$$
具体地，先将记录点转动，同时对一切未记录点按同样的全格速度作紧支变量代换。条件密度比的对数导数为 $-J_R^\nabla(g)$ 减去该量的条件均值，即得 (3)。也可与任意记录点上的光滑测试作分部积分。即使未观察集无限，也只用有限组自旋的局部改动。

流的各阶范数一致有界，见[角流界](../decouple.md#联合极限与散度)。再对此流作一次真实旋转，边差的两个因子各为 $O(R^{-3/2})$，故总和一致有界。更高导数也如此。磁窗本身有一致的次高斯界，再转动一次给每项 $O(R^{-3})$，总和有界。对 (3) 迭代，展开得条件矩的有限个乘积，使用 Hölder 和条件收缩即得 (2)。

## 二、去掉敏感度权的一个较弱估计

在 $\Psi_R$ 中，将每个 $C_R^1(f,b)$ 换成
$$
  Q_R(f,b)=d_0^{-1}R^{-3}\sum_i f(i/R)x_iN_i^2 U_i(b),
               \qquad d_0=\mu(x_0N_0^2)/\mu x_0>0 .
$$
第二色交换两轴。以 $\widetilde\Psi_R$ 表示替换结果。由[标记势的敏感度 (1)–(2)](../sensitivity.md)，替换在任意有限阶范数中的误差趋零。对任意固定盒 $D$ 和 $q<\infty$，存在 $\delta_q>0$ 满足
$$
       R^{-3}\sum_{k\in RD}\mu|\partial_k\widetilde\Psi_R|^q
                              \le C_q R^{-\delta_q}.                \tag{4}
$$
这是不带权的弱估计，没有保留原来带权导数的 $R^{-2}$ 尺度。

先证单个 $Q_R$ 有
$$
               \sup_k\|\partial_k Q_R\|_q\le C_q\log^C(2R).
                                                                    \tag{5}
$$
按[短程扣除](potential.md)，
$$
    Q_R=d_0^{-1}R^{-5}\sum_{ij} f_i N_i^2 b_j
                         (K^1_{ij}-a_i a_j C^\sigma_{ij}).
$$
对 $N_i^2$ 的单点导数由局部得分一致有界。对 $C^\sigma_{ij}$ 求导时在协方差中加一个局部得分成为三阶累积量，得
$$
    \|\partial_k C^\sigma_{ij}\|_q+
                   \|C^\sigma_{ij}\|_q\le C_q e^{-c_q|i-j|^{1/4}} .
$$
确实在 $i,j,k$ 三点中有一点与另两点都相隔至少直径的一半，把三阶累积量按这点与另外两槽的中心化乘积展开，即可用[符号条件尾](field.md#正钉扎的代价)。因此短程项的导数范数为 $O_q(R^{-2})$。$N_i^2$ 的导数乘在 $K^1$ 上时直接用 $C_R^1(|f|,|b|)$ 的各阶矩即可。

剩下只需控制 $K^1$ 在一个振幅 $a_k$ 的导数。固定其余振幅，记 $r=a_k$。对有限符号图，先删除接触 $k$ 的相互作用并将配分归一为一。记改回 $r$ 后的配分比为 $Z(r)$。则 $Z(r)K^1_{ij}(r)$ 由[条件标号配对](../road.md#一全格参数与能量)展开为 $r$ 的非负系数级数，在 $r=2$ 处至多 $4e^{2(6\beta+1)}$。事实上只计两个标号接通，放开限制后即为改动后配分比乘两个端点振幅及符号二点。$Z$ 与 $Z^{-1}$ 在 $[0,1]$ 有统一上界，且 $|\partial_r\log Z|\le6\beta+1$。这些界先在有限自由正场中成立。传到零场也可保留级数表示，说明如下。

只保留有限条完成路径时，每条路径的剩余配分均是有限组振幅改动的配分比，在原角律的几乎每个环境中用正符号边界的局部重加权定义。固定 $r$ 及其余环境，每条有限完成路径的级数系数非负，且任意有限部分在 $r=2$ 处仍有上述界，由有限正符号盒取极限即可。这里使用[逐路径积分 (7)](transport.md#一带终点标签的-ising-符号)，先把各积分变量写为原振幅的比例。展开 $k$ 点接触作用为绝对收敛级数，系数是删去接触项并改变路径其它振幅后的有限组符号矩乘配分比，逐项可传。终点走到钉扎边界的路径不在所留的有限部分中。对完成路径求和即得所称全格版本。归一化的删点分母在这一单坐标改变时固定，原来几乎处处的路径版本由[零场无损失](potential.md#五零场的实际标记路)给出。

因此
$$
       L(r)=R^{-5}\sum_{ij}|f_i b_j| Z(r)K^1_{ij}(r)
$$
系数非负且 $L(2)\le C R$。置 $n=\lceil C_1\log(2R)\rceil$，充分大。次数超过 $n$ 的部分及一阶导数在 $[0,1]$ 上均为 $O(R^{-2})$。低次部分导数至多 $n L(1)$，而在 $1-1/n\le r\le1$ 上 $L(1)\le C L(r)+O(R^{-2})$。给定其它角后，本区间的概率至少 $c/\sqrt n$，由均匀有下界的单点密度。$L(a_k)$ 的全部有限阶矩由随机核的相应矩控制，故 $\|L(1)\|_q\le C_q n^{1/(2q)}$。用 $|\partial_k a_k|\le1$ 及配分比分母界即得 (5)。

取 $T_k=a_kN_k$。由[小磁化概率](../road.md#二小磁化集)，$\mu T_k^{-d}<\infty$ 对某个 $d>0$ 成立。由敏感度估计，在 $R^{-3}\sum_{k\in RD}\mu$ 下，
$$
 \Pr\{|\partial_k Q_R|>R^{-1/2}\}
       \le \Pr\{T_k<R^{-1}\}
                  +\Pr\{R^2 T_k|\partial_k Q_R|> R^{1/2}\}
       \le C R^{-d'}
$$
对某个 $d'>0$ 成立（测度未必归一）。再用 (5) 的较高阶矩与 Cauchy，即得单因子的 (4)。对固定有限乘积用 Hölder 及不求导因子的矩界，证明 (4)。

## 三、两次分部积分

固定紧支 $g$，$g_i=g(i/R)$。分别对 $G_R\widetilde\Psi_R$ 和 $H_R\widetilde\Psi_R$ 用局部旋转，后者用
$\partial_{\theta_i}\widetilde\Psi_R=\sigma_i\tau_i\partial_i\widetilde\Psi_R$。相减后精确得到
$$
 \begin{aligned}
 &\mu[\Gamma_R(g)\widetilde\Psi_R]
       -\nu[(B_g H_R)\widetilde\Psi_R]\\
 &\quad=-\mu[\widetilde\Psi_R\operatorname{Cov}_{\lambda_t}
                                      (H_R,J_R^\nabla(g))]\\
 &\qquad+R^{-1/2}\sum_i g_i\,
        \mu[(\partial_i\widetilde\Psi_R)
                    \operatorname{Cov}_{\lambda_t}(H_R,\sigma_i\tau_i)] .
 \end{aligned}                                                      \tag{6}
$$
这里只需对有限个角度逐点分部积分。在开角区间导数由上述计算给出，折叠后各象限的端点值相同。原自旋的有限组局部旋转可直接对绝对连续的单角版本作分部积分，不需要对未改动坐标的导数作和。

由[截面预测的符号尾 (8)](../plane-stiffness.md#有限盒的预测)，
$$
       \sum_i\|\operatorname{Cov}_{\lambda_t}(H_R,C_i)\|_2^2
                           \le C R^{-2}\log^C(2R)
$$
对一致有界且支在 $i$ 附近固定距离内的局部 $C_i$ 成立。流的边系数平方和有界，故 (6) 右侧首项趋零。末项按 (4) 取 $q=2$ 及 Cauchy，至多为
$C R^{-1/2} R^{(3-\delta_2)/2}R^{-1}\log^C(2R)=o(1)$。最后 $\Gamma_R(g)$ 有一致的任意 $1<p<2$ 阶界，见[宏观角导数](average.md)，$B_gH_R$ 有 (2)。故可用 $\Psi_R$ 换回 $\widetilde\Psi_R$，证明 (1)。
