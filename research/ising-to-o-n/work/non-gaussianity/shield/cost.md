# 远处一段时间势对内层读数的代价

**研究推导，待复核。** 三维临界自由 XY。设 W 且没有纯接触子列，只用[格点区间比较](../clock/dipole.md#格点输入)，即 $g_r$ 为全格点积轴值，$b_r^2$ 为全格二荷轴值，$m_r=r^3 b_r$，有
$$
 g_r\asymp X_r/r^3,\qquad
       b_L/b_r\lesssim g_L/g_r\lesssim r/L \quad(1\le r\le L),
           \qquad b_l/b_r\lesssim(r/l)^\rho\quad(l\le r)
$$
于某个 $\rho<3$。不必在当前尺度取普通上纪录。固定有限图 $0\le J\le\beta_\chi$ 及任意原有半径 $p$，以 $F^p,U_x^p$ 记[含端点半径](../interior/damping.md#二点和一访)的两种读数。给一组非负势 $v$，以[读根闭迹](../interior/damping.md)的速率 $v_y p_y^2$ 演化一单位时间，终值记为 $p'$。

取 $D=a+Q_r$，设
$$
             \operatorname{dist}(\operatorname{supp}v,D)\ge L,
             \qquad L\ge 8r,\qquad
                      \sum_y v_y\le V/b_L .
                                                                    \tag{1}
$$
例如，距 $D$ 为 $L$ 的同阶盒中可以加至多 $V/m_L$ 的势，常数随盒形改变。也可以直接把全部强度置于一张面或一个格点。对远层不要求其周围尚未使用任何时间。

## 两枚内点和一枚固定的二荷

任意 $i,j\in D$，
$$
  \boxed{\quad
          0\le F^p_{ij}-\mathbb E_p F^{p'}_{ij}
                          \lesssim V g_L .
  \quad}                                                            \tag{2}
$$
这是从 $i$ 到 $j$ 的任意原始步列及实际时间读数所对应两份**平均测度的总变差范数**，因为[衰减公式 (1)](../interior/damping.md)只给原始正测度乘了至多为一的因子。没有对单份随机图中的步列权断言单调。

对任意 $x\in D$，取两个非负窗 $k,l$ 支于 $D$，$\sum k,\sum l\le1$，每点权至多 $C/r^3$。有
$$
 \boxed{\quad
      0\le U^p_x(k,l)-\mathbb E_p U^{p'}_x(k,l)
             \lesssim V b_r g_L .
 \quad}                                                             \tag{3}
$$
特别在 $b_r g_r$ 的单位中只付 $O(V r/L)$，允许 $x$ 本身指定。这一点用于以后按外端到 $x$ 的真实权再平均。

(2) 用 $1-e^{-v\cdot T}\le v\cdot T$，从 (1) 和[近腿界 (2)](../clock/dipole.md#格点输入)直接得到。事实上 $U_y^p(i,j)\lesssim b_L g_L$，先用 Ginibre 恢复全格。对 (3) 再多读一次 $T_x$，故只需证明
$$
                 \int T_x T_y\,d\Pi^p_{kl}
                              \lesssim b_r b_L g_L
                          \qquad(y\in\operatorname{supp}v).
                                                                    \tag{4}
$$
这里 $\Pi^p_{kl}$ 是一条内桥，$T$ 已用绝对时间。按[两次切口](../branch/cumulant.md#带符号的格点恒等式)，每个时间次序至多付一项以 $2x,-2y$ 及两枚普通腿为源的非负读数乘常数。用 Ginibre 恢复全格，记 $C$ 为全格荷矩，$H_{ij}(x)=C(2x-i-j)$。按[两表差向反转 (5)](../../embedding/association/harmonic-hidden.md#普通端移动与背景配对)，
$$
   C(2x-2y+j-i) G_{\rm lat}(x-y)
     \le K_{\rm lat}(x-y) C(x-y+j-i)
                         + H_{yi}(x)H_{xj}(y) .
$$
另一时间次序对换 $i,j$ 即可。设 $d=|x-y|_\infty\ge L$。除以 $G_{\rm lat}(x-y)\asymp g_d$ 后，第一项按 $k_i l_j$ 求和至多为 $C b_d^2 g_r$。确实 Wick 两项中，$y$ 的伙伴到它至少 $d-2r$，另一伙伴对的平均至多为 $C X_{2r}/r^3$。后一项用
$$
          H_{xj}(y)\lesssim b_d g_d,\qquad
          \sum_i k_i H_{yi}(x)\lesssim b_r g_d .
$$
最后一式按到 $x$ 的距离分壳用近腿界，$\sum_{t\le 2r} t^3 b_t\lesssim r^3 b_r$ 按二进求和，同点也由 $r^3b_r\gtrsim1$ 覆盖。因此两项共至多为
$C(b_d^2 g_r+b_d b_r g_d)\lesssim b_r b_L g_L$。
这就证明 (4)，再用 (1) 得 (3)。

## 二荷对

记 $K^p_{xz}=p_x^2 p_z^2\langle z_x^2\bar z_z^2\rangle_{pJp}$。取 $x\in D$，$E\subset D$ 与 $x$ 的间隔至少 $c r$。若另有 $\|v\|_\infty\le V/m_L$，支撑在距 $a$ 至多 $C_1 L$ 的盒中，则对每个固定 $k>1$，
$$
      0\le\sum_{z\in E}(K^p_{xz}-\mathbb E_p K^{p'}_{xz})
              \lesssim_k V r^3 b_r^2 (g_L/g_r)^{1-1/k}.            \tag{5}
$$
事实上在 $x\to x$ 上用[根闭迹切口 (4)](../interior/root.md#同号的两枚根标签)，再用衰减生成元，左侧至多为
$$
               2\int T_E(v\cdot T)\,d\Pi^p_{xx}.
$$
对 $T_E$ 用 $k$ 阶，对 $T_{\operatorname{supp}v}$ 用共轭阶。两处的[根闭迹矩 (1)](../interior/root.md)都适用于原有任意削弱，端点额外半径及绝对时间重标不会增大上界。因此至多付
$$
                     C_k V m_r b_r^{1/k} b_L^{1-1/k},
$$
即得 (5)。这一证明没有给未加时间标记的任意削弱图离盒概率上界。

## 可以保留一枚任意弱外端

按任意固定次序施加多组 (1)，记第 $j$ 组的 $(L,V)$ 为 $(L_j,V_j)$，半径从 $p_0$ 递减至 $p_n$。记 $W(p)$ 为任意非负、随各半径不减的读数，例如
$$
            W(p)=F^p_{wx},\qquad
                 W(p)=\sum_b f_b U^p_z(w,b),\quad f_b\ge0 .
$$
若 $A(p)$ 是 (2)、(3)、(5) 左边用到的原始读数，$a$ 分别为 $g_r,b_r g_r,r^3 b_r^2$，则
$$
   \boxed{\quad
     \mathbb E\left[
          W(p_n)\frac{A(p_0)-A(p_n)}a\right]
        \le C\sum_{j=1}^n
                  V_j(g_{L_j}/g_r)^\gamma
                                      \mathbb E W(p_{j-1}) .
   \quad}                                                           \tag{6}
$$
前两项取 $\gamma=1$，第三项取 $\gamma=1-1/k$。逐段差非负，分别把 $W(p_n)$ 放大至 $W(p_{j-1})$ 后，用给定过去时相同的一步上界即可。各组势也可按已有半径自适应选取，此时右侧相应的随机系数放入期望。

特别地，若 $L_j$ 从大至小逐次至少减半，$V_j$ 有界，且
$\mathbb E W(p_{j-1})\le C (L_j/r)^\xi\mathbb E W(p_n)$
于某个 $\xi<\gamma$，则 (6) 除以末次权的期望后为
$O((r/L_n)^{\gamma-\xi})$。这里不因总的保留比例极小就失去整个估计，也无需 $\xi=0$。结论只对有界强度或可按右侧付费的软时间势，尚不可令整组势强度无界来代替真避开。
