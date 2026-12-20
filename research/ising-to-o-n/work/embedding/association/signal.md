# 有序态的固定窗口响应检验

设 $\nu$ 是三维最近邻铁磁单位球面模型的平移遍历零场 Gibbs 态，$N\ge2$，磁化为 $m e_X$，$m>0$。固定任意一根横轴 $Y$。令 $Q_R=[-R,R]^3\cap\mathbb Z^3$，
$$
 d_R(k)=R^{-5}|Q_R\cap(Q_R+k)|,\qquad
 \mathcal L_R(F)=\sum_k d_R(k)\operatorname{Cov}_\nu(X_k,F).
$$
记 $a_L$ 为[纵向红外振幅](../../continuity/ergodic.md)，即
$\lim_R\mathcal L_R(X_0)=I a_L$，其中 $I>0$ 是单位盒上的牛顿积分。对局部严格正的权 $W$ 写
$$
 \mathcal D_R(W)=\sum_k d_R(k)\big(\nu^W X_k-m\big)
                =\mathcal L_R(W)/\nu W,\qquad \nu^W=W\nu/\nu W .
$$

**定理。** 若 $a_L>0$，则存在有限窗 $D$ 和有限重数 $n_i\ge1$，对每个固定 $0<\delta<1$ 都有常数 $c_\delta>0$，使得一切充分大的 $R$ 满足
$$
 \max_\epsilon\mathcal D_R(W_\epsilon)\ge c_\delta,\qquad
 \min_\epsilon\mathcal D_R(W_\epsilon)\le-c_\delta,\qquad
 W_\epsilon=\prod_{i\in D}\prod_{j=1}^{n_i}(1+\delta\epsilon_{ij}Y_i),
 \qquad \epsilon_{ij}\in\{-1,1\}.                                \tag{1}
$$
特别地，模板和重数可先固定，再把所有因子同时取到任意接近一。每种权都是单点对数凹权的乘积，符号表只有固定有限多种。允许最优符号表随 $R$ 改变，沿某一子列可同时固定上下两个符号表。

**证明。** 对局部量 $F$ 记 $\mathcal S_R(F)=R^{-5/2}\sum_{x\in Q_R}(F\circ\tau_x-\nu F)$。由平移不变性，
$$
 \mathcal L_R(F)=\nu(\mathcal S_R(X_0)\mathcal S_R(F)).
$$
按[单轴重构定理](projection.md#状态和长波)，可取固定窗内 $Y^2$ 的实多项式 $P$，使
$$
 \limsup_R\|\mathcal S_R(X_0)-\mathcal S_R(P)\|_2
                 <\tfrac14\sqrt{I a_L}.
$$
所以对所有充分大 $R$ 有 $\mathcal L_R(P)\ge I a_L/2$。取 $n_i$ 至少为 $P$ 中 $Y_i$ 的最高次数。用 $\mathbb E_\epsilon$ 表示对独立公平符号求平均。任一单项式有精确表示
$$
 \prod_i Y_i^{k_i}
 =\delta^{-\sum k_i}\mathbb E_\epsilon
   \left(W_\epsilon\prod_i\prod_{j\le k_i}\epsilon_{ij}\right)
                   \qquad(0\le k_i\le n_i).
$$
因此 $P=\mathbb E_\epsilon b_\epsilon W_\epsilon$，所有 $|b_\epsilon|\le B_\delta<\infty$。令 $p_\epsilon=2^{-\sum n_i}\nu W_\epsilon$，则 $\sum p_\epsilon=1$ 且
$$
 \sum p_\epsilon\mathcal D_R(W_\epsilon)=0,\qquad
 \sum p_\epsilon|\mathcal D_R(W_\epsilon)|\ge I a_L/(2B_\delta).
$$
正负两部分各有至少一半的下界，得到 (1)。若 $a_L=0$，由[块最大相关](../../continuity/maximal.md)和 Cauchy，对每个固定的局部有界正权都有 $\mathcal D_R(W)\to0$。故 (1) 实际给出等价刻画。

## 仅改变横向线性场

若只要求绝对值下界，可以将权进一步限制为普通的逐点非负横向场。更准确地，$a_L>0$ 时，对每个 $\eta>0$，存在同一个有限窗 $D$ 内的有限组场 $h\in(0,\eta)^D$，以及 $c_\eta>0$，使所有充分大的 $R$ 都有
$$
 \boxed{\quad
 \max_{h,\ i\in D}
  \left|\sum_k d_R(k)\operatorname{Cov}_{\nu^{\exp(h\cdot Y)}}(X_k,Y_i)\right|
                         \ge c_\eta .
 \quad}                                                             \tag{2}
$$
这里 $D$ 可取上文的固定窗，与 $\eta$ 无关。

为证此，令 $f_R(h)=\mathcal D_R(\exp(h\cdot Y))$。在任一紧实参数盒上，$f_R$ 各固定阶偏导关于 $R$ 一致有界。因为每个分子偏导都是 $\mathcal L_R$ 作用在固定窗内一致有界的读数上，块界给出所需常数，而分母有一致正下界。取足够小的固定 $u>0$，用
$$
  \prod_i\left(\frac{e^{uY_i}-1}u\right)^{k_i}
$$
一致逼近上节的单项式，再统一乘 $e^{u\sum_{i\in D}Y_i}$。这给出 $P$ 的一致逼近 $P_u$，是有限个 $e^{h\cdot Y}$ 的线性组合，所有场在 $(0,\eta)^D$。固定充分小的 $u$，由块界可保证 $\mathcal L_R(P_u)\ge I a_L/4$ 对一切充分大 $R$ 成立。因此有限组场上 $\max_h|f_R(h)|$ 一致离零。

由 $f_R(0)=0$ 及
$$
 f_R(h)=\int_0^1 \sum_{i\in D} h_i\,(\partial_i f_R)(q h)\,dq ,
 \qquad
 (\partial_i f_R)(h)=
 \sum_k d_R(k)\operatorname{Cov}_{\nu^{\exp(h\cdot Y)}}(X_k,Y_i),
$$
即可获得某个 $q\in(0,1)$ 的下界。由上段的统一二阶导数界，沿每段取足够密的有限中点网格，损失至多一半，故 (2) 只须有限组固定严格正场。

同理用 $(1-e^{-uY_i^2})/u$ 代替 $Y_i^2$，再乘 $e^{-u\sum_iY_i^2}$，得到另一种检验。式 (2) 中的倾斜可改为 $\exp(-\sum h_iY_i^2)$，协方差右端的 $Y_i$ 同时改为 $Y_i^2$。零振幅时这些固定模板的响应也都趋零，只需把改动后的协方差按原律中心化并用同一块界。

式 (2) 允许不追踪高次局部乘积，而只研究正横向场下的两个一次分量。取 $N\ge4$，由[球面协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)，式 (2) 左边有常数量级的上界，尚未将它改进到趋零。这里的横场作用在正磁化态的固定微观窗，不能直接把它等同于均匀改变远处的磁化方向。
