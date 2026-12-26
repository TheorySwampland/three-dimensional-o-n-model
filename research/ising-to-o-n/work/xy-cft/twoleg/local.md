# 局部计时下允许夹角随纪录退化

**原格推导，待复核。** 在[双腿插入](insert.md)中，镜距 $h$ 可取远小于命中半径 $s$。本页对两枚弱腿先在每处镜距的完整邻域内计时，再沿各中心求和。这样，付给 $s/h$ 的幂降到 $2-D_2$。同时用两级首次入口选择，最内保护盒可任意接近正团的宽度。

## 允许的尺度

仍假设 W、H。取一条[普通桥](../wire/hard.md)的纪录列 $M=\Lambda_L(s)=\Lambda_{\le s}\to\infty$。$L$ 只须固定到几何所需的充分大常数。取固定
$$
                \sigma>0,\quad 0<\beta\le\alpha,\quad \delta>0 .
$$
整数镜距为 $h=s M^{-\sigma+o(1)}$，宽度 $d=\lfloor hM^{-\alpha}\rfloor$、$D=\lfloor hM^{-\beta}\rfloor$，保护盒半径 $r=\lfloor dM^{-\delta}\rfloor$。[现有上界](../fractal/series.md#小盒接触及两阶接线)保证它们都趋于无穷。取固定 $k\ge1$ 并要求所用镜距在[共同镜距 (1)](height.md#选择镜距)第二式中对 $d,D$ 及 $j\le k+2$ 付的常数至多 $M^{o(1)}$。这样的 $h$ 可沿子列同时选给任意可数个预定的阶数与宽度**指数**，见下文。

写 $U_t,N_j(t),F_j,\rho_j$ 如[插入 (1)](insert.md#数据和结论)，两团宽度为 $d,D$。另记
$$
 S_k=g_h F_{k-1}/F_k,\qquad
 R_j(t)=a_h N_{j-1}(t)/N_j(t),\qquad
                w=2-q,\quad z=2-D_2 .
$$
取 $1/2<\gamma$ 为[小接线](../smoothing/pin.md)指数。若
$$
         \limsup_M \log_M(1/\rho_k)<2\gamma\sigma,                   \tag{1}
$$
则必有
$$
 \boxed{\quad
 M\ \le\ M^{o(1)}
 \left[
        M^{z\sigma+2\alpha+3\beta}\,S_k
       +\frac{M^{2+z\sigma+w(\alpha+\delta)}}
                    {\rho_k R_{k+1}(d)R_{k+2}(d)}
 \right] .
 \quad}                                                            \tag{2}
$$
写成 $M^{o(1)}$ 时允许沿纪录再提子列。等价地，可在两项上加任意固定 $\epsilon>0$ 的幂和依赖 $\epsilon$ 的常数。特别 $z<1<2\gamma$，移近镜距以保证留盒时，在 (2) 中来自局部计时的损失比 (1) 容许的退化量小。

## 保持共同的镜距

给定有限组 $\alpha,\beta$，取 $\sigma<\omega<\sigma+\epsilon$。临时在 $[sM^{-\omega},sM^{-\sigma}]$ 内按[有限清单](profile.md#先确定清单再调镜距)选镜距。由于实际宽度依赖镜距，可先把所选区间的对数长度缩到固定的 $\epsilon$，对每个 $\alpha,\beta$ 用固定宽度 $\lfloor sM^{-\sigma-\alpha}\rfloor,\lfloor sM^{-\sigma-\beta}\rfloor$。在这一轮，所需 $M_h$ 对更窄的**任意确定**同号词仍成立，因为支撑只会缩小。将右侧 $N_j$ 换成实际宽度时，用[逐腿换宽 (2)](width.md#两团的后果)，最多另付 $C_j M^{C'_j\epsilon}$。对增大的有限组，把 $\epsilon$ 取小到这些新增幂都趋零，最后每次将纪录 $M$ 取到足够大吸收其余固定常数。这样 $\log_M(s/h)\to\sigma$ 且所有预定的 (1) 第二式费用为 $M^{o(1)}$。这里 (1) 第二式指共同镜距引理中的不等式。

## 两级入口

取步长 $d$ 的格网，集合 $I$ 为所有中心 $c_i$，使 $Q_d(c_i)$ 交 $Q_{3s}\setminus Q_{2s}$。固定两团中心 $c_i,c_i+2he_1$，用宽度 $d,D$ 的均匀窗 $U_i,V_i$。若 (1) 成立，[留盒 (1)](shell.md#联合响应)中的绝对误差除以 $F_k$ 后至多为
$$
             M^{o(1)} (Ls/h)^{-2\gamma}/\rho_k=o(1).
$$
因此每处实际 $k$ 阶分母至少是 $F_k/2$。

每条命中 $Q_s$ 的真路，在 $2s$ 至 $3s$ 中间的半段取间距 $10d$ 的整半径，按首次入口指定一座距入口至多 $\lceil d/2\rceil$ 的格网中心 $c_i$。入选至少 $c s/d$ 座，各中心均不重复。对每个入选中心，真路从外面到上述入口的过程中，须经过 $Q_d(c_i)$ 内、以 $c_i$ 为心，半径从 $2d/3$ 到 $3d/4$ 的各层。每隔 $10r$ 个格距按首次入口指定一座半径 $r$ 的小盒 $J$，小盒中心取步长 $r$ 的格网。于是有 $\gtrsim d/r$ 座小盒，$10J$ 均在 $Q_d(c_i)$。一座半径 $t$ 的球内每个大中心的中选小盒数至多 $C(1+t/r)$。这是[分两级选盒](../screening/charge.md#只在选中的大盒内分层)的同一几何。

将 $I$ 按所属的步长 $h$ 的格网胞分组，组号为 $a$，胞心 $w_a$。每个 $c_i$ 只归入一组，$|w_a-c_i|_\infty\le h$。设
$$
 H_a=\Gamma_h^{-1}\int T_{Q_{10h}(w_a)}\,d\mu_{xy},\qquad
 H_0=\Gamma_s^{-1}\int T_{Q_{10s}}\,d\mu_{xy}.
$$
由有界重叠，
$$
           \sum_a H_a\le C(\Gamma_s/\Gamma_h)H_0 .
                                                                    \tag{3}
$$
各组都能用 $h$ 尺度的两团分离及[同场双路 (1)](../tilt/mixed.md#结论)，因为组内两座磁团均在 $Q_{4h}(w_a)$ 内，且完整半径可以超过任意预定固定倍 $h$。

## 亏损和换序

设坏中心是扣去真路用时后该项磁矩不足原图一半的中心。由[全表损失 (1)](../row/loss.md#保留同号两枚远腿)，一座中心的坏质量至多
$$
                    C_k (F_{k-1}/F_k)\, C_G(x+y-U_i-V_i).
$$
每组内有 $\sum_{i\in a} U_i(b)V_i(e)\le C d^{-3}D^{-3}$，因为 $U_i$ 的重叠有界。以 $f_a$ 表 $Q_{10h}(w_a)$ 上均匀概率，故该和由 $C(h/d)^3(h/D)^3 f_a(b) f_a(e)$ 上盖。按[双窗到一访](../wire/pair.md#结论)及 (3)，入选中心中至少半数变坏的路，质量除以 $H_0$ 后至多
$$
  C\frac ds (h/d)^3(h/D)^3
         \frac{\Gamma_s}{\Gamma_h} S_k
   \le M^{z\sigma+2\alpha+3\beta+o(1)} S_k .
$$
这里 $\Gamma_s/\Gamma_h=M^{(3-D_2)\sigma+o(1)}$。

对剩余路在每座入选好中心抽实际附加路。由[稀疏目标高矩 (6)](balance.md#附加路避开多数已选小盒)及 $d/r=M^{\delta+o(1)}$，至少 $F_k/8$ 的附加质量避开过半或恰一半的所选小盒的固定倍放大。确实相应的误入质量除以 $F_k$ 至多
$$
     C_m (d/r)^{-m}(1+\log(s/r))^m (g_r/g_h) S_k .
$$
由 (1)、[宽度 (4)](width.md#两团的后果)及 Cauchy，$S_k$ 至多为 $M$ 的固定次幂，故 $m$ 可在 $\delta$ 后选定。不再要求 $s/d$ 与 $d/r$ 的相对幂次。

总计有 $\gtrsim s/r$ 对入选的好中心及小盒。依[逐盒换序](balance.md#反读附加路)，对余图先用 $\Lambda_L(r)$ 再用双窗反向。对每座中心和每个候选小盒，[两枚小盒腿 (2)](insert.md#两枚弱腿的归一化)的计算在 $w_a$ 对应的 $h$ 邻域内进行，上界为
$$
           M^{1+o(1)} N_{k+2}(d)N_k(D)\, H_a .
$$
这是放开附加路回避及配偶限制后的完整磁矩上界。每组至多 $C(h/r)^3$ 对候选中心和小盒，故换序后的总费用除以 $H_0$ 至多
$$
 \begin{aligned}
    &C\frac rs (h/r)^3\frac{\Gamma_s}{\Gamma_h}
       \frac{\Lambda_L(r) M^{1+o(1)}}{g_r}
                           \frac{N_{k+2}(d)N_k(D)}{F_k}\\
    &\qquad\le
       \frac{ M^{2+z\sigma+w(\alpha+\delta)+o(1)} }
                  {\rho_k R_{k+1}(d)R_{k+2}(d)} ,
 \end{aligned}
$$
其中 $g_h/g_r=M^{-q(\alpha+\delta)+o(1)}$。证得 (2)。

## 退化宽度的一个限制

在同一镜距的任一列上，若同时有
$$
 \limsup\log_M S_k<1-z\sigma-2\alpha-3\beta,\qquad
 \liminf\log_M[R_{k+1}(d)R_{k+2}(d)]
                           >1+(z+2\gamma)\sigma+w\alpha ,
$$
则必有 $\liminf\log_M(1/\rho_k)\ge 2\gamma\sigma$。否则取满足 (1) 的子列，在 (2) 中将 $\delta$ 取小，除以 $M$ 即得矛盾。这给出夹角损失的真幂下界。两不等式要在相应的**同一个**镜距上核算。仅有[相邻荷数的角度费差](order.md#原格结果)尚不能给出 $\rho_k$ 自身的匹配下界。
