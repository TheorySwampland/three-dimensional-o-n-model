# 任意分场的横向三点与两侧矩阵界

**研究推导，待复核。** 有限无场铁磁单位球面图，$N\ge2$，加任意非负纵场 $\sum_i h_iX_i$。取 $Y$ 与 $X$ 正交，记
$$
 m_i=\langle X_i\rangle,\quad K_{ij}=\langle Y_iY_j\rangle,\quad
 C_{ij}=\operatorname{Cov}(X_i,X_j),\quad D=K-C,\qquad
        Y_b=\sum_i b_iY_i,\quad X_b=\sum_i b_i X_i .
$$
结论同样适用于保留 $X,Y$ 强平面的实图，即[两个荷源模型](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)中 $J^+=J^-$，实的其余轴上的场及二次惩罚任意。只需保留 $X,Y$ 共同旋转和反射对称性，场取在 $X$ 轴。

## 任意分场

将 $h=a+b$ 分为任意两份非负场，支撑可以重叠。对每一点 $j$，均有
$$
   \boxed{\quad
     0\le-\operatorname{Cov}(X_j,Y_aY_b)
       \le \frac{2 K_{ja}K_{jb}}{m_j},
       \qquad K_{ja}=\sum_i K_{ji}a_i,\qquad
                       m_j=K_{ja}+K_{jb}.
   \quad}                                                          \tag{1}
$$
零分母约定上界为零。这里 $j$ 不必落在任一场的支撑上。因而在场 $a+b$ 处，对 $K(a,b)=\langle Y_aY_b\rangle$ 求导时保持两个测试 $a,b$ 不变，则向任何一点添加非负场的初始导数都不正。若加场后继续对原来的同一对测试求导，不能再直接使用 (1)。

更精确地，对任何实表 $f$，写 $h f$ 为逐点积，有
$$
 \boxed{\begin{aligned}
 0&\le L_j(f):=\sum_i h_i D_{ji} f_i^2
                     +\operatorname{Cov}(X_j,Y_{hf}^2)\\
  &\le 2\left(\sum_i h_i K_{ji} f_i^2
                   -\frac{(\sum_i h_i K_{ji} f_i)^2}{m_j}\right).
 \end{aligned}}                                                    \tag{2}
$$
这是一个对常数位移不变的二次型。与[三点半正定核](../../../ising-to-o-n/work/embedding/association/response.md)相比，这里二次型的两个指标都在横向，纵向指标固定。加权边项可以逐项有符号。用共同旋转恒等式
$$
 D_{ji}=-\sum_k h_k\operatorname{Cov}(X_j,Y_iY_k)
$$
可将中间项写成
$$
     L_j(f)=-\tfrac12\sum_{i,k}h_i h_k(f_i-f_k)^2
                          \operatorname{Cov}(X_j,Y_iY_k).
$$
确实 $m_j=\sum_k h_k K_{jk}$，再对 $h_j$ 求 $m_i$ 的导数即得。对不交的 $a,b$，取 $f=\mathbf1_{\operatorname{supp} a}$ 就得到 (1)。一般情形下可将每个场拆成多个有标号的同点场后再用 (2)。也可取 $f_i=a_i/h_i$（零场处任取），再用 $D_{ji}\ge0$ 及 $D_{ji}\le 2K_{ji}$，分别在上下界增加 $\sum h_iD_{ji} f_i(1-f_i)$。

## 齐次的正实部函数

下面给出包括 (2) 的两组实变量版本。先设各 $h_i>0$，令 $\zeta_i=X_i+\mathrm iY_i$。在原无纵场图中放入作用
$$
             \sum_i\frac{h_i}2(r_i^{-1}\zeta_i+q_i\bar\zeta_i),
                   \qquad \Re r_i,\Re q_i>0 .
$$
这里 $r,q$ 是独立的复变量。记 $F(r,q)$ 为 $\zeta_j$ 的归一化均值。则 $F$ 全纯且
$$
 \Re F>0,\qquad F(t r,t q)=t F(r,q)\quad(t>0).
$$
第一条是[两荷源稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)在 $\zeta_j$ 的系数上取对数导数。右半平面内逼近多项式无零，每一根对该对数导数均给实部非负的一项。第二条由展开后两荷总次数平衡得到。正实输入时 $F$ 实，且 $F(\mathbf1,\mathbf1)=m_j>0$，故实部严格正。$m_j>0$ 也可先固定强平面外的坐标，再用圆周正幂展开。

