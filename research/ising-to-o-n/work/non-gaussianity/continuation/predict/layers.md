# 空层和全访层的严格配分差

**研究推导，待复核。** 这是一条有限盒引理。它服务于[只报访问集合的检验](sets.md)，不使用临界假设。把自旋的长度也放进层转移。未访问点的长度恒为一，至少访问一次的点有机会留下严格小于一的长度。在竖边展开里只给某个高偶次改权，这两种情形对改权的响应可一致分开。给相邻层配上互逆的改权即可比较交替叠放和各自叠放的配分。

## 两类层

固定 $N\ge2$、$\kappa=N/2$ 和 $\beta>0$。底面 $V=[1,L]^2\cap\mathbb Z^2$，竖向有 $L$ 层，$L\ge4$ 为偶数，竖向周期，横向自由。层型记为 $0,1$。每种层型有一份非零有限正测度，先选本层辅助资料，再独立选各点的 $B_x\in[0,1]$ 和独立均匀单位球面方向 $s_x$，记 $v_x=\sqrt{B_x}s_x$。对层型 $0$，$B_x=1$。对层型 $1$，给定本层辅助资料后各点
$$
                 B_x\sim{\rm Beta}(\kappa,m_x),\qquad m_x\ge1 .
$$
辅助资料可在本层内任意耦合这些参数。各层从相应测度独立取值，最后以全圆柱上各边 $e^{\beta v_x\cdot v_y}$ 的乘积加权。令 $Z_{aa}$ 为全用层型 $a$ 的配分，$Z_{01}, Z_{10}$ 为上下交替的配分，起始层分别取 $0,1$。同一层型在各高度的测度相同，允许随 $L$ 改变。

存在只依赖 $N,\beta$ 的 $c>0$ 使
$$
                Z_{01} Z_{10}\le
                       e^{-c L^3}Z_{00} Z_{11}.                     \tag{1}
$$
若竖向也用自由边界，右端多乘 $e^{4\beta L^2}$ 即可。以下只证周期式。

## 在竖边上只选一项

令 $r$ 为正整数，$w=\beta^{2r}/(2r)!$。在竖边中把次数 $2r$ 的整项乘以 $e^t$，所得核为
$$
       K_t(v,u)=e^{\beta v\cdot u}
                   +(e^t-1)w(v\cdot u)^{2r}.
$$
取 $w\le1$，$|t|\le t_0$ 足够小，只依赖 $\beta$，使该核在两单位闭球上的值始终位于 $[e^{-\beta}/2,2e^\beta]$。记对全部竖边做此修改后的同型配分为 $Z_{aa}(t)$。有常数 $c_0,C_1>0$，与 $r,L$ 和层测度无关，满足
$$
 \begin{aligned}
  \frac1{L^3}\partial_t\log Z_{00}(t)&\ge c_0 w q_r,\\
  \frac1{L^3}\partial_t\log Z_{11}(t)&\le C_1 w q_r
                                  \left(\frac{\kappa}{\kappa+r}\right)^2,
 \qquad
       q_r=\int(s\cdot s')^{2r}\,d\sigma(s)d\sigma(s')>0 .           \tag{2}
 \end{aligned}
$$
确实逐边微分。在这条竖边两端，给定全部层辅助资料和其余点变量。有关的至多十一条边的因子上下都有统一正界，故这两点的条件律相对它们的先验乘积有相同类型的界。对数导数为
$e^t w(v\cdot u)^{2r}/K_t(v,u)$。在先验下积分，方向给 $q_r$，每个全访点还给
$\mathbb E B^r=(\kappa)_r/(\kappa+m_x)_r\le\kappa/(\kappa+r)$。
这证明 (2)，不需要给定方向的余下场是铁磁场。

先选定 $r$ 使第二式的系数至多第一式的一半。于是
$$
            Z_{00}(-t_0)Z_{11}(t_0)
                    \le e^{-c L^3}Z_{00}(0)Z_{11}(0)                \tag{3}
$$
其中 $c=t_0c_0wq_r/2$。这里的常数可以很小，后续只需固定的严格正值。

## 交替配分不变

把核写成张量内积。在实 Hilbert 直和 $\bigoplus_{j\ge0}(\mathbb R^N)^{\otimes j}$ 中置
$$
       \psi_t(v)=\left(
       e^{(t/2)\mathbf1_{\{j=2r\}}}
            \sqrt{\beta^j/j!}\ v^{\otimes j}\right)_{j\ge0},
       \qquad \Psi_t(\mathbf v)=\bigotimes_{x\in V}\psi_t(v_x).
$$
于是 $\langle\psi_s(v),\psi_t(u)\rangle=K_{(s+t)/2}(v,u)$。以 $\lambda_a$ 表示本层积分测度，已乘所有层内边的权。定义正迹类算子
$$
       A_a(t)=\int \Psi_t(\mathbf v)\otimes\Psi_t(\mathbf v)
                                                   \,d\lambda_a .
$$
这里外积表示秩一算子，迹有限因为层固定时范数有界。将一圈算子的迹逐项展开，
$$
 Z_{aa}(t)=\operatorname{tr}A_a(t)^L,\qquad
 Z_{01}=Z_{10}=
        \operatorname{tr}\big[(A_0(-t_0)A_1(t_0))^{L/2}\big].
$$
后式每条竖边两端改权正好相消。用迹的 Schatten Hölder 不等式，给 $L$ 个因子都取 $L$ 范数，后一迹至多为
$\sqrt{Z_{00}(-t_0)Z_{11}(t_0)}$。合并 (3) 即得 (1)。删去接缝边时每个配分只改变 $e^{\pm\beta L^2}$ 倍，故得自由边界版本。
