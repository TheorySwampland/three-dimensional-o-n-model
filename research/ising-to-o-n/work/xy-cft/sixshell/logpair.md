# 两枚真实低权标记在三次层的对数项

**原格研究推导，待复核。** 在[互离读数 (3)–(4)](merge.md#同一盒的两枚)中取一只固定紧内盒 $A$。令 $L=\log(\mathrm e/d)$，取 $\ell\to\infty$ 满足
$$
       \ell=o(L),\qquad \ell\|M_3(t(R))\|\to0,\qquad
                                \epsilon=e^{-\ell} .
$$
这里 $M_3$ 用实际有限带定标。荷的方向和 $I,\Phi$ 如前页，$\kappa=4\pi/3$。对每个 $d_\chi=3$ 的非磁荷，令
$$
 w_\chi=\sum_{\alpha,\beta\in I,\ \alpha\beta=\chi}
              c_\alpha c_\beta C_{\alpha\beta\bar\chi},\qquad
                   w=\sum_{\chi\ne1,\ d_\chi=3} w_\chi v_\chi .
$$
$C_{\alpha\beta\bar\chi}$ 是最低标量的三点常数，两点取单位距，无穷远一腿乘回距离的六次方。这是有序求和。由[正底配对 (1)](../fixed/fusion.md#结论)，当且仅当 $\chi\in I^2$ 时 $w_\chi>0$。

## 结论

对任意预定小 $\eta>0$，有实际平面函数 $B$ 使
$$
 \boxed{\quad
   \|B\|_\infty\le d^{-\eta},\qquad
   \left[\frac{U^2 P(H_\epsilon\mid\Pi)-B}{\ell}\right]
        =2\pi \kappa\sum_\chi w_\chi W_{\chi,A} .
         \quad}                                                     \tag{1}
$$
$W_{\chi,A}=\kappa^{-1}\int_A\psi_{\chi,x}\,d^3x$ 如[单盒检验 (1)](../fixed/test.md)。这里 $B$ 扣去磁项，包括两枚共轭荷合并给出的真空项。它的真实上确界足以在任一非磁的稀有整面上去掉它。可允许 $H_\epsilon$ 只查满足 $\epsilon<|p-q|/R<h_0$ 的低权对，$h_0>0$ 任意固定。

## 高度为固定幂的插入

在距当前时刻 $O(L)$、仍有充分左右余量的一处取单位 $s$。$X$ 支在中心 $s/8$ 盒内，$m_{s/8}(X)+m_s(X)\le C$ 且 $\|X\|_\infty\le d^{-D}$，$D$ 任意预定常数。以[共同远壁行 (1)–(3)](../extended/terminal.md#一张固定的远壁)取至三次的完整坐标 $b_q=\lambda_{q,t(s)}X$。末壁先留出足够大的固定倍数 $L$。则对某 $\tau>0$，
$$
                 \sum_{q<3}|P_{\rm x} b_q|\le d^\tau .             \tag{2}
$$
给出定量理由。取 $\sigma\in(0,\gamma/20)$ 充分小，$\Delta\in(0,1]$ 不大于三以下的能隙，$\tau=\sigma\Delta/4$。放大到 $S=s d^{-\sigma}$ 处的单位。各系数为
$$
       b'_q=d^{\sigma q} T_q(t(s),\sigma\log(1/d))b_q
$$
且剩余 $m_S$ 至多 $C d^{(3+\delta)\sigma}$，$\delta>0$。各 $b_q$ 有界。整段换算及逆范数都是 $d^{-o(1)}$，非磁与磁间费用至多 $d^{\gamma-o(1)}$，见[逐步累加 (4)](cubic.md#三只计费壁和同一份高带)。若 (2) 失败，则有
$$
        D'=\sum_{q<3}|P_{\rm x} b'_q|
                 \ge d^{3\sigma-\sigma\Delta/2}.
$$
将至三的全部磁项按[分块制备 (4)](../activation/block.md#对真实列和换算的结论)换成 $Y$，其真上确界至多 $d^{-\eta}$，$m_S$ 误差至多 $d^{\gamma-\eta}$。可先在一只小固定倍数的壁上制备，再送到 $S$。于是 $(X-Y)/D'$ 有界于 $m_S$，高度至多 $d^{-(D+3\sigma+1)}$。它在 $S$ 单位的物理极限只留一组不全为零的三以下非磁点，因为 $|b'_3|\le d^{3\sigma-o(1)}$。在任一更远固定热面上仍不全为零，由[热板的单射性](../fixed/board.md#结论)即知。这违反[有限高度消去 (1)](../extended/admissible.md#结论)，所用窗口至真实访问右端的长度除以 $L$ 趋向无穷。证得 (2)，各处同一段上的常数可由取最坏序列得到。

## 从相对距离向固定壁传递

写 $r=|p-q|,\ h=r/R$。位置 $p/R,q/R\in A$。取小固定 $c>0$ 使每枚中心的 $4cR$ 盒离开 $\Pi$。只须考虑 $\epsilon<h<h_0$，$h_0<c/100$ 固定，因为更远的对由[固定距离 (4)](merge.md#同一盒的两枚)在乘 $U^2$ 后二阶有界。以下均以 $p$ 为中心，令
$$
          X_{pq}=r^6 U^2\mathbf1_{E_p}\mathbf1_{E_q},
                       \qquad s=32r .
$$
取各自 $r/100$ 的小壁。[纯三次近似 (2)–(3)](seed.md#先给同一份末壁行)给
$$
   m_{r/100}\left(r^3 U\mathbf1_{E_p}-W_3^p(t(r))v\right)=o(1)
$$
于该范围一致，第二位置亦然。对 $X_{pq}$ 可把两壁同时切出，故有 (2) 的两处 $m$ 上盖，且在这两处以实际点词代替 $X_{pq}$，误差为 $o(1)$。所用 $m$ 是先给到外真角壁作条件预测，因两小壁皆在其内，撤去内部预测后即在外壁的四倍自由盒内同时删边。逐值高度至多 $r^6 U^2\le d^{-D}$，取 $D>2\gamma+6\alpha+1$。

用这个 $X_{pq}$ 的 $b_j$，有
$$
                          P_{\rm x} b_3=32^{-3} w+o(1) .            \tag{3}
$$
确实先在 $r$ 单位取任一收敛方向 $(q-p)/r$。在两腿固定分离的极限点词上，远壁行读出它的真实径向低层坐标。按[末壁行的几何和 (2)](../extended/terminal.md#一张固定的远壁)先取任意多固定步，使用同一批实际点行的极限，再由统一几何尾去掉截断，见[固定点词的系数](../extended/small.md#一组真一阶很小的初端制备)。在 $r$ 的单位中，两点为 $0$ 和单位向量，因[乘积荷的底能](merge.md#固定数目的位置)，非磁三次只可能在 $d_\chi=3$ 的正底上，故系数由对应无穷远正底检验给出。三枚都是标量，系数与方向无关，恰为 $w_\chi$。变为 $32r$ 单位乘 $32^{-3}$。这也证明对全部位置和方向的一致性。

将至三的完整带从 $s$ 传到 $cR$ 壁，按 $R$ 单位的点行写系数。于是有 $\tau'>0$ 与平面函数 $B_{pq}$ 满足
$$
 \begin{aligned}
     &\|B_{pq}\|_\infty\le d^{-\eta/2},\\
     &\left\|E_P[X_{pq}\mid\Pi]- B_{pq}
                -h^3 E_P[W_3^p(t(R)) w\mid\Pi]\right\|_2\\
     &\hspace{50mm}\le C_c h^{3+\delta}
                          + d^{\tau'} +o(1) h^3 .
 \end{aligned}                                                       \tag{4}
$$
第一项用[扣尽带 (3)](../extended/terminal.md#扣尽全带后的衰减)，并在 $cR$ 壁与镜侧同时切盒。第二项含 (2)、各交叉块和把所有磁项换成模至多 $d^{-\eta/2}$ 的读数在平面的预测 $B_{pq}$ 所付的 $m$ 误差。这里分块制备取更小的预定损失，固定倍数定标有共同上盖，$\tau'$ 例如可取 $\tau/2$。最后一项来自 (3) 和 $T_3(t(s),\log(R/s))=1+o(1)$，后者在所许 $\ell$ 上成立。因此余项中的 $o(1)$ 在整段一致。

## 求和

将 (4) 乘 $r^{-6}$，按无序对求和，$B$ 取 $B_{pq}$ 同样的和。由每个二倍距离段至多 $C_A R^6 h^3$ 对，得
$$
 \begin{aligned}
           \|B\|_\infty&\le C_A d^{-\eta/2} e^{3\ell}\le d^{-\eta},\\
        \text{二阶总误差}&\le C_{A,c}+C_A d^{\tau'}e^{3\ell}+o(\ell)
                                        =o(\ell).
 \end{aligned}
$$
主项用有序对乘 $1/2$，每次以第一处为中心作 (4)。对 $p/R$ 在 $A$ 的固定紧内部分，
$$
         \frac1\ell\sum_{q/R\in A,\ \epsilon R<r<h_0R}
                        r^{-3}\longrightarrow4\pi .
$$
用每个单位格胞同其中心的 $r^{-3}$ 差至多 $C r^{-4}$，首尾两层的边误差为 $O(1/(\epsilon R))$。触到盒边以后的距离段总和由所留内距决定，和 $\ell$ 无关。靠近边界的 $p$ 一律用 $C\ell$ 上盖，先去掉任意小的固定边层。各中心的平面预测二阶有共同界且强连续地趋向热向量，故总主项除以 $\ell$ 后给
$$
      2\pi\int_A\sum_\chi w_\chi\psi_{\chi,x}\,d^3x .
$$
最后用[三见证 (3)](merge.md#同一盒的两枚)将计数换成真实事件，证明 (1)。
