# 保留掩膜的原角报告与高斯双向模拟

沿用[真内盒和真号](inside.md)的三维自由 XY 全格距假设、$A,H,c_a$、高斯报告 $G$ 与相同分块。改为在 $H$ 上各点独立以概率
$$
                         1-\exp[-t/(2c_a)]
$$
保留完整真角，报告其位置 $M$ 和角度，记为 $Z$。以下为研究推导，待复核。

## 结论

存在 $\xi,\eta>0$ 使 $1\le t\le L^\xi$ 时，有两个不读取 $A$ 的随机核满足
$$
  \boxed{\begin{aligned}
   \|\mathcal L(A,M,G)-\mathcal L(A,M,\widehat G(Z,M))\|_{\rm TV}
                                                         &\le C L^{-\eta},\\
   \|\mathcal L(A,M,Z)-\mathcal L(A,M,\widehat Z(G,M))\|_{\rm TV}
                                                         &\le C L^{-\eta}.
          \end{aligned}}                                             \tag{1}
$$
高斯侧的掩膜独立同律，两个核都不改变这张表。因而误差是给定同一掩膜后，保留整个 $A$ 的联合总变差的均值。无需假设标准柱曲率一致有界。

## 一个保留独立计划的逆向引理

对原报告 $Y$ 取概率参考 $\nu$，其中包含一个公开计划 $M$，真律和参考下其边缘同为 $\pi$。给被预测量 $A$ 和目标报告 $C$，目标参考为 $\gamma$。写
$$
   D_A(Y)=D(P_{A,Y}\Vert P_A\otimes\nu),\qquad
   D_A(C)=D(P_{A,C}\Vert P_A\otimes\gamma).
$$
从 $Y$ 用随机核产生 $T$。假设
$$
 \begin{aligned}
     \mathcal L_\nu(M,T)&=\pi\otimes\gamma,\\
     \|P_{A,T}-P_{A,C}\|_{\rm TV}&\le\epsilon,\\
     D_A(Y)&\le D_A(C)+\epsilon,\qquad
     \|\log f_C\|_{L^2(P_{A,C})}\le B,\qquad
           f_C=dP_{A,C}/d(P_A\otimes\gamma).
 \end{aligned}                                                       \tag{2}
$$
第二式只比较没有保留计划的联合律。对任意 $K>0$，令
$$
              \delta=\epsilon+2K\epsilon+B^2/K+e^{-K}.
$$
则 $Y$ 与 $(M,C)$ 在保留共同计划和 $A$ 时可互相模拟到总变差误差 $\epsilon+\sqrt{\delta/2}$。这里目标侧的 $M$ 独立于 $A,C$。

确实，将 $\log f_C$ 截于 $[-K,K]$ 作为 $D_A(T)$ 的变分测试。测试在真实目标下积分至多损失 $B^2/K$，参考下的指数积分至多 $1+e^{-K}$。由此
$$
                0\le D_A(Y)-D_A(T)\le\delta .
$$
令 $R(dy\mid T)$ 为原参考的逆向条件核。相对熵链式公式给
$$
             D(P_{A,Y,T}\Vert P_{A,T} R(dy\mid T))
                                 =D_A(Y)-D_A(T).
$$
在右边的恢复律里，按 $R$ 生成的 $M$ 独立于 $A,T$，因为 (2) 首式恰好成立。由 Pinsker 及 (2) 第二式，$P_{A,Y,T}$ 到 $P_{A,C} R(dy\mid C)$ 的距离至多为声称的误差。保留 $A,M,T$ 给向前的模拟。给定独立 $M$ 和报告 $C$，用 $R(dy\mid C,M)$ 生成同计划下的 $Y$ 给反向的模拟。这个论证还给 $I(A:Y\mid T)\le\delta$。

## 取总次数和角向量和

给 $Z$ 的保留表补相应的 Poisson 次数，每点均值 $\lambda=t/(2c_a)$。首枚留真角，其余枚用独立 Haar 角补充。令 $Y$ 为这个报告，参考 $\nu$ 用同样次数和全部独立 Haar 角。完整次数表也可当作计划。令 $C$ 为 $G$ 的全部正交块平均坐标，$\gamma$ 为相应维数的标准高斯。

