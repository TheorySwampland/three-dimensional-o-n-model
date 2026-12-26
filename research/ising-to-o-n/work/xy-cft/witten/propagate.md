# 单镜范数向完整外部的传递允许本尺度只有高矩

**条件原格引理，研究推导待复核。** 三维零场自由 XY 取 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。以下给[真盒位移](../channel/spacing.md)和[固定阶后验矩](../channel/power.md)补一种起始条件。它适用于先在本尺度的真壳上预测过的中心化读数。

## 条件与结论

$Q_s$ 是最大范数格盒，$s\ge1$ 整数。$F$ 支在 $Q_s$，每只格盒上有界，但不要求共用上确界。$\tau_x$ 表格平移，$\partial^\nu$ 是对 $x$ 的单位前向差分，$k=|\nu|$。假设
$$
 \begin{split}
        \|F\|_{p,Q_{4s}}&\le C_p \qquad(1\le p<\infty),\\
        t_h(F)^2&=E[F\overline{\vartheta_h F}]
                              \le C u(h)^2 \qquad(h\ge C_*s) .        \tag{1}
 \end{split}
$$
首行用 $Q_{4s}$ 的自由图，第二行是全格用某一固定坐标法向的反射，$\vartheta_h$ 表高度 $h$ 处的格镜面。正单位 $u$ 满足 $u(s)=1$，并对某个 $0<\alpha<3/2$ 有
$$
             u(m)\le C(n/m)^\alpha u(n),\qquad
             u(n)\le C u(m)\qquad(s\le m\le n).                     \tag{2}
$$

