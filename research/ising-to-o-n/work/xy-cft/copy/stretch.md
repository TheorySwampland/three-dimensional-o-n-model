# 临界权下允许次指数的额外增长

**条件定理，研究推导待复核。** 三维零场自由 XY 于 $\beta_\chi$ 只加 [W](../normalization.md)，采用[一枚磁热腿](critical.md#标量判据)的 $D_s[g]$、$g_t=e^{-tH}\gamma,\ g=g_1,\ H=\mathsf M^2/4,\ Q=R^2$ 及 $d=\Delta-1/2$。以下改进该页的标量条件，不加压强或角向域条件。

## 结论

若
$$
 \boxed{\quad
   \log\left(2+\int_0^T e^{-(1-2d)s}D_s[g]\,ds\right)
                                      =o(T^{1/5}),
       \quad}                                                       \tag{1}
$$
则全阶磁共形。特别允许任意固定次数的多项式增长。仍未在实际 XY 取得 (1)。

更具体地，令 $A_\eta$ 为[略低门槛的参照能量](near.md)，收缩指数 $h=d-\eta/2$。用
$$
      B_\eta=1+A_\eta[g]
            =1+\lambda_\eta\int_0^\infty e^{(2d-\eta)s} H[U_sg]\,ds .
$$
下述两条合用就足够，第二条只用某一列。
$$
 \begin{gathered}
       \log B_\eta=O(\eta^{-\alpha})\qquad
                        (\eta\downarrow0,\ \text{某个 }0<\alpha<1),\\
       \liminf_{\eta\downarrow0}\eta^{1/4}\log B_\eta=0 .
                                                                    \tag{2}
 \end{gathered}
$$
由[热终点的轨道积分](../modulus/one.md#从热终点取出一条轨道)，(1) 给这些轨道存在，且 $\log B_\eta=o(\eta^{-1/4})$。确实将 (1) 内的前缀上界取为 $C_\epsilon\exp(\epsilon T^{1/5})$，对 $\eta e^{-\eta T}dT$ 积分。用
$\sup_{T\ge0}(\epsilon T^{1/5}-\eta T/2)\le C\epsilon^{5/4}\eta^{-1/4}$
再令 $\epsilon\downarrow0$ 即得。

## 逐尺度改变参照能量

由[真实热方程低谱的末节](low.md#小半径估计)，同一函数
$$
                         M(u)=\|e^{-u Q}g\|^2
$$
对所有充分小的 $\eta>0$，所有 $u\ge1$ 都有
$$
           u^2 M'(u)+(d-\eta/2)u M(u)
                                 \le C_d \sqrt u\,B_\eta .           \tag{3}
$$
常数在 $0<\eta<d$ 一致，因为高斯乘子界逐项按 $\lambda_\eta$ 归一过的权积分取得。各 $\eta$ 的低谱空间可以不同，左端的 $M$ 始终是同一份真实质量上的曲线。

写 $x=\log u,\ m(x)=e^{dx}M(e^x)$，则
$$
                   m'(x)\le \tfrac\eta2 m(x)
                                   +C_d e^{-(1/2-d)x} B_\eta .
$$
固定 $1<\beta<1/\alpha$，对充分大的 $x$ 取 $\eta=x^{-\beta}$。由 (2) 第一条，右端第二项至多 $C_d e^{-(1/2-d)x/2}$，而 $m$ 的系数在无穷远可积。故 $m$ 一致有界，再用伸缩得
$$
       \boxed{\qquad \|e^{-uQ}g_r\|
               \le C\,r^{-d/2}(1+ur)^{-d/2}
                               \qquad(r>0,\ u\ge0).
                \qquad}                                            \tag{4}
$$
这里没有把固定 $\eta$ 下幂次估计的常数直接送到端点。

## 混合内积至多损失一个对数

沿 (2) 第二条的序列，采用[混合误差公式 (3)–(6)](critical.md#真实热方程的误差)，固定 $\int f=1$ 的光滑平均核，记
$$
             B(s)=c\langle g_{1-s},W_s\rangle,\qquad 0<s<1.
$$
对 $0<s\le1/2$ 在该文 (6) 的积分式中，取 $v=g_{1-s}$，$v_t=e^{-(1/s-1/t)Q}v$，$t\ge s$。由 (4)，对 $u=1/s-1/t$，
$$
       \|v_t\|\le C(1+u)^{-d/2},\qquad
       \sqrt{H[v_t]}\le C(1+u)^{(1-d)/2}.
$$
第二式由真实切开式，
$$
  H[v_t]=\Re\langle H v,e^{-2uQ}v\rangle+u^2 Q[e^{-uQ}v]
                      \le C+C u\|e^{-uQ/2}v\|^2 .
$$
此处 $1-s\ge1/2$，$\|H v\|$ 一致有界。

使用该文的 (3) 及 $c\le C_f$，得
$$
 |B'(s)|\le C_f s^{-d}\int_s^\infty
    \left(\sqrt\eta\,t^{(d-3)/2}(1+u)^{(1-d)/2}
          +\eta^{1/4}t^{d/2-2}(1+u)^{-d/2}\right)dt .
$$
第一项用 $u\le1/s$。第二项取 $t=sy$，有
$(1+u)^{-d/2}\le s^{d/2}(1-1/y)^{-d/2}$，而
$\int_1^\infty y^{d/2-2}(1-1/y)^{-d/2}dy<\infty$。故
$$
               |B'(s)|\le C_f\eta^{1/4}/s .
$$
在 $s\ge1/2$ 仍用该文 (7)。于是对 $0<\tau<1/2$，
$$
                    \int_\tau^1 |B'(s)|ds
                          \le C_f\eta^{1/4}\log(2/\tau).             \tag{5}
$$

## 在短时刻换回参照热腿

还须改善 $B(\tau)$ 中 $W_\tau$ 换成 $w_\tau$ 的误差，不能仅用其原范数。由[同阈值谱序](../modulus/rebuild.md#有限传播给整个一次半径谱序)，在 $0<\tau\le1/2$ 有
$$
             \|e^{Q/(2\tau)}w_\tau\|\le C_d\,\tau^{-d/2} .
$$
这由半径的递增函数与一次高斯比较即可。$W_\tau=Z_f w_\tau$ 有同一上界乘 $\|f\|_1$，因 $Z_s$ 与 $Q$ 交换。结合[伸缩比较 (5)](near.md#两种伸缩在热腿上接近)，在半径谱上用 Cauchy 得
$$
         \|e^{Q/(4\tau)}(W_\tau-w_\tau)\|
                           \le C_f\eta^{1/8}\tau^{-d/2}.
$$
将另一半高斯用于 $g_{1-\tau}$，(4) 给范数至多 $C\tau^{d/2}$。因此所需替换的配对误差至多 $C_f\eta^{1/8}$，一致于 $\tau$。

现在取 $\tau=\eta B_\eta^{-2/(1-d)}$。由 (2)，(5) 趋零，且 $B_\eta\tau^{1-d}\to0$。所以[原来的端点比较 (8)–(9)](critical.md#混合内积的两个端点)的误差全趋零，给
$$
       \lim_{\eta} c^2 2^{-d}
           =\lim_{\eta} c\langle g_{1/2},w_{1/2}\rangle
           =\langle g,\gamma_f\rangle .
$$
再让 $f$ 的支撑向零缩小，按[回到真实磁点](critical.md#让时间平均回到磁点)的对角列得到真实磁高斯的半径取等和全阶磁共形。