由[真内角下的多份替换 (1)](../entropy/known.md)并用其[真角约定](../entropy/raw.md#在全外部同时恢复真实读取)，$D_A(Y)$ 与 $D_A(G)$ 之差是幂次小量。其单位 $X_L$ 与 $c_a$ 可比，取该文剂量 $tX_L/c_a$ 即可。由[高斯压缩 (2)](inside.md#结论)及[对数似然矩 (1)](convex.md#任意固定阶)，(2) 后两项熵与矩的要求已满足，$B\le C_1(1+t)^{1+p}$，$2\Delta<p<3/2$。

对每个块 $g$ 记格点数为 $n_g$，次数总和为 $k_g$，$\Lambda_g=\lambda n_g$。取
$$
       T_g^0=\sqrt{2/k_g}\sum_{j=1}^{k_g} e(\theta_{g,j}),
           \qquad e(\theta)=(\cos\theta,\sin\theta),
$$
无报告时置零。先只比较 $P_{A,T^0}$ 和 $P_{A,C}$，不留下各次精确位置。这两者总变差为 $O(L^{-c})$，某个 $c>0$。说明如下。

按[单点刷新](../entropy/raw.md#先在未改动的先验上读取条件密度)，先给定输入样本 $s$，各读数改按此点邻居给出的 von Mises 条件密度 $p_i$ 独立生成。无重复且无相邻读数时它与原报告保留 $A$ 的联合分布严格相同，其余情形只付概率 $O(L^3\lambda^2)$。略去各自位置后，给定 $s$ 和 $k_g$，块内每枚独立服从 $\bar p_g=n_g^{-1}\sum_{i\in g}p_i$。写 $\bar p_g=1+2m_g\cdot e+v_g$。由[无柱曲率的局部估计 (2)](../entropy/joint.md#以有限荷和局部余项替代强一臂)，$l=L^{19/20}$，可取 $1/2<b<\Delta$，有
$$
        \mathbb E |m_g|^4+\mathbb E\|v_g\|_\infty^2\le C l^{-4b}.
$$
用[块内角和及正态近似](../entropy/angle.md#从原角到块内角和)将 $\bar p_g$ 换成与 $\exp(2m_g\cdot e)$ 成正比的密度，全表 Hellinger 距离平方按输入平均为 $O(\lambda L^3 l^{-4b})$。

将各块向量和的律依次改成均值 $\sqrt{2k_g}\,m_g$、$\sqrt{2\Lambda_g}\,m_g$、$\sqrt{2\Lambda_g}\,\bar s_g$ 的标准方差高斯。依[圆周和的局部极限 (3)](../entropy/angle.md#圆周和的正态近似)，总代价上界为常数乘
$$
  \sum_g \left[\frac{\log(2+\Lambda_g)}{\sqrt{\Lambda_g}}
          +\sqrt{\Lambda_g}\,l^{-3b}+l^{-2b}+l^{-b}+\sqrt{\lambda}\right].
$$
这里用了 $\mathbb E|\sqrt{k_g}-\sqrt{\Lambda_g}|\le1$，以及给定另一奇偶类后的独立性所给 $\mathbb E|m_g-\bar s_g|^2\le C/n_g$。各块低次数的概率比上式小。最终高斯正是 $C$，因为 $2\lambda=t/c_a$。块数 $O(L^{3/20})$ 且 $\Lambda_g=t L^{2\Delta-3/20+o(1)}$，在 $1\le t\le L^\xi$、$\xi$ 足够小时全部费用严格节省正幂。

## 每一份计划下都严格校准纯参考

尚需 (2) 的首式。条件于每点的次数表，若有 $k_g<L^{4/5}$，直接输出一份独立标准高斯向量。此情形在真实律中的概率为伸缩指数小量。对其余次数表，令 $E$ 是所有 $|T_g^0|\le L^{1/8}$ 的事件。由上一步的未保留位置比较，
$$
  \Pr(E^c)\le C L^{-c}+L^{-1/4}\mathbb E|C|^2
                      \le C L^{-c}+C'(1+t)L^{3/20-1/4}.
$$
末步用磁协方差行和 $O(c_a)$。真实律中只要求对计划平均后稀少。

在纯参考下，设 $h_k$ 是 $k$ 枚独立 Haar 角产生的单块 $T_g^0$ 密度，$\varphi$ 是标准二维高斯密度。当 $k\ge L^{4/5}$ 且 $|u|\le L^{1/8}$ 时，
$$
        \frac{h_k(u)}{\varphi(u)}
                  \le 1+C k^{-1/2}+C |u|^2/k .                       \tag{3}
$$
确实用 $m=u/\sqrt{2k}$ 作指数倾斜，记倾斜后的密度为 $h_{k,m}$。有
$$
       \frac{h_k(u)}{\varphi(u)}
          =2\pi\,h_{k,m}(u)
           \exp\!\big(k\log I_0(\sqrt{2/k}\,|u|)-|u|^2/2\big).
$$
由级数 $I_0(v)\le e^{v^2/4}$，指数因子至多为一。由上述[局部极限的 Fourier 证明](../entropy/angle.md#圆周和的正态近似)，减均值并按协方差白化以后的密度上确界至多为 $(2\pi)^{-1}+C/\sqrt k$，协方差为 $I+O(|m|^2)$。故得 (3)。

设 $\sigma$ 为当前次数表下 $T^0$ 的纯参考律限制在 $E$ 内。将 (3) 相乘，得 $\sigma\le(1+C L^{-1/5})\gamma$。令 $w=(1+C L^{-1/5})^{-1}$，在 $E$ 上以概率 $w$ 输出原向量。其余情况从
$$
              \frac{\gamma-w\sigma}{1-w\sigma(\mathbb R^{2\#\{g\}})}
$$
独立生成向量。记最后输出为 $T$。在每张次数表的纯参考下，$T$ 严格服从 $\gamma$。真实律中 $\Pr(T\ne T^0)=O(L^{-c'})$。故 (2) 的前两项满足，允许缩小幂次。

取 $K=L^\rho$，$\rho>0$ 小于上述所有误差所省的幂，再取 $\xi>0$ 使 $2(1+p)\xi<\rho$。由逆向引理得到 $Y$ 与附独立次数表的 $C$ 的同计划双向模拟。再由[高斯块平均](inside.md#信息压缩)按参考补回正交补，即可保留 $A$ 还原 $G$。两端将完整次数按保留掩膜的条件律补出或只取非空指标，得 (1)。

因此每张掩膜上对内盒记录的任意有界决策可使用同一模拟。误差按掩膜平均，不能据此把稀疏率推到任意高剂量，也尚未控制在外壳两侧同时保留全部真角的模拟。