令 $\mathcal E_R$ 为 $Q_R$ 的真外部，可含边界，取全格或 $Q_{4R}$ 的自由图。则每个固定 $1\le p<\infty$ 和 $\nu$ 都有
$$
 \boxed{\qquad
       \|E[\partial^\nu\tau_x F\mid\mathcal E_R]\|_p
                   \le C_{p,\nu} R^{-k}u(R)
  \quad (|x|_\infty\le R/32,\quad R\ge C_\nu' s) .
 \qquad}                                                            \tag{3}
$$
常数只用到固定有限多个输入矩。特别在 $s$ 随格距增长、$u(R)$ 依赖 $s$ 时，只须上面的常数统一。

## 起始半径的差分

在原图 $Q_{4R}$ 中，$R$ 为 $s$ 的充分大固定倍数。对 $F$ 在 $|F|\le 2$ 以及 $2^m<|F|\le2^{m+1}$ 上分层，分别记为 $F_0,F_m$，$m\ge1$。按[固定比例删边](../../ising-ii/annulus/twist.md#任意记录与删边集合)先在内核位置切出 $Q_{4s}$，有
$$
       f_m(x)=E[\tau_x F_m\mid\mathcal E_R],\qquad
       \sup_{|x|\le R/8}\|f_m(x)\|_1\le C_N 2^{-mN}
$$
对每个 $N$ 成立。另一方面，[不取任何投影的全阶差分 (1)](../channel/spacing.md#完整包围外部下真盒位移的全阶尺度界)给
$$
                \|\partial^\lambda f_m(x)\|_1
                          \le C_\lambda 2^m R^{-|\lambda|}.
$$

在自由参考中对小平移可先投到平移后半径 $R/2$ 的壳，再切出其四倍自由盒，如[位置平均 (6)](../channel/power.md#同时使用低阶大矩和高阶小矩)。以上各式只须在足够小的固定比例位置范围中用。

若 $k>0$，取 $\ell=\lfloor c_k R\,2^{-2m}\rfloor$，$c_k$ 足够小。对 $\ell\ge1$，将每次差分配上一份同方向长 $\ell$ 的均匀平均核，两者合成后算子一阶范数至多 $2/\ell$。去掉这 $k$ 份平均与原差分的误差按一步步平移至多为 $C_k\ell$ 乘最高 $k+1$ 阶差分界。因此
$$
       \|\partial^\nu f_m(0)\|_1
          \le C_{k,N}(\ell^{-k}2^{-mN}+\ell\,2^m R^{-1-k})
          \le C'_k 2^{-m} R^{-k}
$$
只须 $N\ge2k+1$。若 $\ell=0$ 则 $R\le C_k 2^{2m}$，直接用零次估计即可。求和得起始半径 $\|\partial^\nu E[F\mid\mathcal E_R]\|_1\le C_k R^{-k}$，这里差分只对内端作。$k=0$ 用 (1) 即可。

## 从单镜到一阶矩

取 $s_0$ 为上述起始半径。由[位置差分与反射范数 (5)](../channel/spacing.md#位置差分与反射范数)，在 $h\ge2s_0$ 有
$$
         t_h(\partial^\nu F)\le C_k h^{-k} u(h).
$$
对差分后的读数使用[单镜到壳 (11)](../screen/crossbox.md#任意幂的传递)，指数 $b>k+\alpha$。$m_R$ 记原点居中的 $Q_{4R}$ 自由图中给定 $\partial Q_R$ 后的一阶预测范数。则
$$
   m_R(\partial^\nu F)
     \le C_{k,b}\left[(s_0/R)^b s_0^{-k}
                   +\max_{2s_0\le h\le R}(h/R)^b h^{-k}u(h)\right]
     \le C'_k R^{-k}u(R).
$$
这是 (2) 的直接应用。对全格或更大自由图的稍偏中心，照前节切出较小壳及其四倍自由参考，得 (3) 的一阶版本。

## 空间平均的整数矩

先限制 $n\ge c_0 s$，$c_0$ 固定充分大。写
$$
        B_n=\frac1{u(n)|Q_n|}
            \sum_{x\in Q_n}\left|E[\tau_x F\mid \partial Q_{2n}]\right| .
$$
预测以原格内核计算。以全格或以本盒为心的 $Q_{128 n}$ 自由参考计算其矩。每一项可先在该点同心的半径 $\lfloor n/2\rfloor$ 壳上预测，由上一节得 $E B_n\le C$。若 $n/s$ 保持有界，则由 (1)、删边与 Jensen 有所有固定阶的界。

按整数 $p\ge2$ 归纳。对大整数 $K$，取 $l=\lfloor n/K\rfloor\ge c_0 s$，用[位置平均的分色递推 (3)](../channel/power.md#先控制给定同一张壁后整组位置的和)及 (2) 得
$$
        B_n\le E\left[C K^{\alpha-3}\sum_i B_{l,i}
                                       \,\middle|\,\partial Q_{2n}\right].
$$
子盒共 $O(K^3)$ 个，分成固定色数，同色的各自 $128l$ 自由参考盒互离。$B_{l,i}$ 用自己的中心和 $2l$ 壳。对右侧先条件 Jensen，按色分开后取 $p$ 次幂展开。若一项含至少两个不同子盒，则每个指数都小于 $p$。用[多盒删边比较](../smoothing/sum.md#两个比较)控制在独立自由参考的乘积矩上，允许常数依赖 $K,p$，由归纳已有界。

只含一只子盒的项则**单独切出这一只**，常数不依赖 $K$。以 $M_n$ 记 $E B_n^p$ 在两个参考中的较大值，便有
$$
              M_n\le C_p K^{3-p(3-\alpha)} M_l+C_{K,p}.
$$
因 $\alpha<3/2$，首项系数可以选为小于 $1/2$。较小 $n$ 用固定比例的高矩起点。按 $n$ 归纳即得 $M_n\le C_p'$。这里改用整数矩递推，避免要求归一化后的原读数有共同上确界。

## 恢复点值

对 $\partial^\nu E[\tau_x F\mid\mathcal E_R]$ 用[低频与差项 (4)–(6)](../channel/power.md#同时使用低阶大矩和高阶小矩)。在卷积尺度 $l\le c R$，把差分移到卷积核。由上节和 Jensen，在 $2p$ 阶至多付
$$
             C_{p,k} l^{-k}u(R)(R/l)^\alpha .
$$
确实核的模至多 $C l^{-k-3}$，支在半径 $C l$，可先把这些位置一起投到半径 $2C l$ 的真壳，再用 $B_{\lceil C l\rceil}$ 的矩。$l<c_0s$ 时由 (1)、(2) 及删边直接估计。差项的一阶范数则由 (3) 的高阶一阶矩版本至多为 $C_b R^{-k}u(R)(l/R)^b$，因所用的两档之差可取到 $b$ 阶消矩。取 $b>(2p-2)(k+\alpha)$ 后，插值到 $p$ 仍有 $l/R$ 的严格正幂，按二幂格求和即得 (3)。
