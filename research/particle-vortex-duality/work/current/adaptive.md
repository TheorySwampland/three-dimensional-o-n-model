# 临界净流的多尺度球壳上界

**条件定理，研究推导待复核。** 取三维零场最近邻自由 XY，$\beta=\beta_\chi$，假设临界[标准柱曲率](../insertion/period.md)一致有界。只取一条磁场共形的子列，二点按 $\langle Z(x)\bar Z(y)\rangle=|x-y|^{-2\Delta}$，$1/2<\Delta<1$，无接触。沿同列再抽取带接触的[实际净流响应](../insertion/limit.md)。用 $G=\mathcal G_X$ 表[由流恢复的平面化学势压强](../insertion/recover.md#连续极限唯一决定热力学曲线)。记
$$
   c(u)=u^{-3}G(u)\quad (u>0),\qquad
   \underline c=\liminf_{\ell\to\infty}
                  \frac1\ell\int_{e^{-\ell}}^1 c(u)\,\frac{du}u .
$$
由[化学势界](../thermal/chemical.md#零区外的统一下界)，$c$ 有正下界和有限上界。若净流尺度不变，$c\equiv c_*$，则 $\underline c=c_*$。以下不要求净流尺度不变，亦不要求磁投影取等。

## 球壳估计

$P_h(F)$ 是[齐次小正场下归一流增压](../thermal/reservoir.md#对齐场的定义和结论)。取 $T=3^n$，$n$ 为正整数，$h_T=T^{\Delta-3}$。选光滑径向实函数 $\psi_T$，在 $r\le1$ 恒定，在 $r\ge T$ 为零，且
$$
        0\le -r\psi_T'(r)\le1,\qquad
              -r\psi_T'(r)=1\quad (2\le r\le T/2).
$$
过渡用两端固定缩放的光滑截断。则
$$
   \boxed{\quad
      \limsup_{s\to\infty}\ \liminf_{n\to\infty}
           \frac{P_{h_T}(s\nabla\psi_T)}{s^3\log T}
                                 \le 4\pi\underline c .
    \quad}                                                        \tag{1}
$$
若定义 $\underline c$ 时用上极限，则内层也可相应改成上极限。反号给相同费用。正场的作用是允许真实净流有端点，因此此处**不能**在 $P_{h_T}$ 中直接把梯度删去。

## 一份可任意复制的估计

先说明所用的[正磁背景上界](../thermal/reservoir.md#混合方向与局部化)的一致版。对 $a>0$ 令
$$
 X^a(B)=a^{-1} X(B(\cdot/a)),\qquad
 Z^a(\phi)=a^{\Delta-3} Z(\phi(\cdot/a)).
$$
它们仍是原格连续极限，$G^a(u)=a^3G(u/a)$。这里 $Z^a$ 恒有同一二点，由该子列的磁盒质量收敛，格距 $1/(aR)$ 的磁单位 $a^{-\Delta}v_R$ 也满足[背景上界](../thermal/reservoir.md)要求的盒和比较，常数可取共同值。每份先固定 $a$ 去格距，极限不变时可再去掉依赖 $a$ 的有限个初项。以 $P^a_h$ 表新单位的齐次增压。

取单位立方 $Q$ 内的实光滑紧支向量表 $B$，有共同 $C^2$ 界及到壁的正余地。把它沿三向作负几何反射，得到任意有限长方阵列 $\mathscr R B$，共 $m$ 份。
当 $s\to\infty,\ h\to0$，一致于 $a,B$ 及阵列，
$$
 \frac1{m s^3}P^a_h\!\left((\mathscr R B)(\cdot/s)\right)
                      \le\int_Q G^a(|B|)+o(1).                    \tag{2}
$$

给出一致性的理由。反设取到违反的序列。$G^a$ 有共同三次上下界且凸，可再取紧集一致极限 $G_0$。依[长波变尺](../insertion/dilation.md#一致的大尺度输入)，在每条连续子列先取格距即可保留原格上统一的误差。具体用[一根轴的锐上界 (2)](../thermal/reservoir.md#一根轴的锐上界)，对任意固定的 $h_0>0$ 可先把 $h$ 提到 $h_0$。该式的磁误差只用上面的磁盒和界，余下误差只依赖柱界、固定振幅与光滑度、最短边下界。上估对包围长方体的长边没有上限。故在这条序列上同样用 $G_0$ 作一分量上界。再按[两次旋转网格](../thermal/reservoir.md#混合方向与局部化)，每次在同一份 $a,h_0$ 上做反射，整体的上极限沿此序列取，随后送 $h_0\downarrow0$。得多分量有界幅度 $u$ 时的单位体积上界 $G_0(u)$。最后在整张阵列上作局部化，所有复制表的 $C^2$ 界相同，贴壁处为零。每小格用局部上确界，积分的误差除以体积只依赖网距，故有 (2)。这一步用到多分量的欧氏范数，逐分量相加会改变最终系数。

## 逐级棋盘

给一个立方和其中的光滑表 $F$，记
$$
       C_h(F)=\sup_{\mathbf m}
                       \frac{P_h(\mathscr R_{\mathbf m}F)}{\prod m_i},
$$
其中三边复制数为正偶数。由[齐次背景的反射](../thermal/reservoir.md#齐次背景的反射与任意标架)和[全空间棋盘 (6)](../insertion/vector.md#无限空间的指数窗棋盘)，若 $Q$ 等分为 $3^3$ 只子立方且 $F=\sum_i F_i$，每份支在对应子立方内部，则
$$
          C_h(F)\le p^{-3}\sum_i C_h(p^3 F_i),\qquad p>1 .
$$
确实对 $Q$ 的整个复制阵列按子立方再用一次棋盘，所有同一子立方的像有相同的 $C_h$，由平移、反射和流反号即可。除以父阵列的副本数就得该式。首步左侧可直接用 $P_h(F)$。因而对有限深的这样一棵树，原增压不超过各叶 $C_h$ 的和，剂量可取原值。具体先固定深度，若最大的剂量放大为 $p^{3d}$，$d$ 为深度，先同此倍数上估所有叶，再送 $p\downarrow1$。下文用 (2) 给各叶原剂量附近的一致有限性，沿剂量凸性即足以送此极限。无需让固定的 $p>1$ 连乘无穷多次。

以下以原点为心，用半边长 $u3^j$ 的立方，$1\le u\le2$。从 $j=n+1$ 逐级三等分中央立方，保留外面的 $26$ 份为叶，直到中央半边长 $u3^{-2}$。最内一份不碰梯度。

在每叶沿各面用光滑函数截去宽度约为边长 $\eta$ 倍的带，$0<\eta<1/20$。截断介于零一，在边长 $2\eta$ 倍以外恒为一，按边长缩放的各阶导数有共同界。将这些函数相加记为 $\chi_u$，并记 $\bar\chi=\int_1^2\chi_u\,du$。在 $1\le |x|\le T$ 上有
$$
    1-C\eta\le\bar\chi(x)\le1,\qquad
        |\partial^\gamma\bar\chi(x)|\le C_{\gamma,\eta}|x|^{-|\gamma|}.
$$
因为所遇的叶边长均可比于 $|x|$，只涉及有界多个 $j$，各面位于 $x_i=\pm u3^j$，没有固定过原点的内切面。每面被截去只发生在 $O(\eta)$ 长度的 $u$ 上。估计在稍加宽的环上一样成立。于是
$$
 F_u=s\,\frac{\chi_u}{\bar\chi}\nabla\psi_T,\qquad
                     \int_1^2 F_u\,du=s\nabla\psi_T
$$
且每叶有规定的内部余地。由凸性只须估计各 $P_{h_T}(F_u)$。

## 代入压强

取边长为 $l$ 的一叶，平移后写其窗为 $(s/l)B(\cdot/l)$。上述导数界给 (2) 所需的一致 $C^2$ 界，允许依赖 $\eta$。取 $a=l/s$，则在该单位
$$
 \frac{s}{l} X\big((\mathscr R B)(\cdot/l)\big)
               = X^a\big((\mathscr R B)(\cdot/s)\big),\qquad
       h=h_T a^{3-\Delta}\le C s^{\Delta-3}.
$$
由 (2) 这叶的 $C_{h_T}$ 至多为 $\int_{\rm 叶} G(|F_u|)+o_\eta(s^3)$。误差一致且叶数 $O(1+\log T)$。对 $s'=s/(1-C\eta)$，
$$
 \begin{aligned}
   P_{h_T}(s\nabla\psi_T)
     &\le 4\pi\int_1^T G(s'/r)\,r^2dr
                        +o_\eta(s^3)(1+\log T)\\
     &=4\pi(s')^3\int_{s'/T}^{s'}c(v)\,\frac{dv}v
                        +o_\eta(s^3)(1+\log T).
 \end{aligned}
$$
固定 $s'$ 时，两端的乘性平移在积分中至多付 $O(|\log s'|)$，$c$ 有界也允许对数长度只沿 $n\log 3$。先令 $n\to\infty$ 取下极限，再送 $s\to\infty$，最后送 $\eta\downarrow0$。这证明 (1)。