对任意有限维有上述性质且正实输入取实值的函数 $F(z)$，其限制在正正交锥上递增、凹。为见此，先用
$$
                    \widetilde F(w)=\mathrm i F(-\mathrm i w)
$$
把定义域换成各坐标的上半平面，它在其中虚部为正。齐次性说明这给出正实锥附近旧函数的解析延拓。具体地，在实、虚部均逐项严格正的交域内，可沿共同复数乘子从 $1$ 转至 $-\mathrm i$，始终保持全部坐标实部正，沿途用齐次性的一元解析延拓即可。给定 $z>0,\ b>0$，则 $\widetilde F(z+s b)$ 是上半平面的 Pick 函数，在 $s>-\min_i(z_i/b_i)$ 上实且正。由一元 Herglotz 表示，表示测度只支在该区间左侧，故在 $s=0$ 处一阶导数非负、二阶导数非正。这也可用[半平面表示](../center/pole.md#半平面内的正实部)的同一 Poisson 证明，将闭支撑上的求和换为测度积分。取极限容许 $b\ge0$。对有符号方向，由 $F''(z)z=0$，可把 $b$ 替换成 $b+c z>0$ 而不改二次型，故 Hessian 半负定。

令 $m=F(\mathbf1)$，$p_i=\partial_iF(\mathbf1)$，指标遍历全部 $r,q$。于是 $p_i\ge0,\ \sum p_i=m$。另一函数 $m^2/F(1/z)$ 也有同样的性质，其中倒数逐坐标取。两者的凹性及在 $\mathbf1$ 处的切平面给
$$
 \boxed{\qquad
       \frac{m^2}{\sum_i p_i/z_i}\le F(z)\le \sum_i p_i z_i,
                        \qquad z_i>0 .
       \qquad}                                                     \tag{3}
$$
特别地，对任意实表 $w$，
$$
       0\le\sum_i p_i w_i^2-
               \left.\frac{d^2}{dt^2}F(e^{tw})\right|_{t=0}
          \le 2\left(\sum_i p_i w_i^2-\frac{(\sum_i p_i w_i)^2}{m}\right).
                                                                    \tag{4}
$$
这是在两端共同相切处的二阶比较。对任意一串荷源微分（每一次只在一种荷源内取非负方向，可逐次换号），也可在两个荷源的稳定逼近上先作这些微分，再取一个 $\zeta_j$ 的插入比。只要分子分母不恒零，仍有相同的齐次次数和正实部，故 (3)、(4) 保持。

## 两组方向

用实表 $f,g$ 作
$$
             r_i=e^{t(f_i-g_i)},\qquad q_i=e^{t(f_i+g_i)} .
$$
相应的实际场为
$$
     \sum_i h_i e^{t g_i}\big(\cosh(t f_i)X_i
                                      -\mathrm i\sinh(t f_i)Y_i\big).
$$
故 $p_{q_i}=h_i(K_{ji}+C_{ji})/2,\ p_{r_i}=h_i(K_{ji}-C_{ji})/2$。设
$$
       H_j(f,g)=\sum_i h_i[K_{ji}(f_i^2+g_i^2)+2 C_{ji} f_i g_i].
$$
将二阶导数直接代入 (4) 得
$$
 \begin{aligned}
  L_j(f,g)={}&
       \sum_i h_iD_{ji}(f_i-g_i)^2
         +\operatorname{Cov}(X_j,Y_{hf}^2)\\
     &-\kappa(X_j,X_{hg},X_{hg})
         -2\operatorname{Cov}(Y_jY_{hf},X_{hg}),\\
 0\le L_j(f,g)\le{}&2\left[
       H_j(f,g)-\frac{(K_{j,h f}+C_{j,h g})^2}{m_j}\right] .
 \end{aligned}                                                      \tag{5}
$$
$\kappa$ 表示三阶联合累积量。取 $g=0$ 即 (2)。零纵场位置可以先补小正场再取连续极限。$m_j=0$ 时右端加权方差被 $2H_j$ 控制，固定 $f,g$ 时极限为零。

(5) 仍未给出一般单独的 $\operatorname{Cov}(X_j,Y_b^2)$ 的上符号。特别对[同强两端的充分条件](../../../ising-to-o-n/work/longitudinal-zero/symmetric.md#同强处的三点式)，在 (2) 保留一个端面时有对角补偿项，不能直接抛去。
