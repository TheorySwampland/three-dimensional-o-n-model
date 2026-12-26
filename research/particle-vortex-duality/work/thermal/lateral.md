# 横向周期的一荷上界与小电荷密度

**条件推导，待复核。** 假设临界标准柱曲率一致有界。在[真实质量单位](extreme.md)取 $0<a\le M=R m_{\rm ax}(b)\le A$，$\beta_\chi/2\le b\le\beta_\chi$。记 $E_q^{\rm per}(nR)$ 为边长 $nR$ 的周期横截面、时间无限柱的一荷或整数荷能量，以格点时间及相对真空定义。对充分大的整数 $n$，
$$
     \boxed{\quad
       M-C(\log n/n)^2 \ \le\ R E_1^{\rm per}(nR)
                                      \ \le\ M+C e^{-c n}.
         \quad}                                                     \tag{1}
$$
更一般地对 $1\le q\le c_0 n^2$，
$$
 \boxed{\quad
    q\big[M-C(\log n/n)^2\big]\le R E_q^{\rm per}(nR)
       \le q M+C\frac{q^2}{n^2}\log^2(2+n^2/q)+C e^{-cn}.
       \quad}                                                       \tag{2}
$$
负荷用相反数，常数依赖 $a,A$。下盖用[谱端比较](extreme.md)和[整数荷凸性](../../../ising-to-o-n/work/lee/spectrum.md)。上盖需要比较**未减去真空的**两份化学势压强。

## 从横向倍增到无限体积

令 $P_n(u)$ 为横截面周期 $nR$、顺时间纯虚偏移 $-\mathrm i u/R$ 的每格点对数配分，先取时间周期无穷大。写
$$
       \mathcal G_n(u)=R^3[P_n(u)-P_n(0)]
            =n^{-2}\sup_{q\in\mathbb Z}
                                (u q-R E_q^{\rm per}(nR)),
       \qquad \mathcal G(u)=R^3 g_b(u/R).
$$
[同号纯虚双盖 (1)](../../../ising-to-o-n/work/embedding/cover.md#同号纯虚双盖)允许依次把两个横向周期各自加倍，未归一压强每次不增。对加倍后任意大截面，在计算增压时可断成许多固定宽度自由柱，因为[纯虚增压对普通边单调](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)。余下部分仅用增压非负。真空项则至少为体压强 $P_\infty(b,0)$。先作时间极限，再令倍增次数趋于无穷，最后对自由柱宽取上确界，得
$$
             P_n(u)\ge P_\infty(b,0)+g_b(u/R).
$$
对零偏移，$P_n(0)$ 不超过三周期都为 $nR$ 的立方环面压强，后者由[双盖指数估计](screen.md#用小环面上盖大环面)与体压强之差至多 $C(nR)^{-3}e^{-cn}$。因此
$$
                        \mathcal G_n(u)\ge
                                     \mathcal G(u)-C n^{-3}e^{-cn}. \tag{3}
$$
这是单向估计。双盖不直接比较两个各自减过真空的增压。

## 零压区与对偶

由[化学势下界](extreme.md#自由横截面与化学势)，存在一致的 $d_0>0$，使
$$
                 \mathcal G(M+d)\ge
                       c_1 d^2/\log^2(e/d)\qquad(0<d\le d_0).     \tag{4}
$$
若 $R$ 较小以至 $u/R>1$，同一证明照用。所引下界中的限制 $|v|\le1$ 仅使取整数柱宽时常数统一，此处 $|v|\le A+d_0$ 亦足够。取 $d=e^{-c'n}$，$2c'<c$，(3)、(4) 使 $\mathcal G_n(M+d)>0$。由整数荷凸性，$\mathcal G_n$ 的非负半轴零区恰为 $[0,R E_1^{\rm per}(nR)]$，得到 (1)。

整数荷凸性还给出
$$
         R E_q^{\rm per}(nR)
           =\sup_{u\ge0}\{uq-n^2\mathcal G_n(u)\}
           \le \sup_{u\ge0}\{uq-n^2\mathcal G(u)\}+C n^{-1} e^{-cn}
                          \quad(q\ge0).
$$
取 $p=q/n^2$。因 $\mathcal G(M)=0$ 且凸，对 $d\ge d_0$ 有 $\mathcal G(M+d)\ge c_2 d$。取 $c_0<c_2$ 即只需考虑 $d\in[0,d_0]$。$d\le p$ 时 $p d\le p^2$，$d\ge p$ 时用 (4)，
$$
       p d-\mathcal G(M+d)\le
                    p d-c_1 d^2/\log^2(e/p)
                              \le C p^2\log^2(e/p).
$$
这给 (2)。同时任一[固定格距或连续聚点的化学势压强](chemical.md#先取格距极限)在 $p=0$ 的右侧都有
$$
  0\le \sup_{u\ge0}\{p u-\mathcal G(u)\}-M p
                                      \le C p^2\log^2(e/p).
$$
下界取 $u=M$。未取得正的二次下界，亦未排除 $\mathcal G$ 在 $M$ 有单侧导数跳跃。
