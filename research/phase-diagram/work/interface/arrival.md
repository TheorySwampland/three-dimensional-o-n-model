# 任意外角的两点亏损与反向接到已有的一枚源上

**研究推导，待复核。** 在[任意外角的正弦向量](../../../ising-to-o-n/work/ising-ii/chirality.md)中，用同一张重数表上的全正有源定向数作 Cauchy 的权。从一枚内源反向插入另一条路。给定已有图时，每步的额外因子不超过一，还可保留插完以后另一列走到外界的概率。全正参考记录上的总路权至多为起点磁化。因此任意临界 XY 异态都要求在下面明确的一份有源重数律下，同一总路权的均值从趋零变为趋于无穷。

## 电荷和重数

取任意有限连通无自环铁磁 XY 图，有非空固定外部，$x,y$ 是两个不同内点。只留接触内部的边，强度 $J_e>0$，令 $t_e=J_e/2$。把所有外点并作一个 $b$，保留各外边的编号及原来的有向相位 $\tau_e$。写 $+$ 为外角全零，$\tau$ 为指定外角，配分为 $Z_+,Z_\tau$。设
$$
   G_{xy}=\langle s_x\cdot s_y\rangle_+,\quad
   D_{xy}=G_{xy}-\langle s_x\cdot s_y\rangle_\tau,\quad
   m_i=G_{ib}.
$$
对无向副本重数表 $n$，给各底边的副本编号。$N_n(p)$ 是净流出量为整数荷 $p$ 的定向数。定义
$$
    I_n^\tau(p)=\sum_{\sigma:\,\partial\sigma=p}
          e^{\mathrm i\Phi(\sigma)},\qquad
    \Phi(\sigma)=\tfrac12\sum_{e\text{ 外边}}\tau_e\sum_{a\in e}\sigma_a,
         \qquad w(n)=\prod_e t_e^{n_e}/n_e! .
$$
边相位的符号取成使一列的外角是实际外角的一半。具体地，在从内到外的箭头方向取正号且指数为起点角减终点角时取 $\tau_e$ 为原外角的负值。统一反号不影响以下估计。定义
$$
              \nu_y^\tau(n)=
           \frac{w(n)|I_n^\tau(y-b)|^2}{Z_+ Z_\tau m_y}.
$$
这是概率，且
$$
       Z_+ Z_\tau D_{xy}
              =2\sum_n w(n)|\operatorname{Im}I_n^\tau(x-y)|^2 .
                                                                    \tag{1}
$$
事实上两份物理自旋分别取角 $\alpha-\delta,\alpha+\delta$，外部的 $\alpha,\delta$ 一起等于所给角的一半。边因子展开为 $\exp(2J_e\cos\nabla_e\alpha\cos\nabla_e\delta)$，每列每个余弦按两个方向求和。插入 $e^{\mathrm i(\alpha_y-\delta_y)}$ 时即得概率的归一化，插入 $2\sin(\alpha_x-\alpha_y)\sin(\delta_x-\delta_y)$ 时得 (1)。由于只在内点积分，合并外点仅为净流出量的记法。若 $\tau=0$，$I_n^0=N_n$，记相应概率为 $\nu_y^+$。

## 接长的代价

令 $\gamma$ 遍历从 $x$ 首次走到 $b$ 且不经过 $y$ 的路，允许重复点、边，写 $k_i$ 为 $\gamma$ 在内点 $i$ 的出发次数。$n+\gamma$ 是在 $n$ 上加上这条路的重数。设 $N_n(y-b)>0$，定义
$$
 \begin{aligned}
  d_i&=\tfrac12\left(\sum_{e\ni i}n_e+\mathbf1_{i=y}\right)
                                         \qquad(i\ne b),\\
  R_\gamma(n)&=\frac{N_{n+\gamma}(x-y)}{N_n(y-b)}
                       \prod_{i\ne b}\frac{d_i!}{(d_i+k_i)!},\\
  W_x(n)&=\sum_\gamma \left(\prod_{e\in\gamma}t_e\right)R_\gamma(n).
 \end{aligned}                                                       \tag{2}
