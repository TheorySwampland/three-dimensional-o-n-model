# Q1　真实振幅排名靠前的样本必须损失多少能量

固定 $N\ge3$。使用零场偶环面，边长 $n$，体积 $V$。记
$$
 U=\sum_{ij\ {\rm 无向近邻}}s_i\cdot s_j,\qquad p_i=Y_i^2,\qquad
 F_\beta(p)=\mathbb E_\beta\!\left[
         \left(V^{-1}\sum_i Y_i\right)^2\ \middle|\ p\right].
$$
$U$ 取指数中 $\beta$ 的系数，未除以体积。$F_\beta$ 只需在给定振幅的零场符号 Ising 模型中计算。它随每个振幅及显式逆温非降。按 $F_\beta$ 对真实样本从大到小排名，令 $A_\beta(z)$ 表示排名在前 $z$ 比例的事件，$0<z<1$。定义亏损
$$
    D_n(\beta,z)=\mathbb E_\beta[U\mid A_\beta(z)^c]
                            -\mathbb E_\beta[U\mid A_\beta(z)] .     \tag{1}
$$
两份条件均值都在同一个物理温度下计算。

## 一　结论

令 $Q_N(z)$ 为球面均匀方向单轴平方的上分位数，即
$$
    z=\int_{Q_N(z)}^1
        \frac{u^{-1/2}(1-u)^{(N-3)/2}}
                       {\mathrm B(1/2,(N-1)/2)}\,du .
$$
每个闭区间 $I=[l,r]\subset(0,1)$，$l<r$，记
$$
       w_N(I)=\int_l^r z(1-z)(-\log Q_N)'(z)\,dz .
$$
若 $[a,b]$ 上 $m_t=m_*(t)$ 始终正，且 $m_a>m_b$，则
$$
 \boxed{\quad
 \liminf_{n\to\infty}\int_a^b\sup_{z\in I}(D_n(t,z))_+\,dt
         \ \ge\ \frac{2|I|}{w_N(I)}\log\frac{m_a}{m_b}.
 \quad}                                                             \tag{2}
$$
特别地，令 $s=2/(N-1)$。存在 $c_N>0$，使得对 $0<\epsilon\le1/4$，
$$
 \boxed{\quad
 \liminf_{n\to\infty}
    \int_a^b\sup_{\epsilon\le z\le2\epsilon}(D_n(t,z))_+\,dt
       \ \ge\ c_N \epsilon^{-s}\log\frac{m_a}{m_b}.
 \quad}                                                             \tag{3}
$$
每个固定 $\epsilon$ 都先送体积趋于无穷。这是对**真实温度变化**的要求，完全不涉及未知的记录耦合或振幅流。

若从有序 $\alpha$ 走到无序 $\theta>\alpha$，则对每个固定 $I$，式 (2) 左端把积分区间换为 $[\alpha,\theta]$ 后必为正无穷。更精确地，在从 $\alpha$ 到本有序分支右端的任一列连续减半区间上，式 (3) 都要求至少 $c_N\epsilon^{-s}\log 2$ 的亏损。允许目标本身仍有无穷磁化率。

## 二　有限体积的分位数演化

