# 两枚小盒腿只收一次体积的零场插入

**原格推导，待复核。** 取 W、H 与[零场双窗插入](balance.md)的自由图、普通桥和 $\Lambda_L$。在一张固定大小的清单上把所有辅助输入改写为全格同号团的**单镜范数**及其归一化内积。两个任意弱端仍只交一次联合响应。这里使用[宽度比较](width.md)和[选择镜距](height.md)，缩小镜距使原格留盒代价相对于分母可忽略。

## 数据和结论

固定 $0<\sigma<\tau_0\le\eta_0<1/6$，取 $s\ge 2K$，$K$ 充分大，$r=\lfloor s/K\rfloor$。按[镜距 (1)](height.md#选择镜距)给出至多 $n$ 个宽度的清单，取同一 $h\in[sK^{-\sigma},s]$，所选镜距同时供 $j\le k_*+2$ 使用。$d\le D$ 为其中两个宽度，允许相同，$1\le k\le k_*$。记
$$
 \begin{aligned}
  N_j(t)&=N_j(h,t),\qquad N_0(t)=1,\qquad
  R_j(t)=a_h\, N_{j-1}(t)/N_j(t),\\
  F_j&=E_\infty[U_d^j\vartheta_h \bar U_D^j],\qquad
        \rho_k=F_k/(N_k(d)N_k(D)).
 \end{aligned}
$$
$U_t$ 是[均匀概率窗](width.md#两团的后果)，未除以 $a_t$。若 $\rho_k\ge c>0$ 固定，则对任意 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
 \Lambda_L(s)\ \le\ 1+C_\epsilon\bigg[&
          \left(\frac{s}{d}\right)^2\left(\frac{s}{D}\right)^3
                   \frac{g_s}{g_h}\,R_k(d)R_k(D)\\
      &+\Lambda_L(r)\Lambda_{\le s}^{1+\epsilon}
               K^2\,\frac{g_h}{g_r}\,
               \frac{1}{R_{k+1}(d)R_{k+2}(d)}
                              \bigg] .
 \end{aligned}}                                                     \tag{1}
$$
$L$ 充分大且固定，所有常数可依赖 $c,n,k_*,\sigma,\tau_0,\eta_0,L,\epsilon$。选 $L$ 只为几何及分母留盒，亦可对 $h/s\to0$ 的列预先固定几何所需的 $L$，此时大盒的相对误差随 $h/s$ 而消失。

## 两枚弱腿的归一化

沿用[全表合计](balance.md#亏损合计)的半径 $s$、边缘层、小区和选盒规则。小区中心为 $c_i$，两窗中心改为 $c_i,c_i+2h e_1$。每对磁团的两座内盒按 $h$ 置放，均在 $Q_{7s}$ 中。[分离预测 (1)](shell.md#联合响应)的第二式可绕 $c_i$ 为心使用，完整比例至少 $Ls/(2h)$。由[镜距 (1)](height.md#选择镜距)，当前图上第 $k$ 磁矩与 $F_k$ 的绝对差至多
$$
                 C(Ls/h)^{-2\gamma} N_k(d)N_k(D).
$$
故 $L$ 固定充分大时分母至少是 $F_k/2$。第一式则把外切口直接取在 $Q_{8s}$，仍包住所有内盒且有间隙。给定这道大切口后，两枚弱标签只付
$$
          C_{G,Q_{8s}}(x+y)\le
                         C_\epsilon\Lambda_{\le s}^{1+\epsilon} H_0 .
$$
对每座小盒 $J$ 的归一均匀窗 $f_J$，两枚附加标签均落在 $Q_d(c_i)$。用 $U_i,V_i$ 表小区所用两个平移后的**概率权**，在复矩中照常独立取样。于是
$$
 \begin{aligned}
  C_G(kU_i+2 f_J-kV_i-x-y)
      &\le C\,M_h\left(U_d^k
                  \left(\sum_w f_J(c_i+w)z_w\right)^2\right)
                       M_h(U_D^k) C_{G,Q_{8s}}(x+y)\\
      &\le C_\epsilon N_{k+2}(d)N_k(D)
                            \Lambda_{\le s}^{1+\epsilon} H_0 .      \tag{2}
 \end{aligned}
$$
第二行对每一小盒直接用镜距引理，没有以独立的大窗密度去盖联合位置分布。

## 读路代价

在[全表合计 (5)](balance.md#亏损合计)中，以未除磁单位的 $F_j$ 计费，坏小区占据至少固定比例选中盒的质量除以 $H_0$ 至多
$$
      C(s/d)^2(s/D)^3\,g_s F_{k-1}/F_k.
$$
$\vartheta_h$ 上 Cauchy 及 $\rho_k\ge c$ 给
$$
               F_{k-1}/F_k\le
                       c^{-1}R_k(d)R_k(D)/g_h .
$$
这就是 (1) 第一项。[附加路高矩 (6)](balance.md#附加路避开多数已选小盒)仍成立。确实各层按 $u$ 的距离分组到 $O(d)$ 为止，$v$ 到目标的距离 $\asymp h\gg d$，邻近组的总质量至多 $C g_h\lesssim g_r$。丢弃每区少于 $K^{1/2}$ 座选中盒的部分仍只损失 $O(K^{3\eta_0+1/2})=o(K)$ 座。对每个保留小区，附加路碰过半放大小盒的质量除以 $F_k$ 至多
$$
          C_m K^{-m/2}(1+\log K)^m g_r F_{k-1}/F_k
$$
对每个固定 $m$ 成立。由[宽度 (4)](width.md#两团的后果)及正规变化，$g_r/g_h$ 与 $R_k(d)R_k(D)$ 均至多 $C K^B$，$B$ 只依赖固定参数。先取 $m$ 足够大使上式为 $o(1)$。

对余下质量用[逐盒反读 (7)](balance.md#反读附加路)，再按 (2) 放大。小区和小盒的总对数至多 $C(s/d)^3(d/r)^3\le C K^3$，真路所选盒有 $\gtrsim K$ 座。因此费用除以 $H_0$ 至多
$$
 C_\epsilon\Lambda_L(r)\Lambda_{\le s}^{1+\epsilon}
       \frac{K^2}{g_r}\frac{N_{k+2}(d)N_k(D)}{F_k}
   \ \le\ C'_\epsilon\Lambda_L(r)\Lambda_{\le s}^{1+\epsilon}
       \frac{K^2 g_h}{g_r R_{k+1}(d)R_{k+2}(d)} .
$$
这证明 (1)。

## 纪录列上还需的增益

令 $M=\Lambda_L(s)=\Lambda_{\le s}\to\infty$，$q=2\Delta$。对每条这样的列，若均可沿子列在固定清单长度、固定最大阶数内选到 $K\to\infty$ 和上述宽度及镜距，满足 $\rho_k\ge c$ 及某个固定 $\delta>0$ 下
$$
 \boxed{\begin{aligned}
      R_k(d)R_k(D)&\le M K^{-5\eta_0-\delta},\\
      R_{k+1}(d)R_{k+2}(d)&\ge M^{1+\delta}
                             K^{2-q(1-\sigma)+\delta},
 \end{aligned}}                                                     \tag{3}
$$
那么 $\sup_s\Lambda_L(s)<\infty$。确实 $g_s/g_h\lesssim1$，而 $g_h/g_r\lesssim_\delta K^{-q(1-\sigma)+\delta/2}$。在 (1) 取 $\epsilon<\delta$ 并除以 $M$ 即矛盾。几何所需 $L$ 及常数 $c$ 应在纪录列之前确定。按[现有对数幂上界](../fractal/series.md#小盒接触及两阶接线)，取 $K$ 为 $M$ 的固定次幂时 $s\ge 2K$ 自动成立。

上式是充分判据，仍需同时实现两项选择。令 $D=d$ 保证了 $\rho_k=1$，但同一宽度的相邻阶比值未必能承担 $K^{2-q(1-\sigma)}$。允许 $D>d$ 的用意是让第一式只在一端付较高的增量，另一端付较宽磁团的增量。