$$
$W_x$ 略去了固定的 $y$。按[一条路的接长因子 (1)–(2)](insert.md#记号和接长因子)，$0<R_\gamma(n)\le1$。具体地，先把原有的源写成 $y-b$，从 $b$ 向着 $x$ 倒读 $\gamma$。在当前的表 $n'$ 从 $u$ 添一步到 $v$，把 $y-u$ 换成 $y-v$ 时，右边因子乘
$$
     \frac{1+P_{n'}^{yu}(v)}{1+h_v(n';y,u)} .
$$
$P_{n'}^{yu}(v)$ 是均匀定向、逐点均匀配对时开迹到过 $v$ 的概率，$h_v$ 是补外腿后的半度。这里在 $b$ 也可作配对以计算接长因子，不改变定向数。半度零时访问概率零，半度正时分子至多二。最后把所有定向反号，不改计数。还可用 $R_\gamma\le 2^{|\gamma|}/\prod k_i!$，有限图上各总和有限。

对 $N_m(x-y)>0$ 的表 $m$，按 $x-y$ 的均匀定向作配对。记 $f(m)$ 为从 $x$ 出发在连接到 $y$ 的外腿前，**到达 $b$ 比首次访问 $y$ 更早**的概率。只需在 $b,y$ 以外的内点作均匀配对。设
$$
       W_x^*(n)=\sum_\gamma \left(\prod_{e\in\gamma}t_e\right)
                              R_\gamma(n) f(n+\gamma).
$$
则有
$$
 \boxed{\quad
   0\le D_{xy}\le 2m_y\,\mathbb E_{\nu_y^\tau} W_x^*
                     \le 2m_y\,\mathbb E_{\nu_y^\tau} W_x,\qquad
   \mathbb E_{\nu_y^+} W_x\le m_x .
       \quad}                                                       \tag{3}
$$

## 首次到达的计重

固定原表 $m$。对 $I_m^\tau(x-y)$ 中每种定向，从 $x$ 按配对走到首次到达 $y$ 或 $b$。若先到 $y$，剩下的图散度为零，反转剩余图的定向使相位变号，因而这部分没有虚部。若先到 $b$，剩下的图 $n=m-\gamma$ 散度为 $b-y$。保留本次所用的副本编号，在每个 $b,y$ 之外的点，接成指定路径的配对概率给出阶乘比 $d_i!/(d_i+k_i)!$。起点 $x$ 附一枚固定入腿，故在 $x$ 也恰好如此，$y$ 没有访问。每次走底边都选择一个尚未用过的副本，所以给定 $m,\gamma$ 的计数系数是
$$
    C(m,\gamma)=
         \frac{\prod_e m_e!}{\prod_e n_e!}
                           \prod_{i\ne b}\frac{d_i!}{(d_i+k_i)!}.
$$
不相容取零。走过的路只在末边读出半个外角。因此
$$
 \begin{aligned}
   \operatorname{Im} I_m^\tau(x-y)
      &=\sum_\gamma C(m,\gamma)
                \operatorname{Im}\left(e^{\mathrm i\Phi(\gamma)}
                                            I_n^\tau(b-y)\right),\\
   N_m(x-y) f(m)&=\sum_\gamma C(m,\gamma)N_n(y-b).
 \end{aligned}
$$
对第一行用第二行的各项作带权 Cauchy。因为 $|I_n^\tau(b-y)|=|I_n^\tau(y-b)|$，得到
$$
    |\operatorname{Im}I_m^\tau(x-y)|^2
        \le N_m(x-y)f(m)\sum_\gamma C(m,\gamma)
                  \frac{|I_n^\tau(y-b)|^2}{N_n(y-b)} .
$$
乘 $w(m)$，用 $w(m)C(m,\gamma)=w(n)\prod_{e\in\gamma}t_e
\prod_i d_i!/(d_i+k_i)!$，求和后由 (1) 得 (3) 的前两项上界。

在全正图上，$m$ 按 $w(m) N_m(x-y)^2/(Z_+^2 G_{xy})$ 抽取。用刚才的定向计数行可知
$$
           m_y\mathbb E_{\nu_y^+} W_x
                 =G_{xy}\mathbb E f(m),\qquad
           m_y\mathbb E_{\nu_y^+} W_x^*
                 =G_{xy}\mathbb E f(m)^2 .
$$
$f(m)$ 至多是开迹在连接外腿前访问 $b$ 的概率。后者是 $N_m(x+y-2b)/N_m(x-y)$，按[固定表的单迹公式](insert.md#记号和接长因子)。把两列的荷 $x-y$ 和 $x+y-2b$ 合回两份物理流，得到 $G_{xy}\mathbb E f(m)\le m_x m_y$。这就证明了 (3)。

## 必须增长的局部试验

三维最近邻 XY，取 $0<\beta\le\beta_c$，固定任意 Gibbs 态 $\eta$，在 $Q_R$ 外按它取外角 $\tau$，内部先用 (3)。若 $\eta\ne\pi$，能取固定邻边 $x,y$ 使 $D_{xy}$ 对 $\tau$ 的平均趋于严格正值，见[最近邻恢复](../../../ising-to-o-n/work/continuity/state.md)。而 $m_x,m_y\to0$。所以这时
$$
    \mathbb E_{\tau\sim\eta}\mathbb E_{\nu_y^\tau} W_x^*
                         \ge c_\eta/m_y ,\qquad
    \frac{\mathbb E_{\tau\sim\eta}\mathbb E_{\nu_y^\tau} W_x}
         {\mathbb E_{\nu_y^+} W_x}
                         \ge c_\eta/(m_x m_y).
$$
由[正边界幂界](stiffness.md#结论)，后式至少为 $c_\eta R^{\delta+\sigma}$。对于每张 $n$，读到的 $W_x,W_x^*$ 与 $\tau$ 无关，只换了重数表的抽样律。这里没有控制这种换律造成的增长。它不同于[径向的配分比判据](../../../ising-to-o-n/work/lee/phase/exterior.md)，不在路径上反复指定连续半径。