记 $u_t(z)$ 为 $F_t$ 的上分位数，事件为 $\{F_t\ge u_t(z)\}$。有限图上 $F_t$ 的分布没有原子。事实上 $F_t$ 在闭方体光滑，任一偏导至少 $1/V^2$，只需在[单点响应](balance.md#三权可从响应点本身的振幅中分离)中保留该点的对角项。真实 $p$ 在开方体上有严格正的连续密度，故分布在其支撑区间内严格递增。$u_t(z)$ 在 $t,z$ 上连续，$0<z<1$ 时为正。

为了避免对分位数反函数求导，令
$$
        T_z(t)=\int_0^z\log u_t(v)\,dv
         =\min_{c\in\mathbb R}
               \left\{ zc+\mathbb E_t[(\log F_t-c)_+]\right\}.       \tag{4}
$$
唯一的极小点是 $c=\log u_t(z)$，对 $c$ 求导或作分层积分即得。在固定体积、紧温区及固定 $z$ 上，极小点留在有限区间。先将 $c$ 固定，在正部有贡献的区域 $F_t$ 离零有正距离。等号集零测且导数连续有界。故右侧目标对 $t$ 的偏导存在并在极小点附近连续。分别以两温度的极小点作对方的试点夹住差商，得
$$
   T_z'(t)=\mathbb E_t[\mathbf1_{A_t(z)}\partial_t\log F_t(p)]
         +\operatorname{Cov}_t(U,(\log F_t-\log u_t(z))_+).
$$
第一项只对给定振幅的条件符号模型求导。它非负，且随 $z$ 增加。写 $L_I=T_r-T_l$，两式相减，得
$$
  L_I'(t)=
   \mathbb E_t\!\left[
     \mathbf1_{A_t(r)\setminus A_t(l)}\partial_t\log F_t(p)\right]
   -\int_l^r D_n(t,z)z(1-z)\,d[-\log u_t(z)] .                       \tag{5}
$$
第二项的符号来自
$\operatorname{Cov}_t(U,\mathbf1_{A_t(z)})=-z(1-z)D_n(t,z)$。
先在两对数阈值之间对水平集指示函数积分，再改为分位数变量，得到上述 Stieltjes 积分。令 $w_n(t,I)$ 为式 (5) 积分中将 $D_n$ 换成一的值。因而
$$
    L_I(a)-L_I(b)\le
       \sup_{t\in[a,b]} w_n(t,I)
           \int_a^b\sup_{z\in I}(D_n(t,z))_+\,dt .                  \tag{6}
$$

## 三　有序区上的一致分位数极限

对任意紧有序区间 $[a,b]$，
$$
   \sup_{t\in[a,b],\,z\in I}
              |u_t(z)-m_t^2 Q_N(z)|\longrightarrow0.                \tag{7}
$$
先取任意序列 $t_n\to t$。记 $a_t$ 为沿 $Y$ 的纯态中的纵横平方差，$d_t=(1-a_t)/N$。由[闭环式 (2)、(4)、(5)](loop.md)及各轴同一方向的联合收敛，
$$
   \left(\overline Y^2,V^{-1}\sum_i p_i\right)
        \Longrightarrow (m_t^2 e_Y^2,\ d_t+a_t e_Y^2),\qquad
                 a_t\ge m_t^4>0 .
$$
这里 $e_Y$ 是随机均匀单位向量的一条坐标。第二项的极限也可由各轴平方差加上平方和恒等于一得到。故 $\overline Y^2$ 与
$m_t^2(V^{-1}\sum_i p_i-d_t)/a_t$ 之差在均方下趋零。条件期望 $F_{t_n}$ 的均方预测误差更小，从而 $F_{t_n}$ 也趋于上述第一项的分布。因极限分布无原子且在支撑内部严格递增，此收敛允许分位参数同时沿任意 $z_n\to z\in I$ 变化。再用磁化连续性及紧性即证 (7)。

在 (7) 内可取对数，故 $L_I(a)-L_I(b)\to 2|I|\log(m_a/m_b)$。对 $w_n(t,I)$ 作 Stieltjes 分部积分，常数项 $-\log m_t^2$ 消去，得一致极限 $w_N(I)$。代回 (6) 得 (2)。

在 $z\downarrow0$ 时，$1-Q_N(z)\asymp_N z^s$，$-Q_N'(z)\asymp_N z^{s-1}$，均由密度直接计算。故
$w_N([\epsilon,2\epsilon])\asymp_N\epsilon^{1+s}$，得到 (3)。若重入，沿原分支内部取 $b$ 趋向右端，使 $m_b\to0$。被积函数在更大温区仍非负，故同一固定 $I$ 上有发散结论。

## 四　无需搜索最坏的分位数

可以用一个显式的软筛选代替上确界。给定样本，以概率
$$
  P_I(p)=\left[
       \frac{\log F_t(p)-\log u_t(r)}
            {\log u_t(l)-\log u_t(r)}
                   \right]_{[0,1]}
$$
保留，其中方括号表示截到单位区间，$F_t=0$ 时取零。记 $p_I=\mathbb E_t P_I\in[l,r]$，以及
$$
      D_n^I(t)=\mathbb E_t[U\mid\text{未保留}]
                       -\mathbb E_t[U\mid\text{保留}].
$$
则 (5) 的积分恰为
$$
       D_n^I(t)\,p_I(1-p_I)
                        [\log u_t(l)-\log u_t(r)] .
$$
所以对 $I=[\epsilon,2\epsilon]$，(3) 的左端可换成
$\liminf_n\int_a^b (D_n^I(t))_+\,dt$，只改常数。确实 $p_I\le2\epsilon$，而对固定 $\epsilon$ 先取体积极限，方括号按 (7) 一致趋于
$\log Q_N(\epsilon)-\log Q_N(2\epsilon)\le C_N\epsilon^s$。


## 五　固定振幅时不能丢掉的严格增益

实际上式 (2)、(3) 和第四节的软筛选版都可作如下加强。置
$$
       H(t)=\frac{12}{\sinh(12t)},\qquad
       B(a,b)=\log(m_a/m_b)+\int_a^b H(t)\,dt .
$$
将右边的 $\log(m_a/m_b)$ 换成 $B(a,b)$，只要求 $B(a,b)>0$ 和整段有序。这里的增益逐份环境成立。

具体地，固定 $r_i=\sqrt{p_i}$，记零场符号矩为 $G_A=\langle\prod_{i\in A}\sigma_i\rangle$。对任意无相邻点的子集 $S\subset A$，
$$
                      \partial_t G_A\ge |S|H(t)G_A .                \tag{8}
$$
为证此式，只变 $i\in A$ 处振幅 $x$。符号配分记为 $Z(x)$，其余各振幅保持固定。$G_A(0)=0$。由[双副本展开](trim.md#二单点响应在小振幅处至少消失一次)，
$Z(x)^2G_A'(x)$ 是非负系数幂级数，因为求导只给出六个非负权的符号单项式协方差。另一方面先和掉 $\sigma_i$，$Z(x)$ 是 $\cosh(ux)$ 的正混合，$0\le u\le 6t$。对 $0\le x\le y$，比值 $\cosh(ux)/\cosh(uy)$ 随 $u$ 非增。因此
$$
 G_A(y)\le G_A'(y)\int_0^y\frac{Z(y)^2}{Z(x)^2}\,dx
        \le G_A'(y)\frac{\sinh(12ty)}{12t}.
$$
取 $y=r_i\le1$，得 $r_i\partial_{r_i} G_A\ge t H(t)G_A$，零振幅由连续性处理。左端正好是 $t\partial_t G_A$ 中与 $i$ 相接的边贡献。对 $S$ 求和无重复，其余逐边非负，证毕。

在 $F_t$ 中展开两点和。相同点或相邻点合计至多 $7/V$，其它两点可同入 $S$，故
$$
          \partial_t F_t\ge 2H(t)(F_t-7/V).
$$
由 (7)，式 (5) 第一项在整个紧有序区间至少为
$2|I|H(t)(1-o(1))$。积分后即得所称加强，包括软筛选版。

筛选后全自旋律相对于原律的相对熵至多 $\log(1/\epsilon)$，因为密度至多 $1/\epsilon$。一旦 $B(a,b)>0$，所需的总能量亏损却至少按 $\epsilon^{-s}$ 增长。这里只能比较这两个量的增长阶，不能由熵小直接推出矛盾，因 $U$ 是广延量。排除重入的一个充分条件是，在每个候选温区 $[\alpha,\theta]$ 对某一固定 $I$，软筛选正亏损的积分沿一列体积有界。
