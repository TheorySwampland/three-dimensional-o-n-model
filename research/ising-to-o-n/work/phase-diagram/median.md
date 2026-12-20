# Q1　等概率振幅筛选与带符号的总能量差

在三维零场偶环面上，边长 $n$，逆温 $t\in J=[a,b]\subset(0,\infty)$，$N\ge3$。记 $m_t=m_*(t)$。不假定区间内始终有序。取边长 $R$ 的立方窗口 $B$，$V=R^3$，$n\ge2R$。以下结论对每个充分大的 $R$ 及每个充分大的 $n\ge n_0(R,J,N)$ 成立。

记录所有轴的平方振幅 $p_i^j=(s_i^j)^2$。定义
$$
  T=T_t(p)=
      \sqrt{\mathbb E_t[|\overline s_B|^2\mid p]},
  \qquad \overline s_B=V^{-1}\sum_{i\in B}s_i .
$$
这只需在整张环面上计算 $N$ 个独立的零场符号模型，每个模型只读对应一轴的振幅。$T$ 去掉了共同磁化方向在单轴排名中造成的散布。

## 一　结论

令 $c_t$ 为下式的唯一实根，定义
$$
 \psi_t=\tanh(\sqrt R(T-c_t)),\qquad
 \mathbb E_t\psi_t=0,\qquad d_t=\mathbb E_t(1-\psi_t^2).
$$
以独立随机数，按概率 $(1+\psi_t)/2$ 选入上组，余者入下组。两组各占一半。记
$$
  D(t)=\mathbb E_t[U\mid\text{下组}]-\mathbb E_t[U\mid\text{上组}],
  \qquad U=\sum_{xy\ {\rm 无向近邻}}s_x\cdot s_y,\qquad
  H(t)=12/\sinh(12t).
$$
存在只依赖 $N,J$ 的 $d_*>0,C<\infty$，使 $d_*\le d_t\le1$ 且
$$
 \boxed{\quad
    \int_a^b \frac{D(t)}{2d_t}\,dt
      \ \ge\ \sqrt R\left(m_a-m_b+\int_a^b H(t)m_t\,dt\right)-C .
 \quad}                                                            \tag{1}
$$
左端是**带符号**的积分。若把上组概率改成 $(1+d_*\psi_t/d_t)/2$，仍然各占一半，新的差 $D_*(t)=d_*D(t)/d_t$，可直接对 $D_*$ 作无权积分。

若 $m_a>0=m_b$，左端至少按 $\sqrt R$ 增长。即便磁化没有下降，若其增加得慢于式 (1) 中的显式增益，也会得到发散。这是必要条件。筛选依赖 $t$，只在同温比较两组的真实总能量。使用软筛选是为了避免假设中位数处有密度下界。

还可删去任意 $o(R)$ 个单位立方体的能量，仍保留 (1) 中的 $\sqrt R$ 项，见第四节。积分中也可以把 $U$ 换成 $\mathbb E_t(U\mid p)$，完全积分掉符号。

## 二　统一宽度与显式增益

首先
$$
                     \mathbb E_t(T-m_t)^2\le C_0/R .               \tag{2}
$$
事实上左端至多为 $\mathbb E_t(|\overline s_B|-m_t)^2$，用条件二次均方根大于等于条件均值。在任意无限体积平移遍历分量 $\nu$，由[球面分类](../continuity/sphere.md)有 $|\nu(s_0)|=m_t$。再由[遍历态高斯支配式 (2)](../continuity/ergodic.md)，
$$
   \mathbb E_\nu(|\overline s_B|-m_t)^2
     \le\mathbb E_\nu|\overline s_B-\nu(s_0)|^2
     \le \frac{N}{tV^2}\sum_{x,y\in B}L^{-1}(x,y)\le C_1/R
$$
其中 $L$ 为正格点 Laplace 算子，最后用三维格林核的 $C/(1+|x-y|)$ 界。先固定 $R$，若任意大的环面还违反 $C_0=2C_1$ 的界，取逆温收敛的局部弱极限。极限为相应温度的平移不变 Gibbs 态，$m_t$ 连续，按遍历分量积分即矛盾。这里仅对局部函数 $|\overline s_B|$ 及其平方取极限，无需把条件核视为局部。

