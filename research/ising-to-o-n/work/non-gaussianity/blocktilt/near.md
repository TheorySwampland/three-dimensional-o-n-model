# 以任意单桥占用权在接入点附近读取横磁场

**研究推导，待复核。** 取[端点与时间加权](aggregate.md)的三维最近邻单位球面、偶周期磁化率端点及周期选态，固定有限 $N\ge3$，W、可积二荷纪录和共同子列。磁场和张量用[同一规范](response.md#交量的尺度)。只在 $X$ 轴加场 $tX_f$，$0\le f\in C_c^\infty,\ G(f,f)=1,\ p=G*f$。先热力学再格距，最后送 $t\to\infty$。本页允许非零 $K_0=K-2\alpha^2G^2$。

## 两位置的测试

按[选一条源桥](ghost.md#按一对源腿选出桥)的未归一实验，$L$ 是其定标占用，$b_D(dx)$ 是接入 $X$ 外点簇时与第 $D$ 枚 $Y$ 簇同点交量的增加，故按各独立均匀号 $\sigma_D$ 取
$$
           B_t(dx)=t\sum_D \sigma_D b_D(dx),\qquad
                      Y(dy)=\sum_D \sigma_D c_D(dy).
$$
后者是实际横磁场。$H(L)$ 是占用的有界连续实函数，$\mathcal B$ 表 $f,f$ 参考桥占用律。给实光滑紧支两位置窗 $P(x,y)$，令
$$
 \begin{aligned}
    I_t(H,P)&=\mathbb E_{\rm mark}
                      \left[H(L)\iint P(x,y)B_t(dx)Y(dy)\right],\\
    I_*(H,P)&=\int\mathcal B(dL)H(L)
                \int\frac1{p(x)}\left(\int P(x,y)G(x-y)\,dy\right)dL(x).
 \end{aligned}
$$
$H,P$ 非负时两式均非负，前式按 $Y$ 的簇号平均即得。

有以下与余核有关的上界，
$$
 \boxed{\begin{aligned}
   \limsup_{t\to\infty}\limsup_R |I_t(H,P)-I_*(H,P)|
       &\le \|H\|_{L^2(\mathcal B)}\|P\|_{K_0\otimes G},\\
   \|P\|_{K_0\otimes G}^2
       &=\int P(x,y)P(x',y')K_0(x-x')G(y-y')\,dx\,dy\,dx'\,dy'.
 \end{aligned}}                                                     \tag{1}
$$
常数一可直接从源对计数得到。对占用任意平方可积的 $H$，只要在取限后作配对，(1) 也可按二阶连续性延拓。

## 中心化的桥数检验

先取 $P=w\otimes h$。在未重权的整图上令
$$
   \Xi_H=t^{-1}\left(\sum_{i=1}^m H(L_i)-
                                \frac{t^2}2\int H\,d\mathcal B\right),
    \qquad J(w)=D_{XY+YX}(w)-\alpha tY(pw).
$$
对任意固定 $t$ 在格距后的共同极限中，
$$
       I_t(H,w\otimes h)=2\,\mathbb E_{\rm all} \Xi_H J(w)Y(h).
                                                                    \tag{2}
$$
确实按[磁投影 (2)](response.md#横磁与一枚时间标记)的同一计数，底图项给 $t\mathbb E_{\rm mark} H(L)J^-(w)Y(h)$，由[给定占用的末图](append.md#带磁腿及整份联合律)在固定 $t$ 的格距极限为零。整图项的常数中心化因 $\mathbb E_{\rm all}J(w)Y(h)=0$ 不影响该极限。

整图上 $m$ 和各 $L_i$ 的格距极限为均值 $t^2/2$ 的 Poisson 个独立参考占用，联合独立于 $Y$。确实逐对展开全部源端，$Y$ 轴在放回时完全未动，对固定桥数直接用[追加公式](append.md#公式)。固定 $t$ 下的截尾由 $m$ 的指数矩与固定阶磁矩保证。同时，
$$
      \mathbb E \Xi_H\Xi_A=\tfrac12\mathcal B(HA),\qquad
          H,A\in L^2(\mathcal B)
$$
在该极限内成立。对平滑紧支磁窗 $u$ 取 $A_u(L)=L(u/p)$。设 $\xi=X-tp$，则
$$
             \xi(u)=\alpha^{-1}\Xi_{A_u}+O_{L^j}(1/t)
                      \quad(1\le j<\infty).                         \tag{3}
$$
这是[占用之和与中心磁场](response.md#独立抽签后先扣掉磁投影)在全取情形的等式。即 $D_{XX-YY}(u/p)$ 减去底表张量就是 $\sum_i L_i(u/p)$，底表张量的各阶上界由把全部桥改到第三色得到。原图张量扣去 $\alpha t^2\int p u/2+\alpha t\xi(u)$ 后具有零场律。

在 $J(w)=\alpha\int w\xi Y+E_{XY+YX}(w)$ 中只保留前项，代入 (2)。先把两个磁场分别固定平滑。按 (3) 和 $\Xi$ 与 $Y$ 的独立性，送 $t\to\infty$ 后该项在撤去平滑时趋于 $I_*(H,w\otimes h)$。具体地，平滑后每一份 $2\alpha\mathbb E[\Xi_H\xi(u)Y(v)Y(h)]$ 给 $\mathcal B[H A_u]G(v,h)$。可用有限和逼近平滑积分。撤去平滑时中心磁积在四阶范数收敛，因为两份磁场是独立高斯，$G^2$ 局部可积，且二阶混沌的四阶范数由二阶控制。故乘 $\Xi_H,Y(h)$ 后该误差也一致可略。

对有限个 $w\otimes h$ 的和，第二项用 Cauchy。$\|\Xi_H\|_2=\|H\|_{L^2(\mathcal B)}/\sqrt2$，而
$$
       \mathbb E\left|\iint
                 P(x,y)E_{XY+YX}(dx)Y(dy)\right|^2
                              =\tfrac12\|P\|_{K_0\otimes G}^2
$$
由余项和磁场独立及色矩阵的规范得到。乘回 (2) 的系数二即证 (1)。一般 $P$ 可在共同紧盒上一致逼近，使用 (1) 右端的连续性。格点处 $I_t$ 的误差由正包络控制，因对 $|H|$ 及紧盒光滑乘积罩窗，(1) 已有界。这里 $dx,dy$ 的随机分布配对只用有限和的二阶闭包定义。

## 磁探针缩向接入点

选支在固定紧盒内的非负光滑窗 $w$ 和给定非负光滑紧支母窗 $\eta$。令
$$
                P_r(x,y)=w(x)r^{-3}\eta((y-x)/r),\qquad
                         g=G(r).
$$
取[合格半径 (1)](local.md#结论)，则
$$
       \boxed{\quad
         \|P_r\|_{K_0\otimes G}\le
                C_{w,\eta} (r g)^{3/2}\sqrt{\log(2/r)} .
                \quad}                                              \tag{4}
$$
确实 $0\le K_0\le C G^2$。两探针中心相距 $O(r)$ 时，后一个 $G$ 的双平均至多 $Cg$，而 $G^2$ 在半径 $O(r)$ 的球内的积分至多 $C r^3g^2$，这里用到合格半径及 $2\rho_0<3$。其余部分在半径 $s$ 的二进壳上，每枚核至多 $C r g/s$，因 $uG(u)$ 不增。每壳的积分至多 $C(r g)^3$，得到 (4)。

若把 $\eta$ 选成在单位球上至少为一，再将 $P_r$ 除以
$\int r^{-3}\eta(y/r)G(y)\,dy\asymp g$，则 $I_*$ 成为 $\mathcal B[H L(w/p)]$，(4) 给出趋零的误差。若 $H$ 只留在 $\operatorname{supp}w$ 的邻域完全无占用的桥，$I_*=0$。在后一情形，(4) 甚至比 $\sqrt g$ 小一个幂次，因为 $r^{3/2}g\lesssim r^{3/2-\rho}$。这是均匀于 $\|H\|_{L^2(\mathcal B)}\le1$ 的连续极限估计，尚未单靠此式把 $r$ 邻域内的取点换成远端磁窗。
