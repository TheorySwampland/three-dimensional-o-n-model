# 球柱类空图的应力荷交换子

**研究推导，待复核。** 取[球柱应力与全局荷](geodesic.md#球柱上的规范)的场和规范。下面把一次荷交换子分成沿图的一次导数、同图上的应力项以及满足一次能量界的短距误差。这一步用球柱的两个空间维及一根固定轴。全程在 $D$ 的有限带上作配对，平滑时间积分后可在共同光滑域上作乘积。

## 截面与轴对称速度

固定 $z=n\cdot a_*,\ V=\nabla z,\ p=1-z^2$，$a_*$ 是单位轴。空间矢量 $V$ 对 $z$ 的作用为 $p\partial_z$。取 $t=\tau(z)+s$，假设 $|\nabla\tau|\le1-c_0$，其中 $c_0>0$ 固定。速度对 $Y=(u,v)$ 表 $u\partial_t+vV$，系数只依赖 $z$。令
$$
 \begin{aligned}
  J_Y(s)&=\int_{S^2}j_Y\,dn,\qquad
  j_Y=u(T_{00}+\tau' T_{0V})+v(T_{0V}+\tau'T_{VV}),\\
  A_Y&=uT_{00}+vT_{0V},\qquad b_Y=uT_{0V}+vT_{VV}.
 \end{aligned}
$$
撇号表示 $z$ 导数，应力均在上面给定图中。记 $\partial_\tau J_Y(w)$ 为图沿速度 $w$ 变化的一阶导数，$Y$ 自身不变。有
$$
 \begin{aligned}
 \partial_\tau J_Y(w)
      &=\int_{S^2}\{w\partial_s j_Y+w' b_Y\}\,dn\\
      &=\int_{S^2}w\{zv T_{00}-u'T_{0V}-v'T_{VV}\}\,dn .
 \end{aligned}                                                       \tag{1}
$$
第二式由守恒及图上的空间分部积分，使用 $\nabla^2 z=-z g_{S^2}$ 和空间迹 $T_{00}$。注意 $\partial_s J_Y=\partial_\tau J_Y(1)$。

用 $K(z)$ 表两行三列的值矩阵，其三列是全局共形 Killing 速度在 $t=\tau(z)$ 上的限制
$$
        K_0=(1,0),\quad
        K_1=(z\cos\tau,\sin\tau),\quad
        K_2=(z\sin\tau,-\cos\tau).
$$
实际全局场用 $t$ 代 $\tau$。它们满足共形 Killing 方程，例如 $K_1$ 的长度速度为 $-z\sin t$。写实际速度的值为 $(f,g)$，$c=\partial_t g$。对这些全局速度的常系数组合，
$$
           \partial_t f=-zg,\qquad
           \partial_z f|_{t\ {\rm 固定}}=c,\qquad
           \partial_z g|_{t\ {\rm 固定}}=0 .
$$
故 $Q_K$ 对图上 $J_Y(s)$ 的作用是
$$
 \begin{split}
       i[Q_K,J_Y(s)]&=\partial_\tau J_Y(f-p\tau'g)
                                  +J_{\mathcal L_KY}(s),\\
       \mathcal L_KY&=(-zg u+p c v-pg u',\ c u-pg v') .
 \end{split}                                                         \tag{2}
$$
$f,g,c$ 此时在 $t=\tau+s$ 处。确实[通量随共形图的搬运 (6)](conformal.md#共轭荷与同一时间面)将图本身按共形流搬动，也将 $Y$ 按微分推出。图的垂直变化是 $f-p\tau'g$。算 $Y$ 的变化时，在可交换标架 $\partial_t,V$ 中推出给 $(-zg u+p c v,c u)$，重排图坐标再减去 $pg Y'$。时间平均前的 (1)–(2) 均可先按有限带的光滑配对读。

## 逐点匹配的速度

取三维实系数列 $a(z)$，使
$$
             X=K a=(f,g),\qquad K a'=0 .
$$
在此节 $K=K(z)$，取图时刻 $\tau$。等价地，有一个函数 $c$ 使
$$
  f'=c-z\tau' g,\qquad g'=\tau' c,\qquad
  a=(f-zc,\ c\cos\tau+g\sin\tau,\ c\sin\tau-g\cos\tau)^t .           \tag{3}
$$
这由直接微分取得。故 $X$ 在每一点连同沿图的一阶导数，都能与一份全局共形 Killing 速度匹配。令
$$
              W=(zg,-c),\qquad w=f-p\tau'g .
$$
由 (1) 得到精确等式
$$
                   i[D,J_X(s)]=\partial_s J_X(s)=J_W(s) .           \tag{4}
$$
它对任意 $s$ 成立，因 $X,W$ 都只读 $z$。以下 $\mathcal L_X$ 按 (2) 第二行用这份 $f,g,c$ 定义。

取实偶 Schwartz 核 $\eta$，$\widehat\eta$ 在 $[-1,1]$ 为一、支在 $[-2,2]$。对 $E\ge1$ 置 $\eta_E(s)=E\eta(Es)$。以上角速度荷对 $s$ 用此核积分时写 $J_Y^E$，同样对图导数。下文采用的三个实分量为 $T_{00},T_{0V},T_{VV}$。有
$$
 \boxed{\quad
       i[J_X^E,J_Y^E]=\partial_\tau J_Y^E(w)
                    +J_{\mathcal L_XY}^E+\mathcal E_E+\mathcal R_E .
       \quad}                                                       \tag{5}
$$
其中
$$
            |\langle\xi,\mathcal R_E\xi\rangle|
                       \le C E\langle\xi,(1+D/E)^6\xi\rangle .     \tag{6}
$$
$\mathcal E_E$ 是有固定项数的线性组合，每项形如
$$
            \int \eta_E(s) h(s)\,r(z)
                           T_{\alpha\beta}(\tau(z)+s,n)\,ds\,dn ,
                \qquad h=\sin s\ \text{或}\ \cos s-1 .             \tag{7}
$$
角系数 $r$ 的精度在下节明确。这里只对 (6) 要求固定低阶范数，$\tau$ 至二阶，$a$ 至二阶，$Y$ 至一阶有界即可。

## 二阶匹配及全局荷

写 $Y=K b$，$b=(u,v\sin\tau,-v\cos\tau)^t$。令三行三列矩阵 $C$ 满足 $C'=a'b^t$，在 $z=-1$ 可置零。对 $n\cdot a_*=z,\ m\cdot a_*=y$，有
$$
 X(z)Y(y)^t =
 K(z)\{a(y)b(y)^t+C(z)-C(y)\}K(y)^t
                           + O(|z-y|^3).                          \tag{8}
$$
事实上将 $a(z)-a(y)$ 写成积分，其中 $K(z)a'(u)=O(|z-u|)$，再将 $b(y)$ 换成 $b(u)$ 付 $O(|y-u|)$。此处 $u$ 只作积分变量。

在应力交换子中，每个 $K_i$ 单独出现的槽对时间积分后正是 $Q_{K_i}$。这是因为 $K_i(\tau)$ 等于把实际全局场的时间变量减去 $s$ 后在该图上的限制，时间频率只有 $0,\pm1$，而 $\widehat\eta_E$ 在三处均为一。由 (8) 主项得到
$$
       \sum_i i[Q_{K_i},J_{Y_i}^E],
                 \qquad Y_i=a_iY-\sum_j(C_{ij}+C_{ji})K_j .
                                                                    \tag{9}
$$
对 (9) 用 (2)。把其中 $K_i$ 的实际值和一阶微分从 $t=\tau+s$ 暂换为 $t=\tau$，由 (1) 第二行及 (2) 得出的误差正是 (7)。更精确地，若 $\tau'$ 和 $Y_i,Y_i'$ 都在一个对乘积与光滑复合封闭的固定函数空间中有共同界，则所有 $r$ 也有同一类界。因为 (1) 第二行已不含图变化速度的微分，时间移位只有正弦、余弦及常值。

说明在 $t=\tau$ 读取的主项。对任一标量函数 $h(z)$，(1) 与 (2) 给把 $Y$ 换为 $hY$ 后，除整份被积式乘 $h$ 外多出的项恰是
$$
             -h'\{(f-p\tau'g)b_Y+pg\,j_Y\}
                         =-h'(f b_Y+pg\, A_Y).                    \tag{10}
$$
在 $a_iY$ 项中，(10) 求和为零，因 $K a'=0$。对 $C$ 项中无导数的部分，两份全局速度的作用反对称，在这里可用 (1) 第二行及 (2) 直接核对，等于相应的 Lie 括号通量密度。具体地 (1) 第二行对全局限制 $Y=K_j$ 为 $(f_i-p\tau'g_i) j_{(z g_j,-c_j)}$，加 (2) 第二行即为括号，$c_j=\partial_t(K_j)^V$。含 $C'$ 的部分全用 (10)，$C'=a'b^t$ 的两种收缩均有一个 $K a'=0$ 因子。余下就是 (5) 中写出的前两项。

下文会用到
$$
                    Y_i'=a_iY'-\sum_j(C_{ij}+C_{ji})K_j'.          \tag{11}
$$
其余两项消去正因 $K b=Y,\ K a'=0$。所以不应在估计 (7) 时单独把 $a_i'$ 的一次损失计入每个 $Y_i'$。

## 三阶余项的费用

令 $d$ 为 $n,m$ 间的球距。对同一固定球柱分量，点场以 $\eta_E(s)$ 在 $t=\tau(z)+s$ 处积分，得到算子 $L$。由[点场的三次界 (2)](geodesic.md#球柱上的规范)和时间分部积分，
$$
                \|L\xi\|+\|L^*\xi\|
                            \le C E^3\|(1+D/E)^3\xi\| .            \tag{12}
$$
例如以宽 $E$ 分带，整数带差每超出一可分部积分，取出中心相位后的两端各次导数至多付 $E$ 的相应次幂。给出的界只用缩放回单位宽度后有限个测试半范数。图上不同 $\tau(z)$ 只加两端酉。

在两槽交换子中，若 $Ed\ge1$，将两个时间测试截到 $|s|<c_0d/3$ 内，取内半段不变。截断后的两个点在类空开集，交换子为零。可先在空间作小窗测试，再以 (12) 及固定带矩阵的连续性取点极限。任一被截去的部分在 (12) 中多得任意次 $(1+Ed)^{-1}$。故交换子配对绝对值至多
$$
                   C_k E^6(1+Ed)^{-k}
                                    \|(1+D/E)^3\xi\|^2 .
$$
$Ed<1$ 时直接用 (12) 同样成立。(8) 余项有 $O(d^3)$，在二维球上积分另有 $O(E^{-5})$，得到 (6)。
