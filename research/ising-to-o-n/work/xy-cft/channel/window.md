# 由小接线指数给出的无迹参数范围

**条件定理，研究推导待复核。** 取三维临界零场自由 XY，$\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。采用[按无迹次数计费](lifting.md)的 $\gamma,d,p_*$，
$$
                 d=2\gamma-1\in(0,1/2),\qquad
                 p_*=\tfrac32-\gamma=1-d/2 .
$$
任取
$$
                              p_*<p<1 .
$$
在边长 $L$ 的任意格立方内放置实作用
$$
    S=u\sum_x F_x+v\sum_xG_x,\qquad w=\max(|u|,\sqrt{|v|}),
$$
各处为有界固定范围模板、在原全格中心化、内部同时反号偶，$F_x$ 还为空间二类。允许逐点变化和补零。写 $D=\sum F_x,P=\sum G_x$，
$$
            c(S)=\tfrac12u^2 E D^2+\tfrac16u^3 E D^3
                                      +uv E[D P].
$$
则有
$$
   \boxed{\qquad
        |\log E e^S-c(S)|\le C_p L^3 w^{3/p}
                                  \qquad (w\le c_p).
      \qquad}                                                       \tag{1}
$$
因此[热力学压强的三阶 Peano 展开](remainder.md)的余项可取任意小于 $6/(3-2\gamma)$ 的幂。该幂严格大于三。取 $u=0$ 时对一般半周偶作用给出任意小于 $3/(3-2\gamma)$ 的幂，与[二荷的热力学单位](coherence.md#二荷和的相对上界)相容。

另有同一估计所给的局部化。在 $L\le Bn$ 且 $w\le T n^{-p}$ 时，[分色重抽](update.md)可用 $m\asymp n^{p-\eta}$，其中 $\eta=\eta(p)>0$ 可取充分小。未加权过程 $Q$ 上的整份乘积 $V=\prod_i L_i$ 对每个固定 $q\ge1$ 均满足
$$
  \boxed{\qquad
       \|V^{\pm1}-1\|_{L^q(Q)}\le C_{p,q,B,T} n^{-\sigma}
        \qquad(\sigma=\sigma(p)>0).
        \qquad}                                                     \tag{2}
$$
格的指标与边长 $L$ 不相混，各个 $L_i$ 专指[条件配分乘子](update.md#一次分色)。于是无需乘权时，终局与真实倾斜的变差也是幂小量。

## 两种格表的尺度选择

先给定 $n$ 和 $w\le T n^{-p}$。将 $m$ 取为不超过 $n^{p-\eta}$ 的最大二幂，$l_0=\lceil n/m\rceil$。在每个[放宽格](cell.md)上取 $z=mw$，模板分别乘 $u/w,v/w^2$；$w=0$ 平凡。令 $\lambda=C_T n^{-\eta}$，因子可计入原模板界。使用[局部配分的三种估计](tolerance.md) $A_m,B_m,C_m$。可依次取 $\eta>0$ 充分小、$\xi,\zeta>0$ 充分小、固定整数 $k$ 充分大，使
$$
   l_0^{\,2p_*}m^\zeta A_m
              +l_0^{p_*} B_m+l_0^3 C_m\le C n^{-2\sigma}.         \tag{3}
$$
核对时先忽略三项中可调的 $\lambda^{k+1}$，将 $\eta,\xi,\zeta$ 形式置零。指数依次是
$$
 \begin{array}{c|c}
 \text{项}& n\text{ 的指数}\\\hline
 \text{偶表一次}& 2p_*(1-p)-p/2\\
 \text{偶表二次}& 2p_*-2p\\
 \text{奇表一次}& p_*-p\\
 \text{每格均值}& 3(1-p)-2dp .
 \end{array}
$$
首尾两项在 $p=p_*$ 已严格为负，因 $d<1/2$。其余由 $p>p_*$ 为负，故上述选择可行。$2p_*=3-2\gamma$ 正是[偶格表](array.md)的求和指数。

## 一块至多边长 $n$ 的指标区

对于完整未加权过程上的任意边长 $l\le B l_0$ 的子阵列，记
$$
             Z_l=\sum_{i\text{ 在子阵列中}}\log L_i .
$$
作用不限于该阵列。各项只看固定格数的前序区域。以全格和足够大自由初值下的[单格矩与均值 (2)](tolerance.md#分色重抽过程上的读数)作输入，得
$$
     |E_Q Z_l|\le C l^3 C_m .
$$
由[偶格表的指数矩 (1)](array.md#偶部的指数矩)，对 $W_l=Z_l-E_Q Z_l$ 及任意固定实 $b$，
$$
       \|e^{bW_l}-1\|_q
                   \le C_{b,q,D}\left(l^{2p_*} m^\zeta A_m
                                             +m^{-D}\right)         \tag{4}
$$
可取任意固定大 $D$。这也适用于从相应大自由盒开始、仅保留所需前序格的版本，中心化仍用全格 $E_Q$。于是 (2) 由 (3)、(4) 立即得到。

当整张作用表就在该阵列中，在全格上用 $E_Q W_l=0$ 得
$$
    0\le \log E_Q e^{W_l}
       \le E_Q(e^{W_l}+e^{-W_l}-2)
       \le C_D\left(l^{4p_*}m^{2\zeta} A_m^2+m^{-2D}\right).
$$
最后用 $e^x+e^{-x}-2=(e^{x/2}-e^{-x/2})^2$ 与 (4)。结合 (3) 及 $4p_*>3$，取 $D$ 使 $m^{-2D}\le l_0^{-3}$，得到
$$
                \big|\log E_Q e^{Z_l}\big|\le C_B (l/l_0)^3 .
$$
由[接触尾 (4)](lifting.md#分离的接触尾)，总补偿与逐次补偿之和相差至多 $C l^3 C_m$，满足相同的上界。故在 $m\le L\le n$ 上，通过取 $l\le C L/m$ 并用[分色乘积恒等式 (2)](update.md#一次分色)，有
$$
                       |\log E e^S-c(S)|\le C(L/n)^3 .              \tag{5}
$$

## 更大及更小的体积

若 $L>n$，把全部格分成边长 $l_0$ 的指标子阵列，末尾补零，总数至多 $C (L/n)^3$。按固定模数再分色，同色的各子阵列连同所用前序格都能切出互离的大自由参考。对任意固定 $b\in\mathbb R$，由 (3)、(4) 的自由参考形式，单阵列的 $E e^{bZ_{l_0}}$ 至多常数。用[多盒删边](../smoothing/sum.md#两个比较)及 Hölder 得
$$
                 E_Q V^b\le e^{C_b (L/n)^3}.
$$
用 $b=1,-1$ 再按全格 Cauchy 得到反向界。合并补偿的误差至多 $C (L/m)^3 C_m$。故 (5) 仍成立。额外有
$$
             E_Q\left[\left(\frac{V}{E_Q V}\right)^2\right]
                                \le e^{C (L/n)^3},\qquad L\ge n .    \tag{6}
$$

若 $L<m$，只用边长 $\asymp L$ 的一格，按其边长把参数换成 $O(w L)$。到固定 $k$ 次的四阶及以上按[无迹次数界 (2)](lifting.md#条件系数)，剩余项用[小盘估计](thermal.md#从小圆盘得到真正的条件界)，得
$$
        |\log E e^S-c(S)|\le C\left[(wL)^4 L^{-2d+\xi}
                                                 +(wL)^{k+1}\right].
$$
除以 $L^3$ 后，右侧两项都在 $L=m$ 最大。代入 $\lambda$ 由 (3) 即得 $O(n^{-3})$，故 (5) 成立。

最后对给定的 $w>0$ 小，取 $n=\lfloor w^{-1/p}\rfloor$，便有 (1)。
