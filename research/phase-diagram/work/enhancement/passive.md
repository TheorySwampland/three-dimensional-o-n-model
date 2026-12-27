# 四分量中只用另一张平面的减键控制上尾

研究推导，待复核。在三维最近邻 $N=4$ 取 $\beta\in\mathcal D_4$。写 $P=(X,Y)$，$Q=(Z,W)$，用
$$
   \sum_{ij}\big[\beta P_i\cdot P_j+(\beta-q)Q_i\cdot Q_j\big]+u\sum_i X_i^2 .
$$
记 $m(u,q)$ 为沿 $X$ 的体压强关于齐次场在零点的右导数。则对 $0<q\le \min(1,\beta/2)$，有
$$
       \boxed{\quad m(u,q)\ge (u/C)^{A_q}
        \quad (0<u\le 1),\qquad
         A_q=\exp\big(C q^{-1}\log(e/q)\big).\quad}                  \tag{1}
$$
$C$ 只读 $\beta$。因此固定任意弱的另一平面减键后，易轴磁化随单点势的下界是幂次。$q$ 可以和 $u$ 同时变化。只靠沿三根横轴的[响应比较](../anisotropy/pin.md#三种扰动的传递)把减键退回单点势，在 $q$ 固定时不能得到 (1)。本页不判定 $u=0$ 的平面是否有序。

## 不动活动平面的上尾比较

沿用[带辅助权的半径律](../disorder/sprinkle.md#辅助的径向权)，$a_i=|P_i|^2$，$\lambda_{s,q,v}$ 按原图的无场半径平方律 $\lambda_{s,q}$ 另乘 $\exp(v\sum_i\phi(a_i))$ 并归一，$\phi(r)=-(1-\log r)^3$。此小节允许有限有界度无孤立点图和非齐次键，两平面普通键都在固定正紧区间。读数 $g$ 是抽表之后活动平面另加 $zX_i^2+h_i X_i$ 的 $X_o$ 均值，$z,h_i\ge0$ 一致有界。$g$ 不随 $s,q,v$ 显式改变。

设 $H_{ij}=\langle Q_i\cdot Q_j\rangle_a$，尖括号只指给定表后的无场另一平面。记 $b_i=1-a_i$。对任一条边有
$$
         \partial_{b_i} H_{ij}\ge H_{ij}/(2b_i)\ge c b_j.
$$
第一步来自前因子和给定表的圆周 Ginibre，第二步删到单边，用单位圆周单边均值在有界参数内至少为其强度的固定正倍。因此 $-H_{ij}+c b_i b_j$ 随整张 $a$ 递增。对任意递增测试 $f$，由格条件，
$$
  \operatorname{Cov}_\lambda(f,-H_{ij})
       \ge c\operatorname{Cov}_\lambda(f,-b_i b_j)
       \ge c'\operatorname{Cov}_\lambda(f,a_i).                        \tag{2}
$$
末步先给定 $a_i$，剩余条件协方差非负。设 $w(r)=\lambda(b_j\mid a_i=r)$，则 $w$ 非增且一致离零，后者因单坐标条件律与带 $v$ 的先验密度一致可比。故 $-(1-r)w(r)-c_0 r$ 在 $c_0>0$ 足够小时非降，得到 (2)。

对上面的指定 $g$，所引[辅助权估计 (5) 之前的逐点式](../disorder/sprinkle.md#辅助的径向权)给
$$
  \operatorname{Cov}_\lambda(g,\phi(a_i))
    \le C\operatorname{Cov}_\lambda(g,a_i)
                 +C\sum_{e\ni i}\operatorname{Cov}_\lambda(g,-H_e).
$$
由 (2) 及 $\partial_q\lambda(g)=\sum_e\operatorname{Cov}_\lambda(g,-H_e)$，得到 $\partial_v\lambda(g)\le C\partial_q\lambda(g)$。特别对 $0\le v\le c\delta$，
$$
              \lambda_{s,q,v}(g)\le \lambda_{s,q+\delta}(g).
$$
因此[原条件上尾 (1)](../disorder/sprinkle.md#结论)的前提中可去掉 $s\mapsto s+\delta$。确实，该证明只在将 $\lambda_{s,q,v}(g)$ 统一压到 $R^{-1}$ 时用到原来的双参数增量，条件大事件以后的改动总量仍沿 $v$ 计算。取 $m$ 为 $g$ 去掉 $\sqrt{a_o}$ 的单位角读数。给定任意固定 $B\ge1$，由[原上尾常数的计算](../anisotropy/scale.md#上尾参数的依赖)，取 $K_\delta=C_B\delta^{-1}\log(e/\delta)$，则
$$
 \boxed{\quad\lambda_{s,q+\delta}(g)\le R^{-1},\quad
    \log R\ge\exp K_\delta
    \quad\Longrightarrow\quad
 \lambda_{s,q}\{m\ge R^{-\exp(-K_\delta)}\}\le R^{-B}.\quad}          \tag{3}
$$
比较段的另一块键强仍须有统一正下界。

## 把上尾预算和易轴参数分开

取偶周期 $\Lambda$，记 $M_\Lambda(s,q,h)=\lambda_{s,q}(g)$，此处 $z=s,h_i=h$。取固定 $0<u\le1$，$0<q\le\min(1,\beta/2)$。原模型已有序时由两个参数的单调性直接得 (1)，故可设 $m_*(\beta)=0$。由[正磁化下的一臂](../anisotropy/even.md#正磁化下的偶读数与四分量一臂)及[小场上界的证明](../anisotropy/scale.md#保留小磁化的场上界)，
$$
   \limsup_{\Lambda} M_\Lambda(u/4,q,h)
      \le C\big[m(u,q)+ h^{1/80000}+u^{-1}h^{1/4}\big].               \tag{4}
$$
具体在 $[u/4,3u/4]$ 平均单点势，一臂中的磁化直接由 $m(u,q)$ 控制，普通边开率的增量积分不超过 $C h$，一臂半径取 $\lceil h^{-1/4}\rceil$。这里不需要原先为去掉另一平面减键而用的无序矩形，故没有 $q\lesssim u$ 的要求。

取 $\rho=1/400000$，$B=4/\rho$，$K=K_q$ 为 (3) 的常数。增大其中的常数，令
$$
     L=e^{3K}\log(e/u),\qquad l=e^{-L},\qquad p=l^{1/3},\qquad
                          \kappa=\rho e^{-K}.
$$
若 $m(u,q)\le l$，由 (4) 和单调性，对 $u/8\le s\le u/4$，充分大周期上有 $M_\Lambda(s,q,2l+p)\le l^\rho$。故取 $R=l^{-\rho}$，由 (3) 得
$$
       \lambda_{s,0}\{m(a;s,2l+p)\ge l^\kappa\}\le l^4 .
$$
[标记揭示 (11) 与场积分](../disorder/four.md#在场的小区间上去掉少数大值)于是给
$$
    c l^{3/2}\le U_\Lambda(s)
       :=\int_l^{2l}M_\Lambda(s,0,h)\,dh
       \le C l^{5/3}+C l^4+C l^\kappa(U_\Lambda+\partial_s U_\Lambda).
$$
左端只用了最初的各向同性磁化率发散点。吸收后沿 $[u/8,u/4]$ 积分，因 $U_\Lambda\le l$ 必有 $c u e^{\kappa L}\le C(1+L)$。这与 $\kappa L=\rho e^{2K}\log(e/u)$ 矛盾。改大 (1) 的常数即可。
