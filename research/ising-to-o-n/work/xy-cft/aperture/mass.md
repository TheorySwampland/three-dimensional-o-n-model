# 普通桥纪录以下一整段半径的横向质量

**原格条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[全格距非零磁极限 W](../normalization.md)和[标准柱曲率 H](../../os/vector/twist.md)。沿用[普通桥命中常数](../wire/hard.md)和[齐次纵场的横向指数质量](../operator/mass.md)的记号，$H_r=1/(r^3a_r)$，$a_r^2=g_r=G_\infty(0,re_1)$。固定几何所需的充分大 $L$，$\Lambda_{\le s}=\max_{\ell\le s}\Lambda_L(\ell)$。

## 结论

任取
$$
  0<A<B<\frac1{3(2-D_2)},
$$
$D_2\in(2\Delta,3/2)$ 为[二荷维数](../pole/exponent.md)，$\Delta$ 为磁维数。存在 $\delta>0$，使每个充分大的纪录 $M=\Lambda_L(s)=\Lambda_{\le s}$ 上都有
$$
 \boxed{\qquad
     \max_{sM^{-B}\le r\le sM^{-A}} r\,m_T(H_r)
                  \le M^{-\delta},\qquad
     \min_{sM^{-B}\le r\le sM^{-A}}\Lambda_L(r)
                  \ge c M^\delta .
 \qquad}                                                           \tag{1}
