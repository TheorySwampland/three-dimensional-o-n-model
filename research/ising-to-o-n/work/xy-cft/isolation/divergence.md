# 白噪声报告上的空间积分与高斯散度

**研究推导，待复核。** 固定三维自由 XY 在 $\beta_\chi$ 的一份非高斯共形候选，$1<2\Delta<3/2$，[标准柱曲率](../../os/vector/twist.md)一致有界。令 $\alpha=3/2-\Delta$。本页将能量三以上的普通局部测试在空间积分后投到完整白噪声表。关键是先把每个非恒定的局部高斯分子写成一个散度，**在散度之前作空间积分**。平方和因此多出半径的 $3/2$ 次幂。

## 格胞结论

以[磁点分子](numerator.md#一只固定小球)中的 $W_i=\Phi^{j(i)}(h_i)+\xi_i$ 观测，允许任意多格胞。给 $\chi\in C_c^\infty(B_{1/32})$，一次导数及自身绝对值不超过固定常数。取 $p>2$，$H$ 支在单位球内，内部 $O(2)$ 不变，$[H]$ 在径向能量 $[0,3]$ 上的投影为零。记
$$
       c(H)=\int k_H(z)dz,\qquad
          N_\chi=\sum_i \Phi^{j(i)}(\chi h_i)\,\xi_i .
$$
$k_H$ 见[一次接触核 (1)–(3)](contact.md#真场上的核)。$N_\chi$ 是将信号振幅乘 $1+u\chi$ 的一阶高斯得分在给出真信号时的表示。设 $\Pi$ 为给定全部 $W$ 的条件平均。对 $d\le s<1/64$ 有
$$
      \boxed{\begin{aligned}
          \|\Pi N_\chi\|_2&\le C,\\
          \left\|\Pi\left(s^{-3}\int \chi(x)H_{s,x}\,dx
                                     -c(H)N_\chi\right)\right\|_2
                         &\le C_p s^\eta\|H\|_p
      \end{aligned}}                                                \tag{1}
$$
其中 $\eta>0$。上界与格数和格宽均无关，$H_{s,x}$ 表伸缩平移。

## 同一盒内的全部分子

在整个 $x$ 积分中固定 $I,\mathscr V$，仍给出 $B_1^c$ 的全部真场。取 $\rho=4$，用[放大分子](numerator.md#一只固定小球) $L$。令 $h(y)$ 为 $W_I$ 对 $\gamma$ 的条件密度，$\delta_\gamma A=\sum_i(y_i-\partial_i)A_i$。由[放大后撤回 (3)](polish.md#高斯次数与放大精度)，可取 $\|\cdot\|_*$ 中的权 $H_0$ 使
$$
    \left\|\frac{T_{1/\rho}Q}{h}(W_I)\right\|_2\le C\|Q\|_*,
    \qquad
    \left\|\frac{T_{1/\rho}\delta_\gamma A}{h}(W_I)\right\|_2
                                             \le C\|A\|_* .          \tag{2}
$$
第二式只需 $\delta_\gamma$ 在 Hermite 多项式上定义，组合算子按连续性延拓。确实 $T_{1/\rho}\delta_\gamma=\rho^{-1}\delta_\gamma T_{1/\rho}$，预留的高斯平均吸收散度。$(T_{1/\rho}L(F)/h)(W_I)$ 即仅含真场的 $F$ 给定 $\mathscr V,W_I$ 的条件平均。

定义向量
$$
      B^\chi_i=\int h_i(z)\chi(z) B_{j(i)}(z)\,dz
                      =L\big(\Phi^{j(i)}(\chi h_i)\big),\quad i\in I ,
$$
由[磁点分子 (3)–(4)](numerator.md#磁点)及 Bessel 有 $\|B^\chi\|_*\le C$。由于
$(y_i-\partial_i)e^{y\cdot m-|m|^2/2}=(y_i-m_i)e^{y\cdot m-|m|^2/2}$，有
$$
        \frac{T_{1/\rho}(\rho\delta_\gamma B^\chi)}{h}(W_I)
                         =\mathbb E[N_\chi\mid\mathscr V,W_I].
$$
(2) 已给 (1) 首式。

## 从最近坐标取一枚散度

令 $\|H\|_p=1$。取小固定二进半径 $r_0$，对每个 $|x|<1/32$，以 $x$ 为心把中心距离小于 $2r_0$ 的坐标分成壳 $J_r$，$r$ 从 $r_0$ 二进下降到 $r_*\in[8s,16s)$。最后一壳含距 $x$ 小于 $2r_*$ 的全部坐标。$s$ 充分小才须此安排。每个 $L(H_{s,x})$ 的 Hermite 展开中，不用上述坐标的部分记为 $Q_\infty(x)$。由[最外层估计](numerator.md#扣掉最低奇层)，用能量 $\sigma>3$ 代该处奇能量，有
$$
                 \|Q_\infty(x)\|_*\le C s^\tau,\qquad
                            3<\tau<\sigma .
$$

其余单项式按出现的最近壳 $J_r$ 分组。记 $Q_r(x)$ 为该部分。令 $\mathcal N_r$ 为本壳总 Hermite 次数，对其中至少一次的部分定义
$$
           A_{r,i}(x)=\mathbf1_{\{i\in J_r\}}\,
                       \partial_i\mathcal N_r^{-1}Q_r(x).
$$
则 $\delta_\gamma A_r=Q_r$，且 $\|A_r\|_*\le\|Q_r\|_*$，因在壳次数 $n\ge1$ 上平方范数恰乘 $1/n$。

* 若在中心距 $x$ 小于 $64r$ 的坐标中按重数至少出现两次，则这一部分满足
  $$
                  \|A_r^{(2)}(x)\|_*\le C r^{2\alpha}(s/r)^\tau .
  $$
  按[两近坐标的增幅](even.md#两枚最近的-hermite-坐标)，把这些信号放大 $r^{-\alpha}$，再用高斯平均撤回，得到 $r^{2\alpha}$。最近活跃壳之外才有信号，故可照[外部投影](numerator.md#扣掉最低奇层)保留 $(s/r)^\tau$。核心层直接用普通 $p$ 阶矩。

* 若仅出现一次，令 $J^+$ 表中心距 $x$ 至少 $64r$ 的内侧坐标。微分去掉的那次高斯坐标给出
  $$
                 A_{r,i}^{(1)}(x)=
                     \rho\mathbf1_{\{i\in J_r\}}L_{J^+}(H_{s,x}m_i) .
  $$
  定义 $D_{r,i}(x)=\rho\mathbf1_{\{i\in J_r\}}a_i(s,x)B_{j(i)}(x)$，其中
  $a_i(s,x)=\int h_i(z) k_H((z-x)/s)\,dz$。由[单近腿 (5)](contact.md#壳内一枚磁腿)
  $$
             \|A_r^{(1)}(x)-D_r(x)\|_*
                         \le C r^{3/2+\eta_1}(s/r)^\tau
  $$
  对某个 $\eta_1>0$ 成立。

对任意支在相同 $J_r(x)$ 的向量 $U(x)$，每个 $i$ 的积分只涉及体积至多 $C r^3$，故逐坐标 Cauchy 后求和得
$$
        \left\|\int\chi(x) U(x)\,dx\right\|_*^2
                      \le C r^3\int_{\operatorname{supp}\chi}
                                                   \|U(x)\|_*^2dx . \tag{3}
$$
这一坐标仅指向量输出的槽。$U_i(x)$ 的数值允许依赖其它全部 $y$ 及 $\mathscr V$。两部分应用 (3)，因 $2\alpha>3/2$、$\tau>3$，二进求和给
$$
          \left\|\sum_r\int\chi(x)(A_r(x)-D_r(x))\,dx\right\|_*
                                  \le C s^{3+\eta_2}                \tag{4}
$$
对某个 $\eta_2>0$。若先把散度作用完才求和，会丢失 (3) 的因子。

## 积去接触核

令 $g_j(x)=\chi(x) B_j(x)$，在 $B_{1/16}$ 外延为零。由[磁点 Hölder 界](numerator.md#磁点)，这是取值于同一 $\|\cdot\|_*$ 空间的紧支 Hölder 函数。取 $\delta>0$ 不超过其指数且小于 $\tau-3$。在空间 $L^2$ 中
$$
  \left\|\int k_H(u)g_j(\,\cdot-su)\,du
                      -c(H)g_j\right\|_{L^2(dx;\,*)}\le C s^\delta ,
$$
由[核的加权一阶矩 (3)](contact.md#真场上的核)及平移的二阶模直接得到。用 $h_i$ 作 Bessel 投影，乘回 $\rho s^3$ 后，这正给出
$$
            \left\|\sum_r\int\chi(x) D_r(x)\,dx
                             -\rho s^3 c(H)B^\chi\right\|_*
                              \le C s^{3+\delta} .                  \tag{5}
$$
其中原和只保留 $|x_i-x|<2r_0$。补全所添各项在 $z\in C_i$ 时必有 $|z-x|\ge r_0$，可由非负窗将其模上盖为
$\rho s^3\int h_i(z)\int_{|u|\ge r_0/s}|k_H(u)|\|g_{j(i)}(z-su)\|_*du\,dz$。
同一加权一阶矩、平移等距及 Bessel 仍给 (5) 的右端。

用 (2) 撤回 (4)、(5) 和 $Q_\infty$，再投影到原表，即得 (1)。所有积分先在有限格表的二阶空间进行，再用支配或 Hermite 级数收敛传递。较大的 $s$ 直接用普通二阶和 (1) 首式。
