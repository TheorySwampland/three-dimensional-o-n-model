# 用任意弱二端网络代替树边

**研究推导，待复核。** 在[不限制分支数的比较](branch.md)中，允许把任意多条边各用一块有限铁磁球面图代替。该图称为二端网络，它只在两个端点接到原树，内部点没有纵场和测试权，不同网络的内部点不相交。内部拓扑和边强均可任意。固定端点单位方向后积分内部，所得角核除以同向值，记为 $P(c)$，$c$ 是两端点积。假设每块满足
$$
                       \tau=P'(1)\le1/16 .                          \tag{1}
$$
则[方差比较 (1)](branch.md#用纵向响应分摊任意多个分支)仍然成立，常数只依赖 $N$。原树未替换的边照用 $0\le J\le2(N-1)/5$。若只知道每块单独取零场时两端点积期望至多 $1/[16(N+1)]$，也足以保证 (1)。

## 角核及其导数

由[两源角因子](heat.md#一条边的消息)，$P$ 为 $\prod(1-p_j+p_j c)$ 的极限，每个 $0\le p_j\le1/2$，$\sum p_j$ 趋于 $\tau$。于是 $P(c)e^{-\tau c}$ 递增。因此网络的两端点积均值至少为直接边 $\tau$ 的点积均值 $\tau f_N(\tau^2)$。后者关于 $\tau$ 严格递增，$\tau=1/16$ 时由[单点递推](rank.md#一点的两种横向读数)严格大于 $1/[16(N+1)]$，这给出期望判据。

对 $j=0,1,2$，只要 $P^{(j)}(1)>0$，记 $P_j=P^{(j)}/P^{(j)}(1)$。取乘积的导数，相当于删去 $j$ 枚因子再作凸混合，故
$$
   1-2\tau\le P_j\le1,\qquad
          0\le P_j'\le\tau,\qquad 0\le P_j''\le\tau^2 .             \tag{2}
$$
若 $\tau=0$ 则边可断开，$P''(1)=0$ 时该边传出的二阶角系数为零。

用 $m=N-1,\ q_x=1-x^2$，令
$$
       \mathcal A_d F(x,y)=
       E_{\xi\in S^{d-1}} F(xy+\sqrt{q_x q_y}\,\xi_1).
$$
球面第一坐标的分部积分
$E_d[\xi_1 G(\xi_1)]= E_{d+2}[G'(\xi_1)]/d$
给
$$
     \partial_x\mathcal A_d F=y\mathcal A_d F'
                          -(xq_y/d)\mathcal A_{d+2}F'' .
$$
故 $d\ge2$ 时 $\big|\partial_x\log\mathcal A_d P_j\big|\le 2\tau$。

## 传递公式

以下沿用[纵向分摊](branch.md)的 $w_i,l_i,a_i,f_i,C_i,U_i,S_i,M_i,D_i$ 和边下标 $e$。每个子节点的角配分仍有两源角因子，因为包括各网络在内的下方子图还是有限铁磁球面图。令
$\nu_m(dy)\propto q_y^{(m-2)/2}dy$ 为均匀球面的纵坐标概率，$\rho_i\propto w_i\nu_m$ 也归一化，$K=\log\mathcal A_m P$，$\mu_x\propto e^K\rho_i$。有
$$
 \begin{aligned}
      w_e&=\int \mathcal A_m P\, w_i\,d\nu_m,\\
      l_e&= E_{\mu_x}\!\left[
          \frac{q_y\mathcal A_{m+2}P'}{m\,\mathcal A_m P} l_i
                                \right],\\
      f_e&=E_{\mu_x}\!\left[
        f_i+\frac{q_y\mathcal A_{m+2}P}{m\,\mathcal A_m P} C_i\right],\\
      U_e&=\frac1{m(m+2)}
                  \int q_y^2\,\mathcal A_{m+4}P''\,U_i\,d\nu_m .
 \end{aligned}                                                       \tag{3}
$$
第二式把纵轴转动后对 $w_i$ 求导，再对第一坐标分部积分。后两式给定两个纵坐标，把父点横向方向取为第一轴。横向单位向量二次矩的垂直对角元是 $\mathcal A_{m+2}P/m$。第一对角元减此值，连续两次分部积分给 $q_x q_y \mathcal A_{m+4}P''/[m(m+2)]$。再乘上子点横向长度平方 $q_y$，并对父点的 $C_e$ 系数除去 $q_x$ 即得。由 (3)，$U_e$ 仍是增四维后的角配分传递，角核换成 $P_2$，允许乘与方向无关的常数。

## 各项的一致界

置 $u=1-2\tau\ge7/8$。由 (2)、(3)，
$$
        l_e(x)\ge \frac{\tau u^2}m E_{\rho_i}[q_y l_i].
$$
对 $\rho_i$ 分部积分，$E_{\rho_i}[q_y l_i]=m E_{\rho_i}y$。用 $l_i\ge a_i$ 与纯纵场 $\min(a_i,1)$ 作比较，故
$$
                a_e\ge \frac{\tau u^2}{N+1}\min(a_i,1).
                                                                    \tag{4}
$$
对 (3) 第三式首项求导，$\operatorname{Var}_{\mu_x}K_x\le4\tau^2$，而
$\operatorname{Var}_{\mu_x} f_i\le u^{-1}\operatorname{Var}_{\rho_i} f_i$。只须给 $\rho_i$ 用[一维方差界](tree.md#一维条件律)，不要求新角核对 $y$ 的对数凹性。得到
$$
      |\partial_x E_{\mu_x} f_i|^2/l_e(x)
                       \le (4\tau/u^3)\,S_i^2,\qquad 4\tau/u^3<1.
$$

对 $U_e$ 用增维传递和 (2)，
$$
         M_e\le 2\tau,\qquad
         M_e\le\frac{\tau M_i}{u(m+4)} .
$$
与 (4) 合用，[小场归纳 (8)](branch.md#一枚二次读数的角配分)中的系数在此类边上可取
$\sqrt{\tau(N+1)}/[u^2(m+4)]<1$。因此可同原边共用一个常数。最后，(3) 第三式次项的导数至多
$C_N\tau\min(1,\sqrt{a_i})D_i$。具体地，若 $a_i>1/4$，分子、分母的核对数导数均至多 $2\tau$，且 $\mu_x$ 之间的密度比至多 $u^{-2}$。若 $a_i\le1/4$，在积分比中分别减去 $U_i(0)$ 及 $w_i(0)$ 所贡献的常数积分。因为分子中的 $q_y\nu_m$ 正比于 $\nu_{m+2}$，减去的两个积分均与父点方向无关，余项按[小纵场的抵消](branch.md#小纵场时的抵消)估计即可。

因此每条边都满足 $S_e\le\theta S_i+C_N D_i$，取两类边较大的收缩系数仍有 $\theta<1$。迹的方差分拆在网络边只须用 $\operatorname{Var}_{\mu_x} f_i\le u^{-1}\operatorname{Var}_{\rho_i} f_i$ 和 $E_{\rho_i} q_y l_i\le m$。给定纵坐标的子点横向方向相对均匀分布的密度至少为 $u$，足以给无迹项的下界。遂由[汇合和总方差](branch.md#汇合与总方差)得证。

这使有圈部分可以很大，但仍要求不同受测支路经单点分离。它不控制二端网络内部的平方和读数。