取 $K\ge1$ 使 $\Pr(\sqrt R|T-m_t|>K)\le1/4$。均值方程的左边随 $c_t$ 严格下降，在 $m_t\pm(K+1)/\sqrt R$ 两端异号，所以
$$
       |c_t-m_t|\le(K+1)/\sqrt R,\qquad
       d_t\ge d_*=\tfrac34\operatorname{sech}^2(2K+1)>0 .          \tag{3}
$$

另一方面，给定 $p$，每一轴非对角二点非负，故 $1/V\le T^2\le1$。展开 $T^2$ 时，同点和相邻点的贡献合计至多 $7/V$，因为在每个有序点对上各轴之和至多一。对其余项用[逐源增益式 (8)](quantile.md)取两端同时为源，有
$$
             \partial_t T\ge H(t)\left(T-\frac7{VT}\right)
                         \ge H(t)(T-7/\sqrt V) .                    \tag{4}
$$
这一步的导数只对给定记录后的符号条件律作用。

## 三　同温两组之间的温度响应

有限体积中 $T$ 随温度光滑，$c_t$ 由隐函数定理可微。将定义式求导，得到精确等式
$$
  \begin{aligned}
    0&=\operatorname{Cov}_t(U,\psi_t)
       +\sqrt R\ \mathbb E_t[(1-\psi_t^2)(\partial_t T-c_t')],\\
    \frac{D(t)}{2d_t}
       &=\sqrt R\left(
          \frac{\mathbb E_t[(1-\psi_t^2)\partial_t T]}{d_t}
                    -c_t'\right).
  \end{aligned}                                                     \tag{5}
$$
这里 $D(t)=-2\operatorname{Cov}_t(U,\psi_t)$。由 (2)–(4)，第二行括号中的第一项至少为 $H(t)m_t-O_{N,J}(R^{-1/2})$。积分并在两端使用 (3)，得 (1)。不需要对无限体积磁化求导。

## 四　能量差须分布在多少个位置

令 $U_x$ 为以 $x$ 为最小顶点的单位立方体十二条棱上的内积之和除以四，故 $U=\sum_x U_x$。写
$$
       \mathcal V_n(t)=n^{-3}\operatorname{Var}_t U,\qquad
       \Delta_x(t)=\mathbb E_t[U_x\mid\text{下组}]
                              -\mathbb E_t[U_x\mid\text{上组}] .
$$
有有限体积界
$$
   \operatorname{Var}_t\Big(\sum_x v_x U_x\Big)
       \le \mathcal V_n(t)\sum_x v_x^2,\qquad
   \int_a^b\sum_x\Delta_x(t)^2\,dt\le24 .                           \tag{6}
$$
第一式对任意实权成立。事实上把中心化立方体能量在垂直于第一轴的第 $j$ 层作横向 Fourier 和，记为 $A_j(k')$。对 $1\le r\le n/2$，在第一坐标 $(r+1)/2$ 的面反射把第零层立方体送至第 $r$ 层。第零层的支撑在反射半环面内，允许接触整数镜面。因此
$\mathbb E_t[\overline{A_0(k')}A_r(k')]\ge0$。
整数镜面用条件于两面自旋后的两侧独立，半整数镜面用跨面核 $e^{t s\cdot s'}$ 的非负幂展开。余下距离用共轭和平移。故固定 $k'$ 后能量结构因子在第一动量等于零时取最大。再对其余两轴重复，最大值就是 $\mathcal V_n(t)$。Parseval 得第一式。

利用 $\Delta_x=-2\operatorname{Cov}_t(U_x,\psi_t)$ 及 $|\psi_t|\le1$，取权的欧氏对偶，得 $\sum_x\Delta_x^2\le4\mathcal V_n(t)$。积分 $\mathcal V_n$ 得两端平均每点能量之差，至多六。由此得第二式。

所以任意选取随温度变化的可测位置集 $S_t$，对 (1) 左端删去这些立方体，误差至多
$$
             \frac{\sqrt{6}}{d_*}
                      \left(\int_a^b |S_t|\,dt\right)^{1/2}.        \tag{7}
$$
允许按 $|\Delta_x|$ 从大到小挑选。这就排除了由 $o(R)$ 个位置单独产生 (1) 的正主项。这里的删除只在计算总能量差时实行，Gibbs 权重不改。

在尚未控制的位置上，(6) 只给平方和，不能控制带符号的总和。若能沿某列尺度使剩余部分在 (1) 中的积分为 $o(\sqrt R)$，就可排除该对温度的重入。
