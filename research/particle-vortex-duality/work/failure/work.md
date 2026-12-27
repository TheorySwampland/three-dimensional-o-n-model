# 静态磁源的短时开关功

**研究推导，待复核。** 在[交错荷](strand.md)的单侧连续 GG 中，以长度 $R$ 为单位。记 $K=R H$，$Q(a)=Q_R(a)$ 为时间零法向真磁通，$a$ 是实光滑紧支空间窗。固定实 $s$，置
$$
                         H_b=K+sQ(b).
$$
每个 $b$ 单独光滑紧支。[时间零磁通的型域界](../lattice/form.md#任意有限能量向量)使 $H_b$ 在 $\operatorname{Dom}K$ 自伴下有界，型域共同为 $\mathcal Q=\operatorname{Dom} K^{1/2}$。本页用真实时间演化，只在证明连续性时固定 $R$。可在全部整数扇区中计算。

## 只对梯度要求分离

取单位向量 $\psi\in\mathcal Q$，固定基线 $b$、时间 $t$，记
$$
 \begin{aligned}
     W(g)&=\langle e^{-itH_{b+g}}\psi,
                         H_b e^{-itH_{b+g}}\psi\rangle
                             -\langle\psi,H_b\psi\rangle,\\
     J_t(a;c)&=\langle e^{-itH_c}\psi,Q(a)e^{-itH_c}\psi\rangle
                             -\langle\psi,Q(a)\psi\rangle .
 \end{aligned}
$$
对时间 $t$ 内改用 $H_{b+g}$、两端按 $H_b$ 计能的实验，$W(g)$ 是所作的功。由于中间演化保持 $H_{b+g}$ 的期望，
$$
                            W(g)=-s J_t(g;b+g).
$$
若 $\psi$ 的 $H_b$ 平均能量离谱底至多 $\eta$，则每个 $W(g)\ge-\eta$。更一般地，可在共同约化的子空间中取谱底和相应向量。

令 $\Delta_h W(g)=W(g+h)-W(g)$。关键是
$$
 \boxed{\quad
  \operatorname{dist}(\operatorname{supp}\nabla h,
                      \operatorname{supp}\nabla l)>2|t|
       \quad\Longrightarrow\quad
                         \Delta_h\Delta_l W(g)=0
                                  \quad\text{对所有 }g .
        \quad}                                                     \tag{1}
$$
特别 $W(h+l)=W(h)+W(l)$。$h,l$ 的非零常值区可以重叠，梯度的相对位置才进入条件。下面的证明使用[真实流的强局域性](../lattice/wedgeall.md)、[实时间共同域](../lattice/fullmass.md)与[局部荷的旋转作用](../lattice/ward.md)，不用任何质量隙、选频假设或联动的外加热源。

### 逐个时间步的因果范围

对 $t>0$，先以步长 $d=t/m$ 作 Trotter 积。写 $\alpha_\tau$ 为 $K$ 的 Heisenberg 时间平移，单步作用取为
$$
               \beta_c=\operatorname{Ad}e^{idsQ(c)}\circ\alpha_d .
$$
时间零的全部 $Q(c)$ 强交换，故
$$
          (\beta_c^m-1)Q(a)
             =\sum_{\ell=0}^{m-1}\beta_c^\ell
                  \operatorname{Ad}e^{idsQ(c)}
                         \big(\alpha_d Q(a)-Q(a)\big).              \tag{2}
$$
按守恒，括号可用时间在 $[0,d]$ 中的空间向量流对 $\nabla a$ 的积分读取。严格地取时间 Gevrey 近似单位 $\varphi_\epsilon$，支在 $(-\epsilon,\epsilon)$，先把两端都作此平均，在右边就用
$\mathbf1_{[0,d]}*\varphi_\epsilon$。这是[带内守恒式](../lattice/real.md#从空板撤去到有限能带)在共同域上的测试；两端之差在每份能量型域向量上收敛，因为时间平移在该域强连续且固定 $R,a$ 的时间零场在该域连续到 Hilbert 空间。空间向量流用[光滑时间测试的界](../lattice/fullmass.md#两种线性场)延拓。故可先分割 $\nabla a$ 到充分小的空间片上，以每片线性场的酉群检验局域性，最后求和、去掉时间近似。不需要给瞬时空间向流单独指定自伴算子。

说明 (2) 每一片对 $c$ 的依赖。用一只空间球包住该片，将时空支撑在时间零面上的因果投影定义为各点 $(u,x)$ 的闭球 $\overline B(x,|u|)$ 之并。初始投影在该球向外扩 $d+\epsilon$ 的区域。一次 $\alpha_d$ 至多再扩 $d$。共轭 $e^{idsQ(c)}$ 时，可以把 $c$ 在投影的任意小邻域外截零，因为删去部分与原算子严格类空且时间零各荷对易。所用酉属于这份任意小扩大后的局部网，由[时间近似到时间零](../dopant/stripe.md#将正平顶的近基态移到原点)得到。所有操作都保持内部荷零。于是若 $c$ 在该投影的一个邻域内增加同一个常数，作用也不变，因这部分按同一局部荷公式只实施内部旋转。可以逐个生成元使用该结论，再将生成代数强闭包；并不要求整个因果投影代数已有时间片性质。

在固定 $m$ 时可把每次扩大取得任意小，故 (2) 的第 $\ell$ 项只读取该片周围 $(\ell+1)d$ 加任意小余量以内的 $c$，并消去这里的常量。若两个改动的梯度支撑相距严格大于 $2|t|$，令空间片、时间近似和所有余量充分小，则对每片总有一项改动在所需的整只球中为常量。故对参数 $c$，这两项的混合差分消失。若 $\nabla h$ 与 $\nabla a$ 距离严格大于 $|t|$，则每片都对 $c$ 增加 $h$ 不变。

### 回到真实演化

为把上一步传给 $J_t$，需要 Trotter 积下时间零场的期望收敛。这里给出能量的细节。设 $V(z)=e^{izQ(c)}$，$E(u)=\|K^{1/2}u\|^2$。对单位向量 $u\in\mathcal Q$，
$$
            E(V(z)u)^{1/2}
                      \le E(u)^{1/2}+ C_e\sqrt R\,|z|\,\|\nabla c\|_2 .
                                                                    \tag{3}
$$
由[时间零酉的共轭二阶差商](../lattice/form.md#通量窗的平方分割)，先在有界算子 $(1-e^{-\tau K})/\tau$ 上作二阶差分，再取 $\tau\downarrow0$，得 $V$ 保持 $\mathcal Q$，且 $E(V(z)u)$ 的中心二阶差分至多为 $2A$ 乘步长平方，$A=C_e^2R\|\nabla c\|_2^2$。这个函数可测，减 $Az^2$ 后中点凹，因而凹。零点的任一上支撑给出 $E(V(z)u)\le E(u)+p z+A z^2$，非负性使 $|p|\le 2\sqrt{A E(u)}$，即得 (3)。

因此每份离散演化对该固定向量有关于 $m$ 一致的能量上界。Trotter 积强收敛，由 $Q(a)$ 的型域至 Hilbert 空间的连续性和自伴性，在期望中相减分到两端即得收敛。$t<0$ 同理。综上，
$$
     \Delta_h\Delta_l J_t(a;c)=0,\qquad
     \Delta_l J_t(h;c)=\Delta_h J_t(l;c)=0
$$
在 (1) 的距离条件下成立，此行差分作用于 $c$。利用 $J_t$ 关于第一项的线性和 $W(g)=-sJ_t(g;b+g)$ 证明 (1)。

## 按数值切成薄层

设 $f$ 为实光滑紧支空间窗，固定整数 $m\ge1$，$\|f\|_{C^m}\le C_0$，无需支撑直径上界。给 $0<r\le1$ 及 $|t|\le c(C_0)r$。存在六个光滑实窗 $p_a$，支在 $\operatorname{supp}f$ 内，
$$
 \begin{split}
     &\|\nabla^l p_a\|_\infty\le C_{m,C_0} r^{1-l}
                                     \qquad (0\le l\le m),\\
     &\boxed{\qquad W(f)\le
                         \sum_{a=0}^5 W(p_a)+C_{C_0}\eta/r .\qquad} \tag{4}
 \end{split}
$$
$\eta$ 是 $\psi$ 超出 $H_b$ 谱底的能量上界。小窗的数目不随 $r$ 增长。

取 $\zeta$ 非负光滑紧支于 $(-3/4,3/4)$，整数平移之和为一。写
$$
        g_k(x)=\int_0^{f(x)}\zeta(v/r-k)\,dv,\qquad k\in\mathbb Z .
$$
有 $f=\sum_k g_k$，仅 $O_{C_0}(1/r)$ 项非零。只要 $|k-l|\ge2$，两梯度支撑的距离至少 $r/(2C_0)$。使用 (1) 可在 $W(g_k+\sum_{l<k}g_l)-W(\sum_{l<k}g_l)$ 中逐项删去 $l\le k-2$，得到
$$
            W(f)=\sum_k W(g_k+g_{k+1})-\sum_k W(g_k).              \tag{5}
$$
两头按零窗补齐。最后一和中每项至少 $-\eta$。

取
$$
             p_a=\sum_{l\in\mathbb Z}(-1)^l
                                  (g_{a+3l}+g_{a+3l+1}) .
$$
同一和中各括号的梯度互相足够远，故 $W(p_a)$ 是**带上相应正负号以后的窗**逐个所作功之和。每个负号窗也至少付 $-\eta$，于是 $W(p_a)$ 上加 $O_{C_0}(\eta/r)$ 便上控所有 $k\equiv a\bmod 6$ 的正号项和。对六个 $a$ 求和即得 (4)。各 $p_a$ 是把数值按 $6r$ 周期的一个零均值函数积分后与 $f$ 复合，该周期函数及其第 $l$ 阶导数分别为 $O(1)$ 和 $O_l(r^{-l})$。这就保证所列的**零阶**和高阶界。

特别取 $b=-f$。这时 $W(f)$ 是撤掉全部外源后由 $K$ 作原时间演化所付的代价，即
$$
           W(f)=s\big(\langle Q(f)\rangle_\psi
                             -\langle\alpha_t Q(f)\rangle_\psi\big).
$$
这份对自由演化的控制适用于整个有坡度的空间窗。它将用于[一次有界实时间测量](witness.md)。
