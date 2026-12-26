# 纪录半径的柱曲率与自由环正场检验

**研究推导，待复核。** 三维临界自由 XY，$\beta_\chi$。采用[齐次压强](pressure.md)的 $s=2^j$、$\mathcal E$、上自然密度 $\bar d$、$a_s$、$H_s=1/(s^3 a_s)$。$\mathcal T_R$ 是[自由侧壁标准柱](../../lee/spectrum.md)的相对角曲率。$F_R(w)$ 是[自由环混合对数密度](../winding/replace.md)，$A_R=Q_{6R}\setminus Q_{2R}$。不假设 W。

## 结论

任给 $\delta>0$，可保留 $\mathcal F\subseteq\mathcal E$，$\bar d(\mathcal E\setminus\mathcal F)<\delta$。除[齐次正场单位 (2)](pressure.md#结论)及[真实指数质量 (5)](absorb.md#正密度的真实质量)外，在同一组指标上对每个 $0<c<C<\infty$ 有
$$
 \boxed{\begin{gathered}
    \sup_{j\in\mathcal F}\ \sup_{c s\le R\le C s}\mathcal T_R
                         <\infty,\\
    \lim_{T\to\infty}\limsup_{\substack{j\to\infty\\j\in\mathcal F}}
      \sup_{c s\le R\le C s}
           F_R(T H_R\mathbf1_{A_R})=0 .
 \end{gathered}}                                                   \tag{1}
$$
半径取正整数。第一式上界及第二式中达到固定小量所需的 $T$ 可以依赖 $c,C,\delta$。由[任意固定数目同号外腿的替换 (2)](../winding/replace.md#结论)，同一批半径允许硬内盒换到磁窗，对所需的每个固定荷数各有统一常数。原文这一替换的证明只用该次半径的检验。

## 虚角的长柱和短柱

对 $R\ge16$，取横截面 $[-4R,4R]^2$，长度 $n=2R+2$，$l=R+1$。以 $Z_n(\theta), b_q(n), t_n, \lambda_q, E_q$ 表示[扇区分解 (3)–(4)](../../lee/spectrum.md#传递算子)的量。由角度分解及 $0\le p_i\le1/2$，对 $v\ge1$ 有
$$
      c v\mathcal T_R
        \le\log[Z_n(-\mathrm i v)/Z_n(0)] .
$$
确实 $\log(1+p_i(\cosh v-1))\ge p_i\log\cosh v$，且 $\sum_i p_i=t_n=\mathcal T_R$。由谱比较
$b_q(n)\le b_q(l)\lambda_q^{n-l}$，取 $v=(n-l)\mu$。用[化学势变分式 (1)](../../lee/potential.md)得
$$
 \begin{aligned}
  Z_n(-\mathrm i v)
      &\le Z_l(0)\lambda_0^{n-l}
                     \exp((n-l)(8R+1)^2g_{\beta_\chi}(\mu)),\\
  \log[Z_n(-\mathrm i v)/Z_n(0)]
      &\le2\log(2)t_l+C R^3g_{\beta_\chi}(\mu).
 \end{aligned}
$$
第二行用短柱对齐边界的精确上界及长柱零荷基态下界。此处的角分解可在有限柱直接延拓到虚角，参见[角配分](../../lee/phase/angle.md)。短柱的 $t_l\le C\mathcal T_{\lfloor R/8\rfloor}$ 由[端面分片](../../lee/spectrum.md#较短柱体与纪录半径)。同样的分片在任意 $1\le r\le R/4$ 给
$$
              \mathcal T_R\le C(R/r)^2\mathcal T_r.                 \tag{2}
$$
把第一端分成 $O((R/r)^2)$ 片，每片放大成半径 $r$ 的硬内盒，另一端放大至四倍盒外，按[六面比较 (3)](../../os/vector/twist.md#把三维环带压到一个标准柱体)求和。

先按[空盒命中与质量 (6)](absorb.md#正密度的真实质量)保留 $\mathcal G\subset\mathcal E$，上密度损失小于 $\delta/3$。$\mu=c_0/s$ 时有 $g_{\beta_\chi}(\mu)\le C_0/s^3$。故对所有 $j\in\mathcal G$ 及充分大整数 $k$，令 $R=2^k s$，有
$$
       \mathcal T_{2^{j+k}}
            \le C_1 \big[2^{-k}\mathcal T_{2^{j+k-3}}+2^{2k}\big] .
                                                                    \tag{3}
$$
$C_1$ 不依赖 $j,k$。这里需要短柱上的费用只在右侧第一项出现。

## 只舍去小上密度

写 $a(n)=\log_2(1+\mathcal T_{2^n})$。对每个固定整数偏移 $b$，
$$
        \lim_{H\to\infty}
          \bar d\{j\in\mathcal G:j+b\ge0,\ a(j+b)>H\}=0.            \tag{4}
$$
先说明前缀内能有几次大下降。由 (2)，$a(n)-a(n-3)\le C_2$。对 $n=3,\ldots,N$ 的负增量绝对值求和至多 $C_3(N+1)$，因三条余数列分别望远镜求和且 $a\ge0$。由 (3)，对充分大 $k$，
$$
          j\in\mathcal G,\quad a(j+k)>2k+C_4
       \quad\Longrightarrow\quad a(j+k)-a(j+k-3)\le-k/2 .
$$
所以这些 $j$ 的上密度至多 $C_5/k$。

要退回固定偏移，先取大整数 $B$，再取 $k>|b|+10$ 充分大。记
$$
     \mathcal J=\{j\in\mathcal G:j+b\ge0,\ a(j+b)>H\}.
$$
若 $j,j'\in\mathcal J$ 且 $k-b+3\le j'-j\le B k$，则 (2) 从 $j+k$ 推至 $j'+b$，给
$$
       a(j+k)\ge a(j'+b)-2(B+1)k-C_6>2k+C_4
$$
只要 $H$ 取得足够大。因此除了上密度至多 $C_5/k$ 的情形，$\mathcal J$ 的每一点均无此后继。把指标分成长 $B k$ 的段，在每段中，无此后继者至多 $k+|b|+3$ 个，因从本段第一个此类点起算，随后再远的点都不在 $\mathcal J$。于是 $\bar d(\mathcal J)\le C_5/k+(k+|b|+3)/(Bk)$。先按所需精度取 $B$ 再取 $k,H$ 就得到 (4)。

对全部整数 $b$ 使用总和小于 $\delta/3$ 的密度额度，每项通过去掉有限前缀使前缀比例也不超过额度。保留的集合有 (1) 第一式。确实对任何 $c,C$，只需固定 $b$ 使 $2^b<c/4$，再用一次 (2)。未删除的有限前缀单独扩大常数。

## 从有界柱曲率到小混合压强

给定 $c,C$。以刚得到的曲率界，在全部 $c s\le R\le C s$ 上有
$$
            F_R(v\mathbf1_{A_R})
                  \le C_{c,C}\exp[-c' R m_T(v)]
                  \qquad(v>0).                                    \tag{5}
$$
这里 $m_T$ 是齐次背景中的横向指数质量。具体沿用[两处硬端的横向配对 (3)–(4)](mass.md#正背景下两处硬端的横向配对)。该证明只在两端各自的近侧镜像上用了标准柱曲率上界。两张硬壁半径为 $2R,6R$，外壁取一面片，镜子在轴坐标 $3R,5R$ 处，每端到自己镜像的投影间距至少 $2R$。于是所需每份零背景硬端曲率都可将一个支撑分片到半径 $\lfloor R/8\rfloor$ 计费，只用第一式。正背景的奇谱、混合压强上盖、固定壁换图均只需该次几何。不用任意小半径的曲率界。

最后需要在 $\mathcal G$ 中向内返回。对任意给定 $k_0\ge1$，只舍去任意小上密度即可令保留的每个充分大 $j$ 有
$$
           k_0\le k\le K(k_0),\qquad j-k\in\mathcal G .
$$
事实上在 $\mathcal G$ 内缺少这一回看的指标上密度至多 $k_0/K(k_0)$，按长 $K(k_0)$ 的段由第一个无前驱者计数即可。为所有正整数 $k_0$ 分配总额小于 $\delta/3$，仍用前缀比例截断。令 $r=2^{j-k}$，则 $m_T(H_r)\ge c_*/r$，$c_*$ 对所有这些返回统一。给定精度先取 $k_0$ 大，使 (5) 在 $v=H_r$ 时至多为该精度。因 $H_r/H_R\le(R/r)^3$ 对 $r\le R$ 成立，固定的 $T=(C2^{K(k_0)})^3$ 足以使 $T H_R\ge H_r$。用质量单调性再用 (5) 即得 (1) 第二式。

本结论只控制选定纪录集的固定比例邻域。尚未将 (1) 推至任意格距。
