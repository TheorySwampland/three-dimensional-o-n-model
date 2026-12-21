# 固定半径时任意电荷密度的变温界

三维格上给定任意平移不变的平面半径律 $\lambda$，几乎处处 $0<r_i\le1$。在每张表上用边强 $s r_i r_j$ 的圆周模型。沿第一格轴用纯虚角，置
$$
   G_s(b)=G_s(\lambda;b,0),\qquad
   E_s(x)=\sup_{b\in\mathbb R}\{b x-G_s(b)\},
$$
其中 $G$ 取[接线压强](wired.md)。$E$ 是取完环境平均和体极限后定义的凸共轭，不要求条件图逐层相同。写
$$
  D(s)=\mathbb E_\lambda\left[
       r_0r_{\mathbf e_1}
          \langle\cos(\theta_0-\theta_{\mathbf e_1})\rangle^+_{s,r}
                           \right],
       \qquad
  \Phi_s(x)=\sqrt{D(s)^2+x^2/s^2}-D(s).
$$
只在 $D$ 中读无偏移的图。下文为研究证明，待复核。

## 结论

对任意 $0<\alpha<t$ 和 $x\in\mathbb R$，有
$$
 \boxed{\qquad
       E_t(x)\le E_\alpha(x)-\int_\alpha^t\Phi_s(x)\,ds .
       \qquad}                                                     \tag{1}
$$
在 $x\ne0$ 且 $E_\alpha(x)<\infty$ 时严格下降。若 $\mathbb E_\lambda|\log r_0|<\infty$，则两端对每个有限 $x$ 都有限。特别在 $r\equiv1$，(1) 直接给普通圆周模型[定荷能量](../../continuity/charge-mass.md)的定量上界。此时接线压强等于体化学势增压，可用[半径变分式 (1)](potential.md)取 $N=2$。

还可在压强本身上比较。取任意 $x,b$，
$$
 \boxed{\quad
 G_t(b)\ge G_\alpha\left(b+\int_\alpha^t\Phi_s'(x)\,ds\right)
           +\int_\alpha^t [\Phi_s(x)-x\Phi_s'(x)]\,ds .
 \quad}                                                           \tag{2}
$$
两个式子都允许将 $D(s)$ 换成较大的确定上界，例如 $\mathbb E_\lambda r_0^2$。取 $x=0$ 恢复固定偏移的单调性。若 $C_\alpha=C_\alpha(\lambda)>0$，则 (1) 在 $x=0$ 的二阶极限正是[逆刚度增益](gain.md#结论)
$$
        C_t^{-1}\le C_\alpha^{-1}-
                         \int_\alpha^t \frac{ds}{s^2 D(s)}.
$$
这里不必假定在 $\alpha$ 处磁化或刚度已经为正才能用 (1)–(2)。

## 给定两份电流的总重数

有限图允许锁角和接线。将每根锁角视为同一个外点，允许自环。对每条有向键 $l$ 记 $I_l$ 为净流，$N_l$ 为无向副本数。第一份图按任意实边偏移表 $a$ 乘 $e^{a\cdot I}$，第二份无偏移，记
$$
           n_l=\mathbb E_a N_l,\qquad n_l^0=\mathbb E_0 N_l,
                       \qquad v_l=\mathbb E_a I_l .
$$
则逐边有
$$
       \boxed{\qquad n_l\ \ge\ \sqrt{(n_l^0)^2+v_l^2} .\qquad}        \tag{3}
$$
事实上按[共同无向图](../../continuity/cumulant.md#共同无向图)，给定总重数 $M_l$ 并给每个副本编号后，和、差两组方向 $\sigma,\sigma'$ 条件独立同律。此处的倾斜给两组各乘 $\exp(\sum_c a_{l(c)}\sigma_c/2)$ 及相应的带撇因子，仍条件独立同律。在外点没有平衡约束，自环的两个方向可分别计数，不影响这个分解。记 $u_c=\mathbb E(\sigma_c\mid M)$，则
$$
     n_l-n_l^0=\mathbb E\sum_{c\in l} u_c^2,\qquad
     v_l=\mathbb E\sum_{c\in l} u_c,\qquad
     n_l+n_l^0=\mathbb E M_l .
$$
第一式用 $\sigma_c\sigma'_c$ 区分副本归属，第二式用第二份的平均净流为零。Cauchy 给 (3)。同样，先将一批边、环境以及各自的副本一并求和或取平均，三个量用同一非负权，仍有这个结论。

## 固定一条偏移曲线

令 $G_{s,L}$ 为边长 $L$ 的接线立方体上的对数增压，先除以体积再取期望。令 $D_L(s)$ 为所有正向第一轴边的无偏移 $n_l^0$ 之和除以 $sL^3$ 再取环境平均。用 $\Phi_{s,L}$ 表示把 $D$ 换成 $D_L$ 后的函数。因副本数是对 $\log s$ 的导数，(3) 在第一方向合用，再对其余两个方向只用 $n_l\ge n_l^0$，给
$$
           \partial_s G_{s,L}(b)
                 \ge\Phi_{s,L}\big(\partial_b G_{s,L}(b)\big).
                                                                    \tag{4}
$$
有限参数紧集上可交换微分和环境平均。例如配分展开保留常数项，分子及其一阶导数可以放掉平衡约束后取绝对值上界。$D_L(s)>0$ 对 $L\ge2$ 成立。

固定 $x$，取曲线
$$
                 b_s=b+\int_s^t\Phi_{v,L}'(x)\,dv .
$$
在 (4) 右边用凸函数于 $x$ 的支撑线，得到
$$
    \frac{d}{ds}G_{s,L}(b_s)\ge\Phi_{s,L}(x)-x\Phi_{s,L}'(x).
$$
积分后送 $L\to\infty$。$D_L(s)\to D(s)$ 由接线单调性和边界层体积比趋零得到，远离边界的边均值夹在全格值与该边周围任一内含接线小盒的值之间。又 $\left|\Phi_{s,L}'(x)\right|\le1/s$，可用支配收敛。$G_{s,L}$ 关于 $b$ 的收敛在内紧集一致，由凸性及[接线界 (3)](wired.md#加入接线点)即知。这就证明 (2)。在右边用 $G_\alpha(y)\ge xy-E_\alpha(x)$，再对 $b$ 取上确界得 (1)。若用确定上界，则在 (4) 先将右侧改小，或取体极限时从同一条给定的绝对连续曲线积分。

## 电荷能量的有限性及零点

若 $\mathbb E|\log r_0|<\infty$，可在接线盒内令每条第一轴边都有固定的 $k\ge1$ 个正向副本，其余边无副本。这是允许流，两端已接线。给定半径时，零偏移分母至多 $e^{3sL^3}$，故
$$
         G_s(b)\ge k |b|+ k\log(s/2)+2k\,\mathbb E\log r_0
                                      -\log(k!)-3s .
$$
逐次取任意固定 $k$ 即得超线性。零点只要 $C_s>0$ 即可。确实 $G_s(b)\ge C_s b^2/2$ 且 $G_s(b)\sim C_s b^2/2$，取 $b=x/C_s$ 得 $E_s(x)\sim x^2/(2C_s)$。用 $C_t\ge C_\alpha$ 及 $D(s)\ge D(\alpha)>0$，在 (1) 除以 $x^2/2$ 即得所列逆刚度界。

若 $C_\alpha=0$ 但 $G_\alpha(b)>0$ 对所有 $b\ne0$ 成立，例如[冻结质量为零](mass.md)的无刚度平面，(1) 仍给每个非零电荷的增益。它在 $x\to0$ 时是二次量，本身不足以给出 $C_t>0$。
