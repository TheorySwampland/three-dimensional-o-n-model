# 任意一片振幅记录对单臂的逐样本界

研究推导，待复核。三维最近邻零场 XY，$\beta_\chi\le\beta\le\beta_c$。沿用[整面移根](relay.md)的 $t_i=X_i^2$ 和 $L_{ab}^E$。这里先允许 $E$ 为任意有限点集。$G$ 是普通全格自由点积。用 $l_a^E$ 表示第一色[单臂振幅律](../xy/line.md)在 $E$ 上相对真空的密度，第二色用 $n_a^E$ 表示。

## 不经过观察片

令 $U$ 是任意包含 $E$ 的有限点集。对 $i\notin U$，记 $h_i$ 为从 $i$ 进入 $U$ 的格边数乘 $\beta$，写
$$
      h_*=\sum_i h_i,\qquad
           M_U(a)=\tfrac12\sum_{i\notin U}h_iG(a-i).
$$
对 $a,b\notin U$，有
$$
  \boxed{\begin{aligned}
        |2L_{ab}^E-G(a-b)|&\le 2 M_U(a)M_U(b),\\
              |l_a^E-1|&\le h_* M_U(a).
        \end{aligned}}                                              \tag{1}
$$
若 $a\in U$，则
$$
  \boxed{\qquad
              0\le L_{ab}^E\le M_U(b)\quad(b\notin U),\qquad
                             0\le l_a^E\le h_* .
         \qquad}                                                    \tag{2}
$$
所有界都是对有限窗振幅的逐样本界。常数不读该片的概率。对第二色结论相同。特别，$a$ 附近边长 $R$ 的立方体中任意给定的振幅片，单臂密度至多 $C R^2$，因此单臂相对真空的熵至多 $2\log R+C$。

先证有限自由大图中的对应式，$G$ 暂取该图普通点积。固定 $U$ 内自旋为 $+X$，在余图沿 $X$ 方向的磁化记为 $m_a$，横向 $Y$ 二点为 $K_{ab}$，纵向 $X$ 二点为 $J_{ab}$。由[正场纵横比较](../../../ising-to-o-n/work/ising-ii/signed.md)，
$$
       J_{ab}-m_am_b\le K_{ab}\le \tfrac12 G(a-b),
                         \qquad m_a\le M_U(a).
$$
中间界用沿 $X$ 加非负场时 $Y$ 二点下降，再用余图增边。场单调也可直接给定振幅，用两色 Ising 的 GKS 和振幅格条件得到，见[移根的条件比较](relay.md#一张无观察立方体)。末式从零到 $h$ 积分纵向协方差即可。另一方面 Ginibre 给 $G(a-b)\le J_{ab}+K_{ab}$，因为共同钉扎是原图在 $U$ 上同向正场送无穷的极限。因此
$$
               \tfrac12[G(a-b)-m_am_b]\le K_{ab},
                 \qquad J_{ab}\le\tfrac12G(a-b)+m_am_b .
$$
在原图中给定 $U$ 的全部 $t$。第一色二点随之递增。将 $t_U$ 全部提高到一，再加正 $X$ 场至无穷即给 $J_{ab}$ 上界。将 $t_U$ 全降到零，再加正 $Y$ 场至无穷即给 $K_{ab}$ 下界。若只给定 $E$，取条件均值即可。$a\in U$ 时用同一上界构造，得到 $L_{ab}^E\le m_b$。

先送自由图到全格。要读出单臂结论，将上述比较同乘任一非负的 $t_E$ 连续测试，除以 $G(a-b)/2$，送 $b$ 到无穷。由[一荷秩一](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)，固定 $i,a$ 时 $G(b-i)/G(b-a)\to1$。因此得到 (1)、(2)。

## 两片分别钉扎

若 $U,V$ 有限且相距至少两步，$a\in U,b\in V$，$E\subseteq U\cup V$，记各自的出边场为 $h^U,h^V$，则
$$
             L_{ab}^E\le \frac{1}{2\log 2}
                \sum_{i,j} h_i^U h_j^V G(i-j).                     \tag{3}
$$
先将 $U,V$ 的振幅都固定为一，再将各片内部的第一色符号分别用无穷大耦合连成一体，这给上界。确实给定其它振幅，$U,V$ 只剩两组 Ising 符号，加入片内强耦合使第一色二点增加。对其余振幅，新增耦合使符号配分的对数增量递增，由 GKS 及格条件，取平均后仍给上界。

余图为普通 XY，记 $Z(h)$ 为在 $X$ 轴加场 $h$ 后除以未加场配分的比。两片符号的点积为
$$
        m=\frac{Z(h^U+h^V)-Z(h^U-h^V)}
                      {Z(h^U+h^V)+Z(h^U-h^V)}\in[0,1].
$$
分母的一半等于两个 $\cosh(h\cdot X)$ 的乘积均值，至少为 $Z(h^U) Z(h^V)$。在固定振幅时两者的偶次项用 Ising 的 GKS，去掉条件再用振幅正关联即可。于是
$$
          m\log2\le\log(1+m)
                   \le\log Z(h^U+h^V)-\log Z(h^U)-\log Z(h^V).
$$
右端在两个正场方向作矩形积分，所需纵向协方差至多为未改图点积的一半，得到 (3)。

## 指定平面的双向熵

取 $E$ 在同一坐标平面上，$N_E=2+|E|$，$\rho_a$ 如[移根](relay.md#结论)。取 $p>1$ 满足[严格幂](../xy/endpoint.md#结论)，$\kappa$ 仍如移根稿。有
$$
        \boxed{\qquad c\,\rho_a N_E^{-2\kappa/p}
                         \le l_a^E\le C N_E .\qquad}                \tag{4}
$$
上界直接在 (2) 取 $U=E\cup\{a\}$。下界将根 $a$ 沿远离平面的方向移入 $l=\lceil C_1 N_E^{2/p}\rceil$，到达 $a'$。在 (1) 取 $U=E$，有
$$
             |l_{a'}^E-1|\le C N_E^2 l^{-p}\le1/2
$$
只须 $C_1$ 足够大。再用[同一半空间中的移位 (1)](relay.md#结论)的反方向，即得 (4)。对 $n_a^E$ 将 $\rho_a$ 中的 $t_a$ 换成 $1-t_a$。

在真空及两种单臂振幅律下，$\log t_a,\log(1-t_a)$ 的绝对值一阶矩都一致有界。真空使用反正弦先验，单臂用[单点密度 (4)](../xy/line.md#序与单点边缘)，相对反正弦先验的密度至多二。故三律在 $E$ 上两两的相对熵都至多 $C(1+\log N_E)$。这项估计随观察点数增长，尚不能据此判定在整个无限平面上是否等价。