$$
极值只取整数半径。常数允许依赖 $A,B,L$。后项直接由[指数质量的下界 (2)](../operator/mass.md#结论)推出。可把纪录条件放宽到 $M=\Lambda_{\le s}\to\infty$ 且 $\Lambda_L(s)\ge M^{1-o(1)}$ 的任意列，结论对该列充分大的下标成立。

核心是选定这段半径内的**一个** $r$ 后，用横向质量把固定面片的正场替换误差压至任意负幂。面片只处理一次，外端仅需一座可选镜距，不要求以下全部尺度已有正场检验。

## 一座镜距上的外壳

令 $h/r\to\infty$，选定固定整数 $j\ge1$。用[磁窗](../twoleg/width.md#两团的后果)的 $U_t,N_j(h,t)$。令 $R=\lfloor\lfloor h/100\rfloor/32\rfloor$，与[分离预测](../twoleg/shell.md#联合响应)中 $M_h$ 使用的壳半径相同。取固定足够小的 $\eta>0$，$D=\lfloor\eta h\rfloor$，要求 $D\le R/32$、$C_*D\le h$。对 $1\le d\le D$ 置
$$
  F_j=E_\infty[U_d^j\vartheta_h\bar U_D^j],\qquad
  N_j(d)=N_j(h,d),\qquad F_0=N_0(d)=1 .
$$
$\vartheta_h$ 反射位置。设 $V$ 是 $Q_d$ 中纯正 $j$ 次磁多项式，系数非负且总和一。记 $C_S(V)$ 为将 $S$ 全钉正的读数。则
$$
 \begin{aligned}
       N_j(d)&\le C_{\partial Q_R}(U_d^j),\qquad
       M_h(V)\le C_{\partial Q_R}(V),\\
       C_{\partial Q_R}(V)&\le C_j\left[
             (h/r)^{3j}a_h^{-j} F_j
                    + e^{-c_j h m_T(H_r)}a_h^j\right],
                           \qquad F_j\le C_j N_j(d)a_h^j .
 \end{aligned}                                                      \tag{2}
$$
第一行给两端各自条件化到 $\partial Q_R$ 后用[任意角与全正比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，末项用反射 Cauchy 及固定宽度比上的 $N_j(D)\lesssim_j a_h^j$。

证明剩下的外壳上界。先固定 $V$ 中的一张正荷表 $P$。在大有限自由盒中照[外壳分片](../winding/crown.md#从一座硬盒到同一外壳上的多座硬盒)及[只留直接配偶 (6)](../winding/replace.md#每次只保留有明腿直接到达的支撑)处理 $\partial Q_R$。这一步只保留至多 $j$ 个被明腿直接配到的片，再以十倍盒相交时合并的规则扩大。得到固定项数，每项至多 $j$ 座硬盒，半径 $\ell\asymp_j h$，十倍盒两两不交且包含于 $Q_{2R}\setminus Q_{\lfloor R/2\rfloor}$。不需要 $P$ 各点重合，因 $P$ 远离所有十倍盒。

在每座硬盒上用[环内换一次 (4)–(5)](../winding/replace.md#环内换一次)，其余硬盒或已替换的场均作外场。该步在以硬盒中心为原点的 $Q_{6\ell}\setminus Q_{2\ell}$ 上用场 $H_r$。由[自由环的质量上界 (1)](../operator/mass.md#结论)，误差系数至多
$$
      2[\exp\{C e^{-c\ell m_T(H_r)}\}-1]
                       \le C_j e^{-c_j h m_T(H_r)} .
$$
对这一误差项当即停止替换。其磁矩所有场端仍在 $Q_{\lfloor R/2\rfloor}$ 外，故至多为硬壳 $\partial Q_{\lfloor R/2\rfloor}$ 上的读数，按[全正单臂及同号配对](../twoleg/height.md#单一位置的预测)至多 $C_j a_h^j$。每项只在主项上继续，最多 $j$ 步即全改成软场。全软项的剂量逐点至多为 $H_r$。由[撤去未用场 (7)](../winding/replace.md#每次只保留有明腿直接到达的支撑)，补全格后至多为
$$
       (H_r/2)^j
         \sum_{y_1,\ldots,y_j\in Q_{2R}\setminus Q_{\lfloor R/2\rfloor}}
                             C(P-y_1-\cdots-y_j).
$$
对任意 $y_i$，用[远模板 (2)](../winding/template.md)换成 $\vartheta_h Q_D$ 的均匀平均，再用[逐根换宽 (1)](../twoleg/width.md#一根内腿)把 $P$ 全换成 $U_d$，得每项至多 $C_j F_j$。模板比较只在全格使用，目标窗中互相分离的取样占固定正比。因 $h^3 H_r\le(h/r)^3/a_h$，合计并对 $P$ 平均即得 (2)。

## 选宽度

置 $z=2-D_2\in(0,1)$、$q=2\Delta\in(1,3/2)$，选 $\xi$ 满足
$$
            (1+zB)/2<\xi<1-zB .
$$
令 $\omega>0$ 充分小，使
$$
       zB+2\omega+\xi<1,\qquad
       2+zB+2(2-q)\omega-2\xi<1 .                                  \tag{3}
$$
先选固定 $k$ 使 $(\lambda_k/k-\Delta)\omega>\xi$，这可由[高阶接线](../smoothing/ladder.md)做到。再取 $0<\delta<A/4$ 充分小，使 (3) 两式左边各加 $24(k+2)\delta$ 后仍成立，且 $24(k+2)\delta<A/2$。

若 (1) 第一式有反例列，取其中的 $r$ 并置
$$
             h=\lfloor r M^{2\delta}\rfloor,\qquad
            \sigma=\log_M(s/h)\in[A/2,B] .
$$
这里只要求充分大下标，$\sigma$ 可变。[已有的对数幂上界](../fractal/series.md#小盒接触及两阶接线)使下文所有半径均趋于无穷。令 $R_j(d)=a_h N_{j-1}(d)/N_j(d)$。在 $hM^{-\omega}/2\le d\le D$ 中可选一枚整数宽度满足
$$
                R_k(d)\asymp M^\xi,\qquad
                R_{k+1}(d),R_{k+2}(d)\gtrsim M^\xi .               \tag{4}
$$
事实上 $R_k(D)\asymp1$，而在最小宽度上由[相邻阶与乘积 (3)](../twoleg/angle.md#两项无条件的形状约束)有
$R_k(d)\gtrsim_b (h/d)^{b/k-\Delta}$，其中 $b<\lambda_k$ 可任意接近 $\lambda_k$。将宽度逐次减半，最后可在最小宽度停止，各步在固定倍内可比，故能取到第一式。再用同项的相邻阶比较即得其余两式。写 $d=h M^{-\alpha}$，$0\le\alpha\le\omega+o(1)$。$\alpha$ 无须预先指定。

对 $j=k,k+2$ 用 (2)。按[同号团粗下界 (4)](../twoleg/width.md#两团的后果)，$N_j(d)/a_h^j$ 至少是 $M$ 的某个固定负幂。因 $h m_T(H_r)\gtrsim M^\delta$，(2) 的误差可吸收。得到
$$
 \begin{aligned}
    F_k&\gtrsim M^{-6k\delta} N_k(d)a_h^k,\qquad
    S_k:=g_h F_{k-1}/F_k\lesssim M^{6k\delta}R_k(d),\\
    M_h(V)&\lesssim M^{6j\delta}N_j(d)
                          \quad(j=k,k+2).
 \end{aligned}                                                      \tag{5}
$$
$M_h(U_D^k)\lesssim a_h^k$ 直接由全正单臂和同号配对。任一固定点表或带两枚指定小窗的混合正团均可代入第二行。这里没有选择正则镜距。

## 两级入口的账目

在任一计算 $\Lambda_L(s)$ 的图上采用[局部计时与两级入口](../twoleg/local.md#两级入口)，节距 $d$ 的大盒用中心为 $c_i,c_i+2he_1$ 的两磁窗 $U_d,U_D$。小盒半径记为 $l=\lfloor d M^{-\omega}\rfloor$。令 $H_0=\Gamma_s^{-1}\int T_{Q_{10s}}\,d\mu_{xy}$，$\Gamma_s=s^3 b_s$，$b_s^2=C_\infty(2\cdot 0-2\cdot se_1)$。将大盒按步长 $h$ 的格胞分组，每组中心 $w_a$，记 $H_a=\Gamma_h^{-1}\int T_{Q_{10h}(w_a)}\,d\mu_{xy}$。仍有
$$
        \sum_a H_a\lesssim (\Gamma_s/\Gamma_h)H_0
                          =M^{(3-D_2)\sigma+o(1)}H_0 .
$$
$\Gamma$ 的比用正规变化与任小幂界。与所引证明相比，$D$ 在这里是 $h$ 的固定小比例，$M_h$ 的上盖则有 (5) 的幂损失。逐项检查如下。

* [分母留盒 (1)](../twoleg/shell.md#联合响应)的相对误差至多为
  $C(s/h)^{-2\gamma}M^{12k\delta}=o(1)$，由 $\gamma>1/2$、$\sigma\ge A/2$ 及 $\delta$ 的选择。故各大盒的实际磁矩至少为 $F_k/2$。
* 每路选 $\gtrsim s/d$ 座大盒，每座选 $\gtrsim d/l$ 座小盒。坏大盒占至少一半的质量除以 $H_0$，按[局部亏损合计](../twoleg/local.md#亏损和换序)至多为
  $$
       C\frac ds(h/d)^3(h/D)^3(\Gamma_s/\Gamma_h)S_k
            \le M^{z\sigma+2\alpha+\xi+6k\delta+o(1)} .
  $$
  这里只用每组 $U_d$ 的有界重叠及 $U_D$ 的逐点上界。好大盒中附加路碰到过半数放大小盒的相对质量至多
  $C_n(l/d)^n(1+\log(s/l))^n (g_l/g_h)S_k$。其证明用[稀疏目标的高矩 (6)](../twoleg/balance.md#附加路避开多数已选小盒)，另一端到每个目标仍有距离 $\asymp h$。由 (5) 可取足够大的固定 $n$ 使该比为 $o(1)$。
* 对留下的附加路逐盒换序，按[两枚小盒腿 (2)](../twoleg/insert.md#两枚弱腿的归一化)在每组用 (5)。在 $Q_d$ 内的 $k+2$ 团付 $M^{6(k+2)\delta}N_{k+2}(d)$，另一团付 $C a_h^k$，两枚弱端合付 $M^{1+o(1)}H_a$，最后一项可按[联合外响应 (6)](../twoleg/shell.md#单镜面上的量)取任意小幂。每组候选大盒与小盒的对数至多 $C(h/l)^3$。除以 $\gtrsim s/l$ 座真路中选盒及 $F_k$，再用余图的 $\Lambda_L(l)\le M$，这部分的质量除以 $H_0$ 至多
  $$
     \begin{aligned}
      &C\frac ls (h/l)^3\frac{\Gamma_s}{\Gamma_h}
         \frac{M^{2+6(k+2)\delta+o(1)}N_{k+2}(d)a_h^k}{g_l F_k}\\
      &\hspace{8mm}\le
        M^{2+z\sigma+(2-q)(\alpha+\omega)-2\xi+
                                  12(k+1)\delta+o(1)} .
     \end{aligned}
  $$
  用了 $N_{k+2}(d)/N_k(d)=g_h/[R_{k+1}(d)R_{k+2}(d)]$，以及 $g_h/g_l=M^{-q(\alpha+\omega)+o(1)}$。

$H_0=0$ 的图因 $\Lambda_L(s)$ 有限可直接略去。由 (3) 三项合计给 $\Lambda_L(s)\le M^{1-c_0}$，某个 $c_0>0$，与纪录或所述近纪录矛盾。故 (1) 成立。

因此只要在每个充分大的纪录下方找到**一个**满足 $r m_T(H_r)>M^{-\delta}$ 的候选半径，就能排除无界纪录。尚未从 W、H 证明这样的半径存在。
