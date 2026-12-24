# 有序点也适用的整盒同点耦合

三维单位球面最近邻铁磁，$N\ge3$，$\beta$ 在任一正紧区间 $J$。$\nu_\beta$ 表示沿固定 $X$ 轴撤场的零场纯态，$m_\beta=\nu_\beta X_0$。本页为研究推导，待复核。用[磁化幂界 (1)](probe.md#结论)的场指数 $\gamma=\gamma_N$，并置

$$
      \theta=\frac{\gamma}{1+\gamma},\qquad
      \kappa=\frac25\theta^2,\qquad
      \zeta=\frac{6\gamma}{5+6\gamma}.
$$

## 结论

在偶边长 $L$ 的立方盒 $Q$，以 $\mu_L$ 为零场周期律，$V=L^3$。对任意自旋律 $\lambda$ 置

$$
      \delta=L^{-1}+V^{-1}D(\lambda\Vert\mu_L),\qquad
      \epsilon=\left(m_\beta-V^{-1}\lambda\sum_{i\in Q} X_i\right)_+ .
$$

整盒有耦合满足

$$
      \boxed{\quad
          \inf_{\lambda,\nu_\beta|_Q\text{ 的耦合}}
          V^{-1}\sum_i\Pr(s_i\ne s'_i)
                           \le C(\delta^\theta+\epsilon)^{2\theta/5}.
                 \quad}                                              \tag{1}
$$

自旋相等指整根实向量完全相等。这里只用一次纵向磁化的期望亏损，无需控制每个点的方向。在 $m_\beta=0$ 时可直接用[原单元的整盒耦合](../../../ising-to-o-n/work/uniform-phase-diagram/center/hamming.md)，无需 $\epsilon$，且有较大的指数。

有两个推论。

* 对任意 $\beta,\beta'\in J$，两份同轴零场定向态有平移不变耦合满足
  $$
                 \Pr(s_0\ne s'_0)\le C|\beta-\beta'|^{2\theta\zeta/5}. \tag{2}
  $$
* 对任意 $\beta\in J$ 及 $k$ 点集 $B\subset Q_R=[-R,R]^3$，
  $$
       \mathbb E_{\nu_\beta}
           \|\nu_\beta(s_B\in\cdot\mid s_{Q_{4R}^c})
                       -\nu_\beta(s_B\in\cdot)\|_{\rm TV}
                                \le C k R^{-\kappa}.                 \tag{3}
  $$
  这是纯态自身的平均外部影响。对任意确定的异常边界，没有从 (3) 得到固定中心上界。

## 先加场再补纵向符号

只需 $\delta,\epsilon$ 足够小。取 $h=\delta^{1/(1+\gamma)}$，$d=\delta^\theta+\epsilon$，令 $\mu_L^h$ 为正场周期律。周期压强相对体压强误差 $O(1/L)$，对 $J$ 的逆温和有界场一致。由 (1) 所引幂界积分，

$$
      m_\beta h\le p(\beta,h)-p(\beta,0)
                              \le m_\beta h+C h^{1+\gamma}.
$$

故 $V^{-1}D(\lambda\Vert\mu_L^h)\le C h d$，并由周期压强在 $0,h,2h$ 的割线有 $|M_{\beta,L}(h)-m_\beta|\le C\delta^\theta$。记 $z$ 为 $X$ 轴外全部投影，$r_i=|X_i|$。由[隐一符号的二次输运](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#结论)，可耦合 $\lambda,\mu_L^h$ 的投影使

$$
           V^{-1}\sum_i\mathbb E|z_i-z'_i|^2\le C d,\qquad
           V^{-1}\sum_i\mathbb E|r_i-r'_i|\le C d^{2/5}.             \tag{4}
$$

第二步按[原单元 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/center/hamming.md#一沿被略去的轴加场)在 $r'_i=d^{1/5}$ 截断，使用 $r'_i$ 在零点的有界密度。

记 $\eta_z$ 为 $\lambda$ 的条件纵向符号律，零幅处取任一确定符号。$\sigma_{r'}^h$ 为 $\mu_L^h$ 的条件符号 Ising。相对熵链式法则和 (4) 给

$$
          V^{-1}\mathbb E D(\eta_z\Vert \sigma_{r'}^h)\le C d^{2/5}.
$$

这里先比较到同一 $r$ 的带场 Ising，改变半径所需的对数密度比逐表至多为 $C\sum_i|r_i-r'_i|$，零幅及边界零测集由有限相对熵排除。

关键在正磁化时只取单侧代价。在符号空间记 $S'(a)=\sum_i r'_i a_i$，令

$$
         c(a,b)=\sum_i r'_i(a_i-b_i)_+ .
$$

最小期望代价等于 $\sup_F[\eta_z F-\sigma_{r'}^h F]$，其中 $F(a)-F(b)\le c(a,b)$。确实普通双测试对偶中 $f(a)+g(b)\le c(a,b)$，令 $F(a)=\inf_b(c(a,b)-g(b))$，则 $f\le F\le-g$，且 $F$ 满足所需限制，由三角不等式即得。这样的 $F$ 与 $S'-F$ 都递增。

以 $\sigma$ 简记 $\sigma_{r'}^h$。将它分别按 $uF,uS'$ 指数倾斜，$u\ge0$。后一律仍为铁磁 Ising 且有 FKG，前一律相对它的密度递减。因此前一律下 $F$ 的均值不超过后一律下的值。再用 $S'-F$ 递增，有

$$
             \log\sigma e^{t(F-\sigma F)}
                              \le \log\sigma e^{t(S'-\sigma S')},\qquad t\ge0.
$$

这是将上一比较从 $u=0$ 积到 $t$。用熵不等式及条件最优耦合，对右端取半径平均并用 Jensen。设 $a,b$ 是相应的两份符号，$h\le t\le1/2$，则

$$
 \begin{aligned}
      V^{-1}\mathbb E c(a,b)
        &\le C d^{2/5}/t+
               [p_L(\beta,h+t)-p_L(\beta,h)-t M_{\beta,L}(h)]/t\\
        &\le C[d^{2/5}/t+t^\gamma+\delta^\theta].
 \end{aligned}
$$

后一行使用 $L^{-1}/t\le\delta/h$。条件运输问题是有限线性规划，可取固定列举下首个最优基解使耦合可测。取 $t=d^{2/[5(1+\gamma)]}$ 得 $C d^{2\theta/5}$。而

$$
       \sum_i r'_i|a_i-b_i|=2c(a,b)-S'(a)+S'(b).
$$

后两项的均值除以 $V$ 至多 $C(\epsilon+\delta^\theta+d^{2/5})$，只需要原来的单侧亏损。由 (4)，恢复真实半径及横向投影，得到平均弦长至多 $C d^{2\theta/5}$。

最后按[独立集热浴](../../../ising-to-o-n/work/uniform-phase-diagram/center/hamming.md#三使整根自旋相等)将任一固定着色下的每个独立集依次更新一次。两份样本各用自身条件律。每步由条件链式相对熵及 Pinsker 多付 $C\sqrt{h d}$ 的平均不等概率，由正场单点 Gibbs 核对邻点的 Lipschitz 性多付平均弦长乘固定常数。故最终不等点比例期望仍至多 $C d^{2\theta/5}$。把 $\lambda$ 换成 $\nu_\beta|_Q$，它的 $\epsilon=0$，相对零场周期律的相对熵至多 $CL^2$，同一 $h$ 下比较到 $\mu_L^h$ 只需原来的费用。经 $\mu_L^h$ 粘合即得 (1)。

## 两个推论

取 $\lambda=\nu_{\beta'}|_Q$。按边界代价及平移不变 Gibbs 态的能量识别，

$$
 \frac{D(\lambda\Vert\mu_L)}V
      \le p(\beta,0)-p(\beta',0)
              -(\beta-\beta')\partial_\beta p(\beta',0)+C/L
      \le C\big(|\beta-\beta'|^{6/5}+1/L\big).
$$

第一步先比较到 $\beta'$ 的周期律，再用周期密度比，跨缝边的期望只影响边界阶。最后一步用[能量的温度界 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)。另由[磁化比较](probe.md#结论)，$\epsilon\le C|\beta-\beta'|^\zeta$。将盒耦合按两份真实条件律各自延到全格，在盒内的原点选择上作平移平均。取子列弱极限得到平移不变耦合。不等事件是开集，概率在极限不增。因 $(6/5)\theta\ge\zeta$，(1) 给 (2)。

对 (3)，在 $Q$ 取 $\lambda$ 为 $\nu_\beta$ 给定盒外自旋的盒内律。$\delta\le C/L$ 逐外界成立。由条件 Jensen 及[纵横支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)和[横向核上界](../../../ising-to-o-n/work/uniform-phase-diagram/arm/transverse.md#避免预先指定相关长度)，在定向态中

$$
      \mathbb E\epsilon\le
        \sqrt{\operatorname{Var}_{\nu_\beta}
                    (V^{-1}\textstyle\sum_{i\in Q} X_i)}
                   \le C L^{-1/2}.
$$

于是 (1) 右侧的外界平均至多 $C L^{-\kappa}$。取 $Q$ 边长 $4R$ 且以原点为中心，取 $B$ 在盒中央的 $cR^3$ 个平移位置，使各平移均落在盒内。对给定盒外后的总变差，按这些位置求和再平均，至多为 $C k R^{-\kappa}$，因为每点至多被计 $k$ 次。将这些位置逐个移回原点，用平移不变性及缩小所给外部信息时的条件 Jensen 即得 (3)。
