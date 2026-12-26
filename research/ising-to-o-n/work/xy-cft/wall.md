# 只在中间加正场的三荷检验

**条件定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的零场自由极限。假设有[非零全格距磁极限](normalization.md)，磁场共形且有[标准柱曲率界](../os/vector/twist.md)。用[全正边界估计](crown.md)的 $g_n,b_n,k_j(n),m_j(n)$，置 $c_n=\sqrt{k_3(n)}$。$L_j$ 是磁词径向荷谱底，$D_2=L_2$。

设 $A=Q_r,\ B=\partial Q_{8r}$。在 $Q_{6r}\setminus Q_{2r}$ 取非负纵场
$$
          h^{r,t}_i=\frac{t}{r^3\sqrt{g_r}}\,w_t(i/r)
$$
其中每个固定 $t$ 的剖面有界且分片连续，可取整个环的指示函数。对任意有限支撑纵场 $h\ge0$，$Z(h)=\langle e^{h\cdot\Re z}\rangle$。以 $A,B$ 也表示在相应集合上取趋于正无穷的纵场，定义
$$
          F(A,B\mid h)=\log\frac{Z(A+B+h)Z(h)}
                                          {Z(A+h)Z(B+h)} .
$$
这是先取比再取两端硬钉扎极限。

若
$$
          \boxed{\qquad \inf_{t>0}\limsup_{r\to\infty}
                    F(A,B\mid h^{r,t})=0 ,\qquad}                    \tag{1}
$$
则[三荷幂降与二荷严格端点](third.md)均成立，即对每个 $\epsilon>0$
$$
         k_3(n)\lesssim_\epsilon n^{-2L_3+\epsilon},\qquad
         k_3(n)g_n/b_n^4\lesssim n^{-\delta},\qquad
         2\Delta<D_2<3/2
$$
其中 $\delta>0$。不需单环匹配、应力或对逆密度的可积性假设。由[任意背景混合压强 (14)](../ising-ii/weak.md#任意背景下的两点界)，(1) 的一个充分条件是
$$
         \inf_{t>0}\limsup_{r\to\infty}
                 A^{\mathsf T} K_{A+B+h^{r,t}} B=0,                 \tag{2}
$$
$K$ 为横向二点，仍在有限场中计算后取硬极限。这是一次实际横向贯穿的检验。尚未证明 (1) 或 (2)。

## 一端锁角，另一端保留真三荷

取 $y=N e_1$，$N\ge100r$。记 $\mu_A(y)=\langle z_y^3\rangle_A$。给定 $\partial Q_r$ 后，内外独立，内端条件均值模由 $m_3(r)$ 控制。外端条件均值模由[全对齐比较](../ising-ii/annulus/twist.md#任意角度与全对齐比较)至多为 $\mu_A(y)$，故
$$
                       k_3(N)\le m_3(r)\mu_A(y).
                                                                    \tag{3}
$$
取 $h=h^{r,t}$。由 Ginibre 及给定 $B$ 后的外部核，
$$
 \boxed{\quad
      \mu_A(y)\le\langle z_y^3\rangle_{A+h}
           \le\langle z_y^3\rangle_h+
               2m_3(\lfloor N/2\rfloor)
                            (e^{F(A,B\mid h)}-1).
       \quad}                                                       \tag{4}
$$
事实上从 $h$ 加上 $A$ 时，$B$ 上边缘的密度比至多为 $e^{F(A,B\mid h)}$。给定 $B$ 的任意角表，新增非负场指数的条件均值在 $B$ 全正时最大。逐项展开指数的非负 Fourier 系数，对每一项应用全对齐比较即可，已有的 $h$ 保持原位。再除以新增指数的无条件均值得到所述比值上界。于是两边缘的 $L^1$ 距离至多为 $2(e^{F}-1)$。两份外部条件核相同，且 $y$ 周围有半径 $\lfloor N/2\rfloor$ 的无场盒，故 (4) 成立。

## 磁场指数的反射范数

固定 $N/r\to M\ge1000$，$r\to\infty$。则
$$
       \limsup \frac{\langle z_y^3\rangle_h}
                         {c_{\lfloor N/2\rfloor}}
                    \le (C/M)^{L_3},                                \tag{5}
$$
常数与 $t$ 及非负剖面的大小无关。

取 $x_1=\lfloor N/2\rfloor$ 为反射面，$z_y^3$ 一侧的反射范数至多是分母。另一侧是
$$
                    U_h=\exp(h\cdot\Re z)/Z(h)
$$
投到内部荷 $-3$ 的分量。对每个固定 $t$，其反射范数收敛到单位 $r$ 下相应磁场指数读数在 $x_1=M/2$ 处的反射范数。由全格距磁收敛及 Wick 一致指数矩即得，分片连续窗可由二点型逼近。

在极限中先取半径 $32$ 的球。$U_h$ 对应的指数用磁场写成 $U=e^{X_f}/\mathbb E e^{X_f}$，$X_f$ 是非负窗对第一分量的配对。支集在欧氏半径 $2$ 至 $6\sqrt3$ 内。球反演将它送到另一非负窗 $f'$，支集在半径 $98$ 以外。由共形性及[两组正源的混合压强](../os/vector/twist.md#把三维环带压到一个标准柱体)，
$$
                 \|[U]\|_{32}^2
                 =\frac{\mathbb E e^{X_f+X_{f'}}}
                         {\mathbb E e^{X_f}\,\mathbb E e^{X_{f'}}}
                    \le C_0 .
$$
确实先把这两个固定窗在原格用正场读取，第一窗支在 $Q_{12r}$ 内，后一窗在 $Q_{48r}$ 外，再取极限。故 $C_0$ 不依赖幅度，也不依赖剖面的形状。
投到 $-3$ 荷，按[径向嵌入](stress/radial.md)把球同心扩大到 $M/4$，再嵌入分隔半空间，范数至多 $C_0^{1/2}(128/M)^{L_3}$。这里指数属于磁词空间，由概率 $L^2$ 中的多项式逼近和反演正性可知。故有 (5)。

## 两个不同半径的递推

取 $r=\lfloor N/M\rfloor$。合并 (3)–(5) 和[全正边界上界](crown.md)，用轴向三荷的单调性，取固定 $0<d<1/4$ 足够小，则
$$
 \limsup_{N\to\infty}
     \frac{k_3(N)}{c_{\lfloor dN/M\rfloor}c_{\lfloor dN\rfloor}}
       \le C\left(M^{-L_3}
             +\limsup_{r\to\infty}(e^{F(A,B\mid h^{r,t})}-1)\right).
                                                                    \tag{6}
$$
分母与 $t$ 无关，因此 (1) 直接删去末项。不用对任意两个三荷尺度假设相对增长。

对 $0<p<L_3$，将 (6) 的分子改为 $(N^p c_N)^2$，分母两个 $c_n$ 各改为 $n^p c_n$，则右边至多 $C_p M^{p-L_3}$。取充分大的固定 $M$，便在全部充分大 $N$ 上有
$$
                N^p c_N\le\max_{1\le n<N} n^p c_n .
$$
故 $c_N\lesssim_p N^{-p}$。再按[三荷谱隙与卷积下界](third.md#单点的迭代)得其余结论。

若只为排 $D_2=3/2$，在 (6) 中取一个 $2D_2-\Delta<p<L_3$ 即够。因此只要先选足够大但固定的 $M$，再有一个固定非负窗使 $F$ 的上极限小于相应正门槛即可。
