# 单磁迹一次项在整面上的负时间阶

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 取 W、U。用[整面上的单枚腿](leg.md)、[逐级夹层的二阶以下矩](array.md#一枚线性磁腿)、[孔外光滑核](../twoleg/exterior.md)和[整个三维外域的点值](../membrane/outside.md)。结论给整片有界密度窗在带外的矩界，利用了磁迹在切向两维上的积分。

## 结论

固定法向 $e$。在其零面 $X$ 取单色线性磁迹 $A=\Phi(a)$，$a$ 支在固定切向盒内，$\|a\|_\infty\le1$。令 $U_s(A)=s^{-1}L_s(A)$，$s>0$。以下 $P_t=e^{-tH}$ 为整面条件半群。令
$$
     \mathcal S_t=\mathcal M\{(x,z):|z|>t\},\qquad
                   \Pi_t=E[\ \cdot\mid\mathcal S_t].
$$
有某个固定 $m>1$，可取任意充分接近一的此类数。记
$$
                  \alpha=\Delta-\tfrac12,\qquad
                  \beta=\frac{m\alpha}{m-1/2},\qquad
                  b_*=\frac{2}{1+\alpha/(m-1/2)} .
$$
则 $\beta<2\Delta-1<1/2$，$b_*>4/3$。取任意 $1<b<b_*$，$\epsilon>0$。

* 对每个 $t>0$，$\Pi_t U_s(A)$ 和 $P_t U_s(A)$ 在 $s\downarrow0$ 时分别于 $L^b$ 强收敛至 $Y_t(A)$ 和 $Z_t(A)$，且
  $$
       \boxed{\quad
          \|Y_t(A)\|_b+\|Z_t(A)\|_b
                       \le C_{b,\epsilon}(t\wedge1)^{-\beta-\epsilon}.
       \quad}                                                       \tag{1}
  $$
  上界也适用于收敛前的量，常数与 $0<s\le1$ 无关。$Y_t$ 是外域点值 $\Gamma_x$ 在带外的代表对 $a(x)$ 积分所得的同一个变量。$Z_{t+u}=P_u Z_t$，且有界 $g$ 满足 $E[gZ_t]=\ell(P_tg,A)$。这里 $\ell$ 按单腿极限使用，并不要求 $g$ 有磁词代表。
* 对每个 $\sigma>\beta$ 存在 $w_\sigma(A)\in L^b(X)$，使
  $$
        \boxed{\quad
             Z_t(A)=(1+H)^\sigma P_t w_\sigma(A),\qquad
             \|w_\sigma(A)\|_b\le C_{\sigma,b}.
             \quad}                                                 \tag{2}
  $$
  以此意义，整面积分后的一次项有严格小于半阶的负时间阶。此处 $H$ 作用在 $L^b$ 半群上，没有得出二阶反射空间中同样的分布界。

## 带外对偶的快慢两界

先取任意 $V$，$|V|\le1$，只读 $\mathcal S_t$。令 $f=E[V\mid X]$。由[三维外域的总变差 (1)](../membrane/outside.md#结论)，存在固定 $p>2$，使对 $u<t/32$ 和任意 $x$ 有
$$
          \|f-f_{x,u}\|_p\le C(u/t)^m,\qquad
               f_{x,u}=E[f\mid\mathcal O_{x,u}].                    \tag{3}
$$
确实 $V$ 在以 $(x,0)$ 为心、半径 $t/2$ 的方盒外部可读。先用二阶总变差，再与确定上界二插值，使 $m$ 充分接近一。只要单侧 $V$ 时也可直接用[单侧热端 (2)](exterior.md#结论)。

现证对 $0<s<c t,\ t\le1$，
$$
         \left|E[U_s(A)V]-\int a(x)\Gamma_x(V)\,d^2x\right|
                              \le C s^{m-\Delta}t^{-m}.             \tag{4}
$$
常数 $c$ 取充分小。按切向半径 $s$ 分胞，中心 $x_i$，胞内密度记 $a_i$。取 $u_0=t/128$，$u_j=2^{-j}u_0$，至末档 $32s\le u_J<64s$。每个胞按
$$
       f=f_{x_i,u_0}
          +\sum_{j=1}^J(f_{x_i,u_j}-f_{x_i,u_{j-1}})
          +(f-f_{x_i,u_J})
$$
展开。首项与各差分别在相应 $\mathcal O_{x_i,u_j}$ 中可读，$p$ 阶范数至多 $C (u_j/t)^m$，首项也成立，只需放大固定常数。对每项用[孔外光滑的二次误差 (2)](../twoleg/exterior.md#一致的局部核)。其一次系数在该胞上就是 $\Gamma_x$ 对应的投影配对，见[孔外一次点值 (1)–(2)](../membrane/puncture.md#结论)。各胞绝对质量之和一致有界，故合计误差至多
$$
               C\sum_{j=0}^J (u_j/t)^m u_j^{-\Delta}(s/u_j)^2
                            \le C s^{m-\Delta}t^{-m}
$$
只须 $m<2+\Delta$。

最后一项乘实际 $U_s(A_i)$ 时用[小胞的二阶以下矩 (1)](root.md#结论)，费用至多 $C s^{2-\Delta}(s/t)^m$。乘一次点值时，对胞内 $x$ 用核半径 $u_J/4$，已有 $\mathcal O_{x_i,u_J}\subset\mathcal O_{x,u_J/4}$。所以 $E[\Lambda_{x,u_J/4}(f-f_{x_i,u_J})]$ 的绝对值至多为 $C s^{-\Delta}(s/t)^m$。再缩孔时，每减半一次就用新旧点值的投影相容，扣去 $f_{x,u}$，由 (3) 付 $C u^{m-\Delta}t^{-m}$，几何可和。乘胞质量并对 $O(s^{-2})$ 个胞求和得 (4)。所有积分可先按分胞的孔外光滑核定义，再取一致极限。这里对 $s$ 与 $s/2$ 不要求用完全相同的胞。

设
$$
                    D_s=U_s(A)-U_{s/2}(A).
$$
将 (4) 相减并作一阶对偶，再用[单枚磁腿的夹层界 (3)](array.md#一枚线性磁腿)，得到
$$
       \|\Pi_t D_s\|_1\le C s^{m-\Delta}t^{-m},\qquad
       \|D_s\|_{b_0}\le C_{\zeta,b_0}s^{-\alpha-\zeta}
              \quad (1<b_0<2,\ \zeta>0).                           \tag{5}
$$
第一式也适用于 $P_t D_s$，因为高度 $t$ 处的整个面芽包含在 $\mathcal S_{t/2}$ 中，时间平移识别其条件投影。或在 (4) 直接取 $V=\tau_t g$，$\|g\|_\infty\le1$。第二式可再投影，任意 $0<s\le1$ 仍成立。

## 插值和分数阶表示

令 $s_0=c' t^{m/(m-1/2)}$，$c'>0$ 充分小。$s\ge s_0$ 时直接用第二界，$\|U_s(A)\|_{b_0}\le C_{\zeta,b_0} s_0^{-\alpha-\zeta}$。对于 $s\le s_0$，取 $b_0\in(b,2)$，写
$$
                 1/b=\theta+(1-\theta)/b_0.
$$
选 $b_0$ 充分接近二使 $\theta>\alpha/(m-1/2)$，再取 $\zeta$ 充分小，由 (5) 有
$$
       \|\Pi_t D_s\|_b+\|P_tD_s\|_b
          \le C t^{-m\theta}s^{(m-1/2)\theta-\alpha-(1-\theta)\zeta}.
$$
指数为正，从 $s_0$ 向下二幂求和，上界至多 $C_\epsilon t^{-\beta-\epsilon}$。同样的估计适用于任意 $s/2\le s'\le s$ 所得 $U_s-U_{s'}$，因为只需 (4) 的同一个极限。故整个正实轴趋零时均收敛。$t>1$ 时再作收缩。由 (4) 的有界测试及投影、半群相容性得到 (1) 后的识别。

取
$$
            w_\sigma(A)=\frac1{\Gamma(\sigma)}
                 \int_0^\infty t^{\sigma-1}e^{-t} Z_t(A)\,dt .
$$
半群相容与正时间的强连续性给向量可测性，(1) 给 $L^b$ 绝对收敛。先把 $P_t$ 作用到该积分，即得 $(1+H)^{-\sigma}Z_t(A)$。这里可直接把右端的衰减积分作为负幂的定义，它由半群及 Beta 积分满足加法律。该负幂为单射，因补足至整数次幂后得到普通预解式的幂，为单射。取逆即得 (2)。同理 $(1+H)^{-\sigma}U_s(A)$ 在 $L^b$ 强收敛至 $w_\sigma(A)$，只须在 (1) 收敛前的统一界上使用支配收敛。
