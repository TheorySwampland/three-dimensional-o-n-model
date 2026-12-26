# 端点的径向响应与全图强衰减

**研究推导，待复核。** 对有限零场铁磁球面图，一根物理磁腿在自身所在点的平方半径响应可以逐项控制。由此在三维最近邻、固定有限 $N\ge3$ 的偶周期磁化率端点，对所有**格点同时**有足够大剂量时成立[软 Schur 比较](leaf.md#两种全图命题等价)。这份高剂量结论不依赖 W。所需的[薄带](../onset/noisy.md#平方误差及导数)只在一小部分点加势，未被该结论覆盖。

## 端点的径向导数

固定有限铁磁球面图，$N\ge2$，$\alpha=N/2$。$J$ 为无自边的对称耦合阵，$J_{ij}\ge0$，$\sup_i\sum_jJ_{ij}\le D$。取实际自旋 $X_i=\sqrt{q_i}\,s_i$，令
$$
     g_{ij}(q)=\langle X_i\cdot X_j\rangle_q,
       \qquad V=g/\alpha,\qquad 0<q_i\le1 .
$$
只变动 $q_i=r$ 时，对每个 $j$ 均有
$$
       \boxed{\qquad c_D\,g_{ij}\le r\,\partial_r g_{ij}
                       \le g_{ij},\qquad
             c_D=\frac{1}{1+(2D/\pi)^2}.\qquad}                     \tag{1}
$$
连续取极限时允许其它半径为零。这里不对两个端点以外的任意半径导数断言单调性。

事实上 $i=j$ 时 $g_{ii}=r$。否则固定 $i$ 的方向为第一实轴，$h=(J_{ik})_{k\ne i}$，删去 $i$ 后在其它点的无场图上令
$$
        L(a,b)=\left\langle e^{z_a+\bar z_b}\right\rangle,
               \qquad z_k=X_k^1+\mathrm i X_k^2 .
$$
由条件磁化及正负荷平衡，
$$
          g_{ij}=r\,\partial_{a_j}\log L(rh/2,h/2),\qquad
          p(r)=L(rh/2,h/2)=\left\langle e^{\sqrt r X_h^1}\right\rangle .
$$
和[高斯槽的一列](zero.md#一列的凹响应)一样，用[平面荷的逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)得到 $g_{ij}$ 在有限逼近时为
$$
                    c\,r+\sum_l c_l\frac r{r+t_l},
                     \qquad c,c_l\ge0,\quad t_l>0 .
$$
这里逼近保留正负次数相同及非负系数。各极点 $-t_l$ 都是相应 $p$ 逼近式的零点。由于 $|X_h^1|\le D$，$p(-t)=\langle\cos(\sqrt t X_h^1)\rangle>0$ 在 $0\le t<(\pi/(2D))^2$。故任意 $0<b<(\pi/(2D))^2$，充分迟的逼近上均有 $t_l\ge b$，$D=0$ 时取任意 $b$。每项的 $r\partial_r$ 在 $0<r\le1$ 时介于该项的 $b/(1+b)$ 倍与一倍之间。按紧集一致收敛传递导数，再放开 $b$ 得 (1)。

## 端点公式

记
$$
        H(q)=Z(q)\prod_i q_i^{\alpha-1},\qquad
        \Lambda_i(q)=\partial_{q_i}\log H
          =\frac{\alpha-1+\frac12\sum_j J_{ij}g_{ij}(q)}{q_i}.
$$
在原图普通桥上按各点实际时间 $T_i$ 乘 $e^{-t\cdot T}$，质量核记为 $V_t(q)$，保持真空配分 $Z$ 不变，$t_i\ge0$。只把起点处第一份停留取出来，与[单轴分部积分](../overlap/stein.md#首次停留的微分式)相同，得
$$
   H(q)V_t(i,j;q)
      =\int_0^{q_i} e^{-t_i v} H(q-v e_i)
               \Big[\delta_{ij}+\sum_k \tfrac12 J_{ik}
                                       V_t(k,j;q-v e_i)\Big]\,dv.
$$
将变量换成剩余半径，得
$$
    \partial_{q_i} V_t(i,j;q)
       =\delta_{ij}
         +\sum_k \tfrac12 J_{ik} V_t(k,j;q)
                        -(\Lambda_i+t_i)V_t(i,j;q).                 \tag{2}
$$
在无衰减、全一半径时，令 $\Lambda$ 表相应对角阵，(1) 给出逐项两侧界
$$
        c_D V\ \le\
              I+(J/2-\Lambda)V
                       \ \le\ V .                                   \tag{3}
$$
这也可以看成[全槽去边比较](zero.md#结论)在重复许多槽以后的端点形式。

## 周期图上的严格余量

现在取三维偶周期最近邻，$J_{ij}=\beta_*$ 于邻边，$q_i=1$，$g_1$ 表任一最近邻点积，$\chi_L$ 表点积磁化率。$\Lambda_i=\alpha-1+3\beta_*g_1$ 不依赖位置。对 (3) 按一行相加得
$$
          c_{6\beta_*}\le
           \frac{\alpha}{\chi_L}+3\beta_*-\Lambda_i\le1 .
$$
由[固定温度的磁化率发散](../../continuity/endpoint.md#定理)，有 $\chi_L\to\infty$。于是所有充分大周期上，
$$
                3\beta_*-\Lambda_i\ge c_{6\beta_*}/2 .
$$
在非零频率按同处[周期高斯支配](../../continuity/endpoint.md#周期盒的穿越)有 $\widehat V(k)\le2/(\beta_*\widehat L_{\rm lat}(k))$，$L_{\rm lat}$ 为正最近邻 Laplace 矩阵。右侧分母在零频率消失，故逆阵下界可包含零频率。得到矩阵序
$$
            \boxed{\qquad
          V^{-1}+J/2-\Lambda\succeq(c_{6\beta_*}/2)I .
                  \qquad}                                          \tag{4}
$$
(3) 的逐项不等式本身不必是矩阵序，(4) 使用了周期最近邻图。

## 所有点同时有强剂量

记 $T$ 为剂量的对角阵，$a=\min_i t_i$。有常数 $a_0<\infty$ 只依赖 $N,\beta_*$，使在上述充分大周期上
$$
        \boxed{\qquad
        V_t\succeq (V^{-1}+T-(c_{6\beta_*}/4)I)^{-1},
                        \qquad a\ge a_0 .
                 \qquad}                                           \tag{5}
$$
$V_t$ 在这个范围严格正定。剂量可以逐点不同，不要求最大最小之比有界。

为证令 $A=J/2-\Lambda$。有算子范数估计
$$
                    T V_t T=T+A+O(1/a) .                            \tag{6}
$$
事实上[真实时间权](leaf.md#两种全图命题等价)中的比值 $p(u)=H(\mathbf1-u)/H(\mathbf1)$ 在 $u\ge0$ 定义，越界为零。用非负配对展开得 $0\le p\le1$。在 $|u|_1\le1/2$ 时，$\log H$ 的一、二阶偏导逐项有只依赖 $D,N$ 的界，因为涉及的各点局部边强和有界，导数只取其矩与协方差。于是全域上
$$
            p(u)=1-\sum_i\Lambda_i u_i+O(|u|_1^2),
                \qquad p(u)=1+O(|u|_1).
$$
零步的停留积分取前式，贡献于 $T V_t T$ 为 $T-\Lambda+O(1/a)$。一步连接 $i,j$ 时取后一式，两端各积一次指数，乘 $t_i t_j$ 后给 $J_{ij}/2+O(J_{ij}/a)$。长为 $l\ge2$ 的路径用 $p\le1$，每行总和至多 $(D/2)^l a^{1-l}$，包括两端相同点时的两份停留。求和并用对称性即得 (6)。

将 (6) 右侧写为 $T+A'$，$\|A'\|_{\rm op}=O(1)$。充分大 $a$ 时正定，求逆有
$$
       V_t^{-1}
          =T(T+A')^{-1}T=T-A'+A'(T+A')^{-1}A'
          =T+\Lambda-J/2+O(1/a) .
$$
由 (4) 取 $a_0$ 充分大即得 (5)。注意只有在局部剂量有共同大下界时，(6) 才在所有位置上一致。不能把 $a$ 换成某条跨面路上的剂量之和。
