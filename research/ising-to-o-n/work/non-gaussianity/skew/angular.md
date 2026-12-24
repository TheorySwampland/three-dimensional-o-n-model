# 只对一侧给定开边时，两个磁端乘积的时间变化

**研究推导，待复核。** 继续[端点超调和](endpoint.md)的三维最近邻模型、周期磁化率端点 $\beta_*$、W 和纯张量牛顿纪录。用两份角的 Fourier 不等式分开三根磁腿，其中的一项可把第三轴保持不动。由此控制两个不同时刻的磁端相乘时出现的费用。下文必须有一块先对二维角图作条件平均，未给两色都保留开边的同一结论。

## 记号与结论

取两个非零非负光滑紧支磁窗 $f,g$，及一份以 $p$ 为心的非负光滑平均窗 $h=h_{l,p}=l^{-3}\eta((\cdot-p)/l)$。所有磁窗都用[两轴符号](../reconnect/sign.md#两轴的独立符号)的格点单位。取 $p$ 在任意固定紧盒，$0<l\le1$。按以下两种选择定义时刻 $t$ 的 $A_t,B_t$。

* 三分量用色块 $\{X\},\{Y,W\}$，作[两色开边运动](../reconnect/rotation.md)，运动磁窗为 $X(f),Y(g)$。$A_t=K_X(h,f)$ 用第一色的实际开边，即 $K_X(h,f)=\sum_C u_C(h)u_C(f)$。
* 四分量用色块 $\{X,Z\},\{Y,W\}$，作[连续单调流](flow.md#有限图的常微分方程)，驱动为 $X(f)Y(g)$。$A_t=K_A(h,f)$ 用第一块的零场角平均，即在给定第一块平方振幅 $a$ 后取 $X(h)X(f)$ 的条件均值。

两种情形都取 $B_t=K_B(h,g)$，即用给定 $a$ 后第二块的零场角平均 $\langle Y(h)Y(g)\rangle_B$，不保留第二块的开边。三分量时，$a$ 只是 $\{X\}$ 的平方振幅，所以 $B_t$ 只用在第一色确定后重算的角图。由 Griffiths 或 Ginibre 及第一色只升幅、并块，$A_t$ 不减，$B_t$ 不增。四分量两个磁窗不同时，连续流的公式只须把 $B_i$ 换为 $\widehat{X_iX(f)}\,\widehat{Y_iY(g)}$，$J$ 换为 $K_A(f,g)-K_B(f,g)$，同样有原页的密度上界。

用 $T_0>0$ 充分小，先在有限周期图用原律起步。令
$$
             \beta=\begin{cases}
                1/2,&N=3,\\
                1/3,&N=4 .
             \end{cases}
$$
则每个 $0\le s<t\le T_0$ 有
$$
 \boxed{\qquad
      \limsup_R\mathbb E\left[
         \int_s^t B_a\,dA_a+\int_s^t A_a\,d(-B_a)
                                \right]
                  \lesssim (t-s)l^{-\beta/2}.
         \qquad}                                                    \tag{1}
$$
$\limsup_R$ 包括在先的热力学极限。第二份量 $B$ 连续，故在跳处不需约定左右值。常数在所取中心上一致，$l$ 在格距极限以前固定。

## 条件角矩的二次界

第二块取 $\zeta=(Y+\mathrm iW)/\sqrt2$。在任一给定半径的零场 XY 图上有
$$
 K_B(h,g)^4\le
  \langle\zeta(h)^2\bar\zeta(g)^2\rangle_B
                  \langle|\zeta(h)|^2|\zeta(g)|^2\rangle_B .        \tag{2}
$$
这正是[双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)中作最后一步前的界。对右边展开，每一份复乘积均值都可取对应实部，逐位置为非负系数乘整数角组合的余弦。Ginibre 允许将两份条件均值上界为同一份条件乘积均值。去掉条件以后得到
$$
        \mathbb E K_B(h,g)^4
                 \le\mathbb E\operatorname{Re}
                  [\zeta(h)^2\bar\zeta(g)^2|\zeta(h)|^2|\zeta(g)|^2].
$$
在格距极限中，按复高斯收缩，$h$ 处有三正一负，故至多一条 $h$ 与 $h$ 的内核，费用 $O(l^{-1})$，其它核均有界。一次均值有界，插值给出
$$
                   \limsup_R\mathbb E K_B(h,g)^2\lesssim l^{-1/3}.
$$

记 $K$ 为上述各自选择下第一色的核 $K_X$ 或 $K_A$，$S=K(f+g,f+g)$，均在原律取值。还有
$$
 \begin{aligned}
    \limsup_R\mathbb E[e^{T_0 S} K(h,f) K(f,g)]&\lesssim1,\\
    \limsup_R\mathbb E[e^{T_0 S} K(h,f)^2]&\lesssim l^{-\beta}.
 \end{aligned}                                                       \tag{3}
$$
第一式将指数展开后按[奇数枚张量](flow.md#正性与奇数枚张量)中同色单项式的条件比较合并所有条件均值。得到一份第一色磁矩乘 $\exp(T_0 X(f+g)^2)$，取高斯极限只是加一份有界秩一协方差，唯一的 $h$ 腿接外窗。对只留 $e^{T_0 S}K(h,f)$ 的一次式也一样。
三分量的第二式用 $K(h,f)^2\le K(h,f)\sqrt{K(h,h)K(f,f)}$，再作 Cauchy 并各自合并条件共矩。一侧有三根 $h$ 腿，另一侧只有一根，故开根后用 $l^{-1/2}$。四分量时用 (2) 对第一块作估计。此时用第一块的复色，$S=\langle|\zeta(f+g)|^2\rangle_A$。指数展开后合并条件平均，单项式中的每份 $S$ 都是两根外腿，合并时使用余弦乘积的和差公式。每项仍有三正一负的 $h$ 腿或其共轭，磁高斯收缩只允许一条 $h$ 内核。按展开次数 $n$，其余有界核及配对数至多付 $C^{n+1}(n+4)!$。取 $T_0$ 小，得到带权四次矩仍为 $O(l^{-1})$，再与带权一次均值插值。这里去格距时可先截指数级数，对原始带权条件矩用更大一点的磁平方指数矩及固定 $l$ 的高矩去尾，故不要求对增长中的阶数有统一格距速度。

## 第一块递增函数的响应

记相应生成元为 $\mathcal A$。先用 $V$ 表第一块资料的非负递增读数，三分量包括第一色开边，四分量只看第一块平方振幅。只用在固定图上沿角光滑、有限且有界导数的读数。固定第一块资料时，存在一份非负表 $D_j$，使
$$
          \mathbb E[\mathcal A V\mid\text{第一块资料}]
                      =\sum_j D_j K_B(j,g)
$$
在原律中成立。此处 $j$ 表不带格距系数的单点。
四分量时可直接取 $D_j=(\partial_{a_j}V)K_A(j,f)$，其中 $a_j$ 用不带 $\sqrt2$ 的两根原轴的平方和。三分量时，对连续部分取 $\partial_{x_j}V$ 乘 $u_{C_j}(f)$。闭边 $ji$ 的开放差再按[开边率 (3)](../reconnect/rotation.md#跳率)给 $D_j$ 加
$$
     J_{ji} h_{ji}\,x_i\,u_{C_j^+}(f)(V_{\rm open}-V_{\rm closed}),
$$
边的另一端也作相应的添加。给定第一色资料后，原式中的 $y_j v_{D(j)}(g)$ 平均就是 $K_B(j,g)$。第二色的删边不改变 $V$。这里和以下均先在有限图使用这些式子。

取第二块任一实磁单项式 $Q$，在共同旋转 $\mathcal R X=Y,\ \mathcal R Y=-X$ 中以 $X(f) Q$ 乘入分部，得
$$
      \mathbb E\sum_j D_j \langle Y_j Q\rangle_B
                   =-\mathbb E[V\mathcal R(X(f)Q)] .                \tag{4}
$$
确实 $V$ 本身只用第一块，旋转落在 $V$ 上时只对第一块作条件平均，第二块只留下 $Y_j Q$。有第一色开边时照开边率证明强制该边两端同号，其余同上。$Q$ 可使用不动的 $W$。这项等式不要求相应于 $Q$ 的新正路径。

以下取
$$
                  V=e^{T_0 S}K(h,f),\qquad
           C_V(b)=\operatorname{Cov}(V,K(f,b))
$$
而协方差在给定的共同极限上计算。可取任意子列的进一步联合极限。
由[连实际磁场一起独立](order.md#连实际磁场一起独立)，右侧在 $Q=Y(g)W(h)W(g)$ 以及 $Q=Y(h)Y(g)^2$ 时的极限分别是
$$
       C_V(g)(h,g)_G,\qquad
       C_V(h)(g,g)_G+2 C_V(g)(h,g)_G .
$$
第一式只需对 $\mathcal R$ 不动的两根腿单独作高斯收缩。第二式中 $\mathcal R$ 可落在三根第二色腿上，减去 $Y(f)Y(h)Y(g)^2$ 的三份高斯配对即得三个协方差。这些极限在 $V$ 含指数时也可用，因先截 $S$ 再用原图的磁平方指数矩即可。由 (3)，第一项为 $O(1)$，第二项为 $O(l^{-\beta})$。

另一方面，[双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)的求和可使两枚正端不同，给出
$$
 \begin{aligned}
    K_B(j,g) K_B(h,g)
       &\le \sqrt{\langle\zeta_j\zeta(h)\bar\zeta(g)^2\rangle_B
                   \langle\zeta_j\bar\zeta(h)|\zeta(g)|^2\rangle_B}\\
       &\le C\sqrt{\langle Y_j Y(g)W(h)W(g)\rangle_B
                              \langle Y_j Y(h)Y(g)^2\rangle_B}.
 \end{aligned}
$$
确实对两份角分别使用 $j-k$ 和 $l-k'$ 的标签，$l$ 按 $h$、$k,k'$ 按 $g$ 加权，先逐位置开根，再求和作 Cauchy。第二行中第一个期望与第一行中第一个相差固定倍数。两根 $g$ 腿对称，按实轴指定配对或圆周旋转即可。
第二个期望可直接将每轴拆成 $\zeta,\bar\zeta$，右侧的 $Y_j Y(h)Y(g)^2$ 是所有符号型的非负和并包含所需项。第一个期望的倍数也可由展开看出。含 $j,h$ 异号的项在两根 $g$ 腿求和中相消，同号的两项保留，故 $\langle Y_jY(g)W(h)W(g)\rangle_B=\frac12\langle\zeta_j\zeta(h)\bar\zeta(g)^2\rangle_B$。

以 $D_j$ 作非负权对位置求和及对原律积分，Cauchy 后用 (4) 的两份上界得到
$$
          \limsup_R\mathbb E[(\mathcal A V)B]\lesssim l^{-\beta/2}.
$$
反过来，$B$ 不跳，故乘积公式和旋转恒等式给
$$
    \mathbb E[V(-\mathcal A B)]
           =\mathbb E[B\mathcal A V]-\mathbb E[J V B] .
$$
第二项取上界时，只须保留 $J$ 中的第二色核。三分量先给定第一色资料，将第二色的开块核平均还原为 $K_B(f,g)$。两种情形均由
$$
   \mathbb E[V B K_B(f,g)]
           \le \mathbb E[V Y(h)Y(g) Y(f)Y(g)] \lesssim 1
$$
得到相同估计，最后的上界指极限上界。第一步在第二块使用条件 Ginibre，第二步用联合独立及 (3) 的一次界。用到的 $B$ 对平方半径在闭域光滑，因为无场角图将每点的奇数次半径都消去，分母严格正。三分量有第一色开边时，用同[旋转恒等式](../reconnect/rotation.md#密度及能量)相同的过零处理即可分部。

最后，时刻 $a\in[0,T_0]$ 的密度不超过 $e^{T_0 S}$，且 $\mathcal A V\ge e^{T_0 S}\mathcal A A$。第一项用这一正性，第二项用 $V=e^{T_0 S}A$，在有限图沿程积分便得 (1)。有跳跃时，先对第一色的开放跳用条件率积分，对非负跳差可直接取期望。所用估计对中心一致，因为固定 $l$ 时移动中心的窗在光滑紧支拓扑中预紧，各磁窗误差可用非负光滑窗控制。

## 早期的第一色与晚期的第二块

由单调性，
$$
   0\le A_0 B_0-A_0 B_t\le\int_0^t A_a\,d(-B_a).
$$
原律中 $A_0 B_0$ 的期望极限为 $(h,f)_G(h,g)_G$，在所取中心的紧盒上一致正。由此存在与 $l$ 无关的 $c>0$，使得
$$
     0\le t\le c l^{\beta/2}\quad\Longrightarrow\quad
           \liminf_R\mathbb E[A_0 B_t]\ge c .
$$
而在中间每一时刻均有 $A_aB_a\ge A_0 B_t$。此结论保留了一块的角平均。若改用两个真实的开块核，(4) 中含第三色的一项尚不能以这里的方式控制所需的两份实色乘积。
