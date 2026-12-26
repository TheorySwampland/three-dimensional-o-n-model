# 用相邻阶的增量连接两种宽度

**原格推导与条件结论，待复核。** 沿用[零场插入 (1)](insert.md#数据和结论)的 $U_t,N_j(t),R_j(t)$。先在 W 下用[差荷行列式](../surface/determinant.md)上盖两个宽度间的夹角。再取 W、H，给出一项足够的对数增长条件。该条件尚未由 W、H 推出，不把依次送极限的磁场展开当成原格一致估计。

## 夹角

固定 $k\ge1$，$1\le t\le u\le h/C_*$，$C_*$ 如[宽度比较](width.md)。记
$$
       \rho_k(t,u)=\frac{E_\infty[U_t^k\vartheta_h\bar U_u^k]}
                                    {N_k(t)N_k(u)} .
$$
则
$$
 \boxed{\quad
       0\le 1-\rho_k(t,u)^2
               \le C_k \left(\frac{R_k(t)}{R_{k+1}(u)}\right)^2 .
 \quad}                                                            \tag{1}
$$
在[行列式 (1)](../surface/determinant.md#一次差荷翻转)中 $T,Q$ 各取宽 $t$ 的一组 $k$ 标签及反射侧的另一组，$H,J$ 以宽 $u$ 取两组。全部 $4k$ 枚标签独立取样。只对求和后的配对用反射 Cauchy，得到
$$
 0\le N_k(t)^2N_k(u)^2-
       \left(E_\infty[U_t^k\vartheta_h\bar U_u^k]\right)^2
      \le k^2 N_{k-1}(t)^2\,\|U_u^k U_t\|_{\vartheta_h}^2 .
$$
此处 $\|V\|_{\vartheta_h}^2=E_\infty[V\vartheta_h\bar V]$。由[逐腿比较 (1)](width.md#一根内腿)，最后一项的范数至多 $C_k N_{k+1}(u)$。因宽度可以相差任意倍，这里没有 $u/t$ 的损失。除以第一项即得 (1)。

对 $d=t_0\le t_1\le\cdots\le t_m=D$，有
$$
             1-\rho_k(d,D)\le
                        C_k\left[\sum_{i=1}^m
                    \frac{R_k(t_{i-1})}{R_{k+1}(t_i)}\right]^2 .    \tag{2}
$$
事实上 $0\le\rho_k\le1$，正性由荷矩逐项非负。$\sqrt{2(1-\rho_k)}$ 是同一平面反射 Hilbert 空间中两个单位向量的距离。对这个距离使用三角不等式。中间宽度只供 (2) 使用，无须另找共同的正则镜距。

## 两项无条件的形状约束

在 W、H 下，对固定 $j\ge1$ 有
$$
 \begin{aligned}
       R_j(t)&\le C_j R_{j+1}(t),\\
       \prod_{i=1}^j R_i(t)
         =a_h^j/N_j(t)&\ge c_{j,b}
                  (h/t)^{b-j\Delta}\qquad(0<b<\lambda_j).
 \end{aligned}                                                      \tag{3}
$$
$\lambda_j$ 为[角差谐波的一致指数](../smoothing/ladder.md)，$\lambda_j/j\to\infty$。本节的无条件指在 W、H 以外不需磁团指数存在。

第一式也不需要 H。先在有限图分别给两个窗接单点 $A,B$，相邻于各自窗内每个点，耦合为 $\epsilon$ 乘其概率。写 $c_i=C(iA-iB)$，在背景 $(j-1)(A-B)$ 下用[背景 Wick (4)](../../embedding/association/harmonic-chart.md#背景下的配对)即有 $c_{j+1}c_{j-1}\le2c_j^2$。当 $\epsilon\downarrow0$，
$$
     (\epsilon/2)^{-2i} c_i
                   \longrightarrow
      (i!)^{-2}E[U_t^i\vartheta_h\bar U_t^i].
$$
确实先将新点角积分，每个新点最低须选 $i$ 个同向键，级数系数正是该窗的第 $i$ 次幂除以 $i!$。消去幂、再送自由穷竭得到第一式。第二式把两侧读数分别先预测到以各自中心为心的 $\partial Q_{\lfloor h/2\rfloor}$。给定两层时两份内核独立。任意边界的一份预测模至多 $C_{j,b'}a_t^j(t/h)^{b'}$，其中 $b<b'<\lambda_j$。具体在 $Q_{2t}$ 界上先用[一荷全正和配对](height.md#单一位置的预测)付 $C_j a_t^j$，再用[共同转角 (2)](../wire.md#两张角表的共同转角)付 $W_j(2t,\lfloor h/2\rfloor)$。反射平方开方后用 $a_t/a_h\lesssim (h/t)^{\Delta+(b'-b)/j}$ 即得 (3)。

## 只要求对数尺度的增长率

给出一项附加前提。设对每个固定 $j\ge1$ 存在 $\nu_j\in\mathbb R$，使原格有
$$
    \frac{\log R_j(t)}{\log(h/t)}\longrightarrow \nu_j
              \qquad(t\to\infty,\ h/t\to\infty).                    \tag{4}
$$
这里是联合极限，只要求主幂。其实下证只用某个固定 $k$ 的 $j=k,k+1$ 及一个严格间隙，且只要 $h/t$ 不超过 $\log(2+t)$ 的某个固定次幂的范围。

**在 W、H、(4) 下 $\sup_s\Lambda_L(s)<\infty$。** 由 (3) 有 $\nu_j\le\nu_{j+1}$ 及 $\nu_j\to\infty$。取 $\nu_k>200$ 且 $\nu_{k+1}>\nu_k$。置
$$
        \eta=1/8,\qquad \tau=\eta/2,\qquad \sigma=\eta/32,\qquad
          \zeta=7\eta\nu_k/4 .
$$
若有纪录列 $M=\Lambda_L(s)=\Lambda_{\le s}\to\infty$，取
$$
   K=\lceil M^{1/\zeta}\rceil,\qquad
   d=\lfloor s K^{-\eta}\rfloor,\quad D=\lfloor s K^{-\tau}\rfloor .
$$
[现有上界](../fractal/series.md#小盒接触及两阶接线)保证可用[镜距 (1)](height.md#选择镜距)，以 $d,D$ 为清单，取 $\tau_0=\tau,\eta_0=\eta$。记 $\omega=\log_K(s/h)\in[0,\sigma]$。对任意固定 $\alpha\in[\tau,\eta]$，有
$$
   \log_K R_j(\lfloor sK^{-\alpha}\rfloor)
                         =(\alpha-\omega)\nu_j+o(1).
$$
在 $\eta=\alpha_0>\cdots>\alpha_m=\tau$ 间取一张固定有限分割，使
$$
       (\alpha_{i-1}-\alpha_i)\nu_k
              <(\tau-\sigma)(\nu_{k+1}-\nu_k)/2 .
$$
取 $t_i=\lfloor sK^{-\alpha_i}\rfloor$，则 (2) 中每个比值趋零，故 $\rho_k(d,D)\to1$。特别 $\rho_k\ge1/2$ 足供[插入 (1)](insert.md#数据和结论)固定 $L$ 使用。镜距引理中所有常数和 $L$ 所需下限只用预定的清单长度、阶数、$\sigma,\tau,\eta$ 和 $1/2$，可在取纪录列以前固定。

又由 (3)，
$$
 \begin{aligned}
 \log_K\!\big(R_k(d)R_k(D)\big)
        &\le 3\eta\nu_k/2+o(1),\\
 \log_K\!\big(R_{k+1}(d)R_{k+2}(d)\big)
        &\ge 2(\eta-\sigma)\nu_k+o(1).
 \end{aligned}
$$
第一行小于 $\zeta-5\eta$，第二行大于 $\zeta+2$，均有固定余量。因 $\log_K M=\zeta+o(1)$，这正给[纪录判据 (3)](insert.md#纪录列上还需的增益)的某个固定 $\delta>0$。矛盾。

(4) 比任意固定宽度比上的磁场收敛多了一个一致性要求。由[宽度 (2)–(4)](width.md#两团的后果)，固定镜距时对各宽度提取对数轮廓是可能的，也有 (3) 的逐宽度约束。尚未排除不同宽度上严格间隙所在的阶数一直改变，故还不能直接从这些约束推出所需的有限分割。
