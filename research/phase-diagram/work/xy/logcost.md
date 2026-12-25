# 任意两点的条件对数距离只有对数阶

研究推导，待复核。沿用[随机角时间](quenched.md)的记号。将一条边和两条三步绕路合在一起，得到只依赖这七条时间的非负函数。它给出任意多边改动时对数距离差的上界，且相对于任意一荷源，其期望变化可以用普通温度导数支付。这里保留了比[逐对概率估计 (2)](quenched.md#结论)小得多的对数幂次。

## 结论

取三维最近邻有限自由立方盒 $V$，边长至少一条边，所有普通强度在 $[j_-,j_+]$ 中，$j_->0$。取 $p=x-y$，记普通 XY 点积为 $G(p)$，角时间下的条件点积为 $G_u(p)$。$P,Q$ 为[半径的真空及源律](cable.md)，$q_e=J_e\partial_{J_e}\log G(p)$。则
$$
 \boxed{\quad
      D(P\Vert Q)+D(Q\Vert P)
           \le C \sum_e q_e,\qquad
       0\le\mathbb E_P[-\log G_u(p)]+\log G(p)
           \le C \sum_e q_e .
     \quad}                                                         \tag{1}
$$
前式为完整半径路径上的双向相对熵。这里只用每边有两条互不共边并且不经过本边的有界长度绕路，常数允许依赖长度及每条边被用作绕路的次数上界。一般图上这样的反向相对熵可以无穷大，例如只有一条边时 $-\log G_u=\tau/2$。

取齐次强度 $\beta>\beta_\chi$，在全格自由真空中抽时间表，然后取给定时间表下的自由核，则
$$
          \boxed{\quad
            \mathbb E_{P_\beta}[-\log G^\tau_{Q_{AR}}(x,y)]
                      \le C_\beta\log(2R) \qquad(x,y\in Q_R) .
            \quad}                                                  \tag{2}
$$
这里 $A$ 是固定大常数。因而取 $R=|x-y|_\infty$ 时，全格条件图的几何平均至少为 $(2+R)^{-C_\beta}$。若 $\beta_\chi<\beta\le\beta_c$，几何平均同时有[严格的上幂次](endpoint.md#结论)。这里常数 $C_\beta$ 未限制为小于三。

## 逐边灵敏度的一份共同上界

固定一条边 $e=ij$。取两个含它的不同单位方格，用另三步绕过本边，路记为 $a_e,b_e$。所用七条边组成 $D_e$。写 $\pi_a=\prod_{f\in a_e}u_f$，$\pi_b$ 同理。置
$$
                 K_e(u)=\log\frac{3}{u_e+\pi_a+\pi_b},\qquad
                 K(u)=\sum_e K_e(u).
$$
各 $K_e$ 非负并逐坐标不增。对任意 $v\ge u$ 有
$$
         0\le\log G_v(p)-\log G_u(p)\le C[K(u)-K(v)] .              \tag{3}
$$
第一条由[条件导数 (2)](cable.md#结论)。证明第二条，只需在任意 $u$ 上证
$$
             \partial_{u_e}\log G_u(p)
                   \le C/(u_e+\pi_a+\pi_b).
$$
若 $u_e\ge1/2$ 或 $u_e\ge\max(\pi_a,\pi_b)$，用同一条件导数的上界一即可。余下时删去 $e$，用 $c'$ 记删边图的整数荷矩，$\xi=i-j$，$r=c'(\xi)\ge\max(\pi_a,\pi_b)$。对任意整数 $n$，
$$
                    c'(p+n\xi)\le c'(p)(1+n^2/r).
$$
这正是[越过小盒的两腿配对](quenched.md#越过一个小盒时的对数费用)，只在 $i,j$ 放外腿即可。于是
$$
 \begin{aligned}
     \partial_{u_e}\log G_u(p)
          &\le\frac{\sum_{n\ne0} n^2 u_e^{n^2-1} c'(p+n\xi)}
                          {\sum_n u_e^{n^2} c'(p+n\xi)}\\
          &\le \frac C r ,
 \end{aligned}
$$
分母只取 $n=0$，导数中舍去真空的非负项。由此得到 (3)，因为 $-\partial_{u_e}K$ 还包含本边在其它绕路中出现时的非负贡献。

对角时间的真空律，$P K_e\le C$ 一致。确实
$$
            K_e\le \log3+
               \tfrac12\min\left(\tau_e,
                   \sum_{f\in a_e}\tau_f,\sum_{f\in b_e}\tau_f\right).
$$
三组边不交，给定其它边后每组和仍有 $C s^{-1/2}$ 的尾，由[条件尾 (3)](quenched.md#先验条件尾与增大图)。因而最小值有 $C s^{-3/2}$ 的可积尾。这个估计没有固定本边的两个端点必须远离源的条件。

## 在原图中支付绕路的费用

固定任意边集 $D$，取依赖其时间的非负可积函数 $H$。由[部分记录](cable.md#任意未读部分与正向相对熵)，给定这些时间时外部仍用原来的普通键。因此在 $D$ 的边缘上，
$$
            \frac{dQ_D}{dP_D}\ge G_{\rm del\,D}(p)/G(p).
$$
确实将已知的各 $u_e$ 都降到零，只会减小该表上的条件荷矩。这一步不用对 $H$ 的尾作加权估计。尤其有
$$
          P H-Q H\le [1-G_{\rm del\,D}(p)/G(p)]\,P H .
$$
对 $D=D_e$ 应用[固定组的降耦合](../../../ising-to-o-n/work/xy-threshold/dormant/sprinkle.md#一次随机删块的确定下界)，
$$
          1-G_{\rm del\,D}(p)/G(p)
                     \le e^{2j_+|D|}\sum_{f\in D} q_f .
$$
这是将组内强度乘 $t\in[0,1]$，用 $Z(t)^2 G'(t)$ 的非负系数和 $Z(1)/Z(0)\le e^{j_+|D|}$。取 $H=K_e$，求和得到
$$
                0\le P K-Q K\le C\sum_f q_f.
$$
用有序半径耦合或只用随机序，代入 (3) 即得
$$
         D(P\Vert Q)+D(Q\Vert P)=Q\log G_u(p)-P\log G_u(p)
                         \le C\sum_f q_f .
$$
此处两对数可积可先用任一固定路的逐步点积下界。每一步在全图中的点积至少为 $u_e,\pi_a,\pi_b$ 三者的最大值，因此负对数至多为 $K_e$。用 $dQ/dP=G_u(p)/G(p)\le1/G(p)$ 即可。这就证明了 (1)。

## 温度积分与全格

先取有限盒 $V=Q_{AR}$，$x,y\in Q_R$。在 $\beta_\chi\le s\le\beta$ 上，普通自由二点至少 $c R^{-2}$，如[有限盒下界 (5)](quenched.md#任意抽中的边)。由[先验单调似然比 (2)](clockpower.md#角时间的单边先验)和真空时间的格条件，$\mathbb E_{P_s}[-\log G_u(p)]$ 关于 $s$ 不增。采用 (1) 后有
$$
 \begin{aligned}
      \log(\beta/\beta_\chi)\,\mathbb E_{P_\beta}[-\log G_u(p)]
           &\le \int_{\beta_\chi}^\beta
                  \left[-\log G_s(p)+C\partial_{\log s}\log G_s(p)\right]
                                                 \frac{ds}{s}\\
           &\le [\log(\beta/\beta_\chi)+C]\,[2\log R+C'] .
 \end{aligned}
$$
最后将真空的取样图放大到全格，$u$ 随机增大，所以左边的期望只会下降，证得 (2)。对上界方向可用 Jensen 和 $\mathbb E_{P_\beta}G^\tau(x,y)\le G_\beta(x-y)$。

## 在每条边保留一段普通强度

固定 $\lambda>0$，仅在各边抽取参数 $s>0$ 的角时间，然后每边保留普通键强 $\lambda$。条件图的边因子是 $e^{\lambda\cos v}W_\tau(v)$。时间律用此图的零场配分乘各个 $\rho_s$ 归一，亦即把原来 $\lambda+s$ 的键先分成两条平行边，只给第二条插电缆。记两律为 $P^\lambda,Q^\lambda$，条件核为 $G^\lambda_u$。若 $\lambda$ 在正紧区间，$0<s\le s_+$，则
$$
         D(P^\lambda\Vert Q^\lambda)+D(Q^\lambda\Vert P^\lambda)
                       \le C s\sum_e q_e ,                          \tag{4}
$$
其中 $q_e$ 用合并以后的普通键强 $\lambda+s$。常数不依赖 $s$ 的下界，此式对任意图成立。

确实删去任一条热核边后仍有 $r\ge I_1(\lambda)/I_0(\lambda)$。所以 (3) 可直接取 $K_e=1-u_e$，常数只用 $\lambda$ 的下界。改用[混合条件导数](cable.md#任意未读部分与正向相对熵)保证单调性和格条件。在原图中删掉本边热核等于将其强度由 $\lambda+s$ 降为 $\lambda$，此次费用为
$1-G_{\rm del}(p)/G(p)\le C s q_e$，仍用固定一条边的非负系数证明。故 (4) 成立。若另保留的普通强度已经超过 $\beta_\chi$，条件图即有相应的普通二点下界；(1)–(2) 的内容在于完全不给普通强度的情形。
