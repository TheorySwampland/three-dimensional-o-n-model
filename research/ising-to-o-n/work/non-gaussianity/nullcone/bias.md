# 定荷首态的单层熵与带权高斯割

**研究推导，待复核。** 沿用[割上的梯度](kinetic.md#整步的梯度恒等式)的整色高斯割，$N\ge3$，$m_*=0$，周期正方截面边长 $L$ 为偶数，$A=L^2$。写
$$
     \pi_B(ds)=\psi_0(s)^2\,d\sigma(s),\qquad
     \nu_q(ds)=|\psi_q(s)|^2\,d\sigma(s),\qquad
     e=E_q/A,\qquad \tau=e+1/L.
$$
$\mathbb P$ 是整条平稳真空柱及给定相邻两层时的高斯割记录的联合律。写 $d\mathbb P_t^q=|u_t(y)|^2 d\mathbb P$，其中 $u_t$ 是该割上的归一化荷态。这里允许任意实 $t$。下面控制**这个改权后的概率**，不需要把荷态当作普通 Gibbs 态。记 $\kappa$ 为[整盒自旋耦合](../../uniform-phase-diagram/center/hamming.md#结论)的正幂，$\eta=\kappa/(1+\kappa)$。

## 一层的任意读数

$0<\tau\le1$。对满足 $d\lambda/d\nu_q\le e^{c E_q}$ 的任意概率 $\lambda$，有
$$
 \boxed{\quad
     A^{-1}\inf_{\lambda,\pi_B}\mathbb E \#\{i:s_i\ne s'_i\}
         + A^{-1} D(\lambda\Vert\pi_B)
                   \le C_c\tau^\eta .
 \quad}                                                             \tag{1}
$$
并且
$$
 \boxed{\qquad
        A^{-1}D(\mathbb P_t^q\Vert\mathbb P)
             =A^{-1}D(|u_t|^2 p_t\Vert p_t)\le C\tau^\eta .
       \qquad}                                                      \tag{2}
$$
两式允许总荷和总能量都趋于无穷。对体化学势的有限截面最优荷，$e\lesssim\mu^2$ 于 $0<\mu\le1$ 成立，见[单步能量](../../continuity/density-energy.md#一扇区和横截面的拼接)。这里用全色割，未把 (2) 套到[另记整数的情形](kinetic.md#保留一根横轴的整数)。

### 按秩一项估计

记 $P=K/\lambda_0$。对有界实层测试 $F$ 和 $0<r\le1$，
$$
   \log\lambda(e^{r F})
       \le (1+c)E_q+\log\|e^{rF/2}P e^{rF/2}\| .
$$
这是 $P\succeq e^{-E_q}|\psi_q\rangle\langle\psi_q|$ 的直接推论，和定荷首向量是否为正无关。

取 $F$ 关于一层内变动点数为一 Lipschitz 的连续测试。把 $rF$ 在每层重复，有
$$
    \log\|e^{rF/2}P e^{rF/2}\|
          \le r\pi_B(F)+ C A r (r+L^{-1})^\kappa.                   \tag{3}
$$
确实先取时间周期 $mL$。在全部 $mL$ 层重复加入 $s F$，$0\le s\le r$，相对于无扰动环面的熵至多 $s A m L$，由振幅至多 $A$。将长环面切为 $m$ 个边长 $L$ 的立方环面，改边只付 $C m A$ 的对数密度。故各块边缘相对立方环面的熵之和至多 $(s+C/L)A m L$。用上引整盒耦合、Jensen 和时间平移性，单层 $F$ 的均值与普通立方体单层相差至多 $C A(s+1/L)^\kappa$。先对 $s$ 积分，送 $m\to\infty$，用正转移的幂迹得到 (3)，其中未改动层均值也在 $s=0$ 有同一比较。

取 $r=\tau^{1/(1+\kappa)}$，由前两式及输运对偶得 (1) 的耦合部分。具体而言，在截面球面乘积上先用连续代价 $\sum_i\min(1,n|s_i-s'_i|)$，其对偶测试均属上述一 Lipschitz 类。送 $n\to\infty$，由耦合的弱紧性和代价的递增得到变动点数本身。

### 由热迹取回熵

令 $\rho_n$ 为时间周期 $n\ge4$ 的普通环面的单层律，$n$ 为偶数。由正谱分解，逐点有
$$
        \frac{d\lambda}{d\rho_n}\le
         \exp\{(n+c)E_q+H_L(n)\},\qquad H_L(n)=\log\operatorname{Tr}P^n.
$$
因为 $\rho_n$ 相对层先验的密度为 $P^n(s,s)e^{-H_L(n)}$，此处可在第 $n/2$ 步核的平方范数中仅留 $\psi_q$。函数 $\log(d\rho_n/d\pi_B)$ 的每点振幅一致有界。改变一个自旋只改变相邻的有限条边，分别对有限周期层边缘及其长周期极限使用即可。将其在 $\lambda$ 下的均值与 $\pi_B$ 下比较，后者非正，由 (1) 已证的耦合给出
$$
      A^{-1}D(\lambda\Vert\pi_B)
         \le(n+c)e+C\log^2(2n)/n+C_c\tau^\eta .
$$
这里用[不限制宽高比的热迹界](../../continuity/heat-cost.md#一不需要控制绕数的热迹上界)。取 $n\asymp\tau^{-1/2}$ 即可。

### 割上改权的回拉

以 $F_q=\psi_q/\psi_0$ 记荷态商。以 $\mathbb Q=|F_q(s)|^2\mathbb P$ 表示只在左层改权的联合概率。$\mathbb Q$ 下记录对原记录的密度为 $b(y)=\mathbb E_{\mathbb P}(|F_q(s)|^2\mid y)$。根据条件 Jensen 及[梯度恒等式](kinetic.md#整步的梯度恒等式)，
$$
               |u_t(y)|^2\le D_t^{-1} b(y)\le e^{2E_q} b(y).
$$
以 $|u_t|^2/b$ 对 $\mathbb Q$ 再改权，记为 $\mathbb Q'$，零分母处取零，其记录恰服从 $|u_t|^2p_t$。而 $\mathbb Q'$ 的左层律 $\lambda$ 满足 (1) 中 $c=2$ 的上界，且
$$
    D(\mathbb Q'\Vert\mathbb P)
       =D(\mathbb Q'\Vert\mathbb Q)
             + D(\lambda\Vert\pi_B)-D(\lambda\Vert\nu_q)
       \le 2E_q+C A\tau^\eta .
$$
对记录用数据处理即得 (2)。$\mathbb Q'$ 与 $\mathbb P_t^q$ 在记录之外不要求相同。

## 选择任意若干层的投影

令 $S$ 是任意 $m\ge1$ 层的并，$U_i$ 是真自旋在任一固定余维一子空间的投影。取 $\alpha>0$ 使齐次场体磁化满足 $M(h)\lesssim h^\alpha$，$\theta=\alpha/(1+\alpha)$。对任意联合律 $\mathbb R$，写 $d=D(\mathbb R\Vert\mathbb P)/(m A)$。对 $S$ 上的整个投影表，有
$$
   \frac1{m A}\inf_{\mathbb R,\mathbb P}
            \mathbb E\sum_{i\in S}|U_i-U'_i|^2
                              \lesssim(d+L^{-1})^\theta .            \tag{4}
$$
于是按 (2) 只需代入 $d=C\tau^\eta/m$。特别可以选中记录两侧的两层，不必在一个长区间里随机取层。

为证 (4)，对正交于投影面的 $T$ 轴，只在 $S$ 上加小实场 $hT$。记 $M_S=\sum_{i\in S}T_i$。有
$$
    (m A)^{-1}\log \mathbb P e^{h M_S}\lesssim h^{1+\alpha}+L^{-1} .
$$
每枚场层保留两侧半步转移，所得算子范数为齐次场与零场的首值比，其余真空转移为压缩。两份首值的每点对数与体压强相差 $O(1/L)$，按横截面切边即可。负场同理。记 $\mathbb P_h$ 为加场律。熵不等式给
$$
  (m A)^{-1}\big(D(\mathbb R\Vert\mathbb P_h)
                     +D(\mathbb P\Vert\mathbb P_h)\big)
            \lesssim d+h^{1+\alpha}+L^{-1}.
$$
用[可只在被测点加场的二次输运](../../uniform-phase-diagram/center/transport.md#结论)，两份费用各付相对熵除以 $h$，再用三角不等式。无限时间的版本只需有限层边缘。可在有限周期上用略改的场层边缘密度，以相对密度不变的改权逼近有界连续密度，再由相对熵逼近及紧性取任意边缘。取 $h=\min(1,(d+L^{-1})^{1/(1+\alpha)})$ 即得。

例如若 $\mathbb R=\mathbb P_t^q$，$|t|\le1$，则 $y$ 在同一余维一子空间的投影也有 (4) 型估计，以 $C\tau^{\eta\theta}$ 为每点平方费用上界。确实给定两层真自旋，记录减去其原条件均值后，原律为标准正态。按熵的链式法则及标准高斯二次输运，先以至多 $2D(\mathbb R\Vert\mathbb P)$ 的总平方费用将噪声恢复为独立标准正态，随后应用 (4) 耦合两层即可。

所用正态费用可逐坐标作条件分位数耦合。单坐标中从标准正态到目标密度的递增映射为 $T$ 时，换元及一次分部给
$$
       D=\mathbb E[(T(X)-X)^2/2+T'(X)-1-\log T'(X)] ,
$$
所以费用至多 $2D$。可先用对正态的光滑正密度比且在紧集外为常数，再按熵逼近取极限。对条件密度逐项应用，熵随链式法则相加。
