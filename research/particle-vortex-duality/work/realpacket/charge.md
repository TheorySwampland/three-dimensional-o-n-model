# 从正方形四点到光滑换荷收缩

**条件定理，研究推导待复核。** 取[横向点态 (1)](side.md#只检验一族正方形)的真实 GG 及正方形上界，物理哈密顿量 $H$ 的时间共轭记为 $\alpha_t$，$K=RH$。整数荷直和、$\Omega$ 及号数 $b$ 与该页相同。以下只控制一枚换荷操作的能量及它与磁通的局域关系。两个换荷算子的极部分在互离盒间强交换仍需另证。

## 结论

在原点周围任一预定开盒 $O\subset\mathbb R^{1+2}$ 中，对每个足够大的所选 $R$ 可取一个算子 $C_R$，在真实空间的时间、位置都按 $R$ 计。它由 $R O$ 内的实时间换荷单极的闭包作极分解和谱函数生成。存在常数 $c>0$ 与 $C_m<\infty$ 使
$$
 \boxed{\begin{aligned}
      &\|C_R\|\le 1/2,\qquad C_R\mathcal H_j\subset\mathcal H_{j+b},
                              \qquad \|C_R\Omega\|\ge c ,\\
      &\|\operatorname{ad}_H^m(C_R)\|\le C_m R^{-m}
                                           \qquad(m=1,2,\ldots).
 \end{aligned}}                                                    \tag{1}
$$
因而 $\|H^{1/2} C_R\Omega\|^2\le C/R$，$\|C_R^* C_R\Omega\|\le 1/4$。
若阶数小于二的紧支实 Gevrey 时间核 $g_0$ 的积分为一，实空间窗 $h$ 在 $R O$ 上为常数 $a$，且它们满足覆盖该盒的[局部荷条件 (1)](../lattice/ward.md#结论)，则以单位磁通 $J=*F/(2\pi)$ 的局部荷 $Q(g_0,h)$ 读取时有
$$
      e^{i\theta\overline{Q(g_0,h)}} C_R
                      e^{-i\theta\overline{Q(g_0,h)}}
                                      =e^{iab\theta} C_R .          \tag{2}
$$
与 $R O$ 按[坐标锥 (1)](../lattice/causal.md#结论)分离的同阶光滑 Gevrey 磁通和相应实时间酉群与 $C_R$ 对易。取 $D_R=(1-C_R^* C_R)^{1/2}$，它同样局域于该意义下的 $R O$，中性，且有 (1) 第二行的全部界。于是
$$
 \begin{aligned}
    C_R^* C_R+D_R^* D_R&=I ,\\
    C_R^*\overline{Q(g_0,h)} C_R+D_R^*\overline{Q(g_0,h)}D_R
                     &=\overline{Q(g_0,h)}+ab\,C_R^* C_R,\\
    C_R^* H C_R+D_R^* H D_R&=H+E_R,\qquad \|E_R\|\le C/R .
 \end{aligned}                                                     \tag{3}
$$
后两式分别在该荷和能量的定义域上成立。

## 点场及其闭包

说明[实时间构造](../lattice/real.md#共同的实时间测试域)在这里使用的输入范围，特别区分短距和大距的上下界。先对每份 $R$ 固定不动。

* 取[全实质量的正余量单极板](../bound/sandwich.md#结论)和[短时间范数](../bound/alternating.md#点单极板的短时间范数)末节给出的质量范围。板宽 $2r$ 时，固定 $b$ 的算子范数在 $0<r\le1$ 至多 $C_b e^{C_b/r}$。压到物理能量 $E$ 以内，取 $r=(1+E)^{-1/2}$ 即得 $C_b e^{C_b\sqrt{1+E}}$。这一步不将高能界中的 $C_b$ 乘上增长的宏观单位后仍当成统一常数。
* 线性磁通的开板上界只用[实面高斯支配](../lattice/charge.md#原-maxwell-的带荷流板)，取导数并压缩到有限物理能带，给[点时间型 (3)](../lattice/real.md#从空板撤去到有限能带)。由[时间零磁通跃变](../bound/sandwich.md#时间零磁通跃变的算子范数)得到同一固定物理余量下单极和相位的交换因子。这些输入以及[带点反射正性和联合律](../current/puncture.md#结论)均可在所用的单侧读取。
* 在共同域 $\mathscr E_\nu=\bigcap_{c>0}\operatorname{Dom}e^{c(1+H)^\nu}$ 上取 $1/2<\nu<1/\beta$，所有时间核阶数先取 $\le\beta$。有较大阶数但仍小于二的额外核时可将 $\beta$ 增大再选 $\nu$。前两项能量界经[带差分部 (6)](../lattice/real.md#共同的实时间测试域)给共同域的连续性，单极有反荷的形式伴随，线性场的酉群保持共同域。点场闭包与这里较小的共同域无关，因有限能量向量在各域中均对所有上述图范数稠密。
* [横向反射局域性](../lattice/causal.md#跨过虚轴)对一枚磁通和一枚点单极使用带正余量插入的密度、联合谱锥及任意固定互离荷表前的线性磁通矩。这里分别由[带点板与导数](../bound/sandwich.md#实源可穿过点)、[坐标谱锥](../mass/addition.md#尖锥常数)及[外荷的线性实源矩](../guard/source.md#结论)给出。因此该页在共同域上的论证和[相对时间的荷公式](../lattice/ward.md#相对时间的解析延拓)适用，包括跃变的单位常数。以上步骤均未使用有隙配平点的谱隙，也不需扇区底是原子。

在这个共同域上定义[原涂抹点场](side.md#只检验一族正方形) $A$ 后取闭包。(2) 对 $A$ 先在共同域上成立，因共轭酉群及其逆都保持共同域，可传到闭包。全局荷的指数同样保持共同域，给 $C_R$ 所需的扇区方向。

## 先作有界收缩

写 $T=A^*A$，$A=V\sqrt T$ 为极分解，取
$$
                     B=A(1+T)^{-1/2}.
$$
此为范数至多一的收缩。用[另一枚点态的界 (2)–(3)](side.md#只检验一族正方形)，有 $\xi\in\operatorname{Dom}A^*$，且
$$
  \begin{aligned}
       \tfrac12
       &\le |(\xi,A\Omega)|
         =|((1+T)^{1/2}V^*\xi,V^*B\Omega)|\\
       &\le(\|\xi\|^2+\|A^*\xi\|^2)^{1/2}\|B\Omega\|
          \le C\|B\Omega\|.
  \end{aligned}
$$
还得到
$$
          (A\Omega,B\Omega)
             =(\Omega,T(1+T)^{-1/2}\Omega)
             \ge \|B\Omega\|^2\ge c_0.                              \tag{4}
$$
这些都是谱积分恒等式，右边没有 $A^*A\Omega$ 的范数。极分解还保证 $B$ 继承 $A$ 的所有上述酉共轭关系。

## 再作短时间平均

令 $\omega$ 为积分一的非负光滑函数，支在 $(-\delta,\delta)$。先将 $A$ 的时空支撑略缩到 $O$ 的内部，再固定足够小的 $\delta$，使所有下述平移仍在 $R O$ 内，令
$$
                  C_R=\tfrac12\int\omega(u)\,\alpha_{Ru}(B)\,du .
$$
可按强算子积分，它属于上述局部生成代数。由 $\|KA\Omega\|\le C$，
$$
   |(A\Omega,\alpha_{Ru}(B)\Omega)-(A\Omega,B\Omega)|
                      \le |u|\|K A\Omega\|\le C\delta .
$$
在 (4) 后将 $\delta$ 取小于 $c_0/(2C)$，即有 $\|C_R\Omega\|\ge c_0/(4\|A\Omega\|)$。在共轭中将时间增量移到核上，时间演化的范数导数逐阶存在且至多 $\|\omega^{(m)}\|_1/(2R^m)$，得 (1)。这些局部和荷共轭公式在积分中逐项应用，得到 (2)。

$C_R^*C_R\le I/4$，平方根可用幂级数或闭曲线积分求导，即得 $D_R$ 的全部共轭关系及交换子范数界。对 (2) 求强导数可在荷的定义域使用，能量交换子同理。取
$$
              E_R=C_R^*[H,C_R]+D_R^*[H,D_R]
$$
即为 (3)。因此即使只用轴向二点和交替正方形，也能定量控制局部换荷操作的成功概率和能量。未由此断言无界点场本身满足一致的四阶实时间估计。
