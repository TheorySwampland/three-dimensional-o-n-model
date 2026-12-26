# 普通磁纪录上的二荷与可积性

**研究推导，待复核。** 三维最近邻零场铁磁单位球面模型，任意固定整数 $N\ge3$，先取[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。用[跨距估计](relay.md#结论)的 $a_R,g_R,X_R,b_R,k_R,q_R,x,p$。称 $R$ 是指数 $\alpha$ 的普通磁纪录，若
$$
           X_h/X_R\le C_0(h/R)^\alpha\qquad(1\le h\le R),            \tag{1}
$$
$C_0$ 固定。W 表示按自身方差定标的磁场全部子列极限满足四点 Wick 式。这里允许其它尺度存在纯接触极限。

## 纪录转换

对 $1<\alpha\le2$，在 W 下，对每个 $5-2\alpha<\nu<3$，在所有充分大的二进普通磁纪录 $R$ 上有
$$
       \boxed{\qquad
             b_h\lesssim_\nu (R/h)^\nu b_R
                                  \qquad(1\le h\le R) .
             \qquad}                                               \tag{2}
$$
特别 $\alpha>3/2$ 时可取 $\nu<2$，$\alpha>7/4$ 时可取 $\nu<3/2$。常数可依赖 $C_0$。与 [XY 的同类结论](../ratio/record.md#结论)相比，这里的条件较强，使用的是[长步的平方损失](directed.md#长步的两条轴)。

另有一个不要求 W 的版本。对每个 $1<\nu<3$，存在 $\alpha_*<2$，使 (1) 在 $\alpha\ge\alpha_*$ 时仍推出 (2)。因此
$$
 \boxed{\quad
 \begin{aligned}
         &\text{在 W 下}\qquad p\ge 2x-2,\\
         &\text{不要求 W 时，存在固定 }\xi>0
                    \text{ 使 } x>2-\xi\Longrightarrow p>3/2 .
 \end{aligned}
 \quad}                                                            \tag{3}
$$
两个结论都只涉及上指数。后一式的 $\xi$ 可依赖模型。

## 只在取得二荷最大值处用内端条件

由 (1) 舍去足够小的固定倍内盒，有 $g_{cR}\gtrsim a_R$。结合 $g_{\lfloor cR/2\rfloor}\lesssim_c a_R$ 和轴向对数凸性得 $g_R\asymp a_R$，固定 $\alpha$ 下界为一时常数只依赖 $C_0$ 与模型。故有外端普通磁条件。

取二进 $r\le R$ 最大化 $r^\nu b_r$。$r$ 满足[跨距估计](relay.md)的内端假设，因为向下取二进数只增加固定倍数，而 $\nu\le3/2$ 时可在该假设中改用指数二。由 $g_r\lesssim a_r$ 及 (1) 得
$$
     g_r/g_R\lesssim (R/r)^{3-\alpha},\qquad
     k_r/k_R\lesssim (R/r)^{2-\alpha}.
$$
在 W 下用该文 (2)，
$$
          b_r/b_R\lesssim_\epsilon
                       (R/r)^{5-2\alpha+\epsilon}.
$$
取 $\epsilon<\nu-5+2\alpha$ 即得 $r^\nu b_r\lesssim R^\nu b_R$，故 (2) 成立，包括非二进 $h$。不要求 W 时由该文 (1) 得
$$
          b_r/b_R\lesssim_\epsilon
                       (R/r)^{3-\alpha+\epsilon+C_\epsilon(2-\alpha)} .
$$
先取 $\epsilon<(\nu-1)/2$，再令 $\alpha_*$ 充分靠近二，使该幂小于 $\nu$。这里 $C_\epsilon$ 在选择 $\alpha_*$ 之前已定。因此得到无 W 的结论。

最后对任何 $1<\alpha<x$，$X_R/R^\alpha$ 的二进向上纪录有无穷多个，在这些纪录上 (1) 可取 $C_0=4$。用 (2) 的 $h=1$ 得 $p\ge3-\nu$。令 $\alpha\uparrow x$、$\nu\downarrow5-2\alpha$ 给 (3) 首式，$x\le1$ 时由已知的[二荷下界](../twoplane/current.md)即得。无 W 时可先取 $\nu=4/3$，再用对应的 $\alpha_*$，故可取 $\xi=2-\alpha_*$。

## 向外的幂控制

若 $1<\alpha<x<\lambda\le2$，可选 $R\to\infty$ 使 (1) 与向外
$$
           X_h/X_R\lesssim (h/R)^\lambda\qquad(h\ge R)
$$
同时成立。先取任一 $X_h/h^\alpha$ 的二进纪录 $r$，在所有二进 $h\ge r$ 中最大化 $X_h/h^\lambda$，得到 $R$。$r\le h\le R$ 的逆向比较直接用 $\lambda$，$h\le r$ 再接原纪录即可。故在 W 下可同时用 (2) 及向外严格磁幂 $\lambda<2$。只要 $x>1$，在这列就能用[宽纪录的张量链](../tensor/apply.md)。若 $x>7/4$，还可取二荷可积。此选择没有证明所有磁极限都无接触。
