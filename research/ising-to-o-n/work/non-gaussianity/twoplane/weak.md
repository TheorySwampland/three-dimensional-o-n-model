# 任意有限分量原图上一根弱腿的时间矩

**研究推导，待复核。** 取[二荷包络](envelope.md)的三维临界球面模型，固定 $N\ge2$，$3/2<\rho<3$。用 $B(s)$ 表二荷的平滑上界，$m(s)=s^3B(s)$。本页处理原周期图，充分大周期的门槛只依赖观测胞及所需阶数，不依赖外端。无需 W。

令 $D$ 为边长 $s$ 的格胞，$w$ 任意非负外权，记 $h_x=F_{wx}$，$h(D)=\sum_{x\in D}h_x$。$F$ 为[普通链质量](../traceaxis/active.md#普通链的绝对时间)，带实际时间。$T_D$ 为该胞内的总停留时间。则对任意固定 $p\ge1$，
$$
 \boxed{\quad
        \sum_{t\in D}\int T_D^p\,d\mu_{wt}
                        \le C_{p,\rho} h(D)\,m(s)^p .
       \quad}                                                       \tag{1}
$$
特别 $p=1$ 时左边等于 $\frac12\sum_{i,t\in D}H_{wt}(i)$。外端可趋于任意远，不用对 $h(D)$ 另给下界。

## 从外端交换时保留小比例

只证 $w$ 是一个点。沿用[相对矩](../interiorbox/power.md#从-w-开始交换)的奇数 $m\ge3$，下文无参数的 $m$ 表阶数。取 $D$ 中边长约 $d$ 的子胞 $E$，设 $x_1,\ldots,x_m\in E$ 相互间距及到 $w,t$ 的距离均至少 $l$，$l\asymp d/L$，$L$ 为充分大固定数。对 $\sum_j\sigma_j=1$ 的各号表，置
$$
        P=2\sum_j \sigma_j x_j-w-t,\qquad
                       I=\{j:\sigma_j=1\},\quad k=|I|.
$$
断言尺度 $l$ 充分大时，
$$
   C(P)\lesssim_m B(l)^{m-1}
       \left[B(l)\sum_{j\in I}h_{x_j}
               +l^{-3}\sum_{j\in I}\sum_{z\in E}H_{wz}(x_j)\right].
                                                                    \tag{2}
$$
$C$ 表[带正负标签的关联](../../large-charge/labelexchange.md)。所有交换中含 $w$ 的那一表保持原图，全部其它局部比较只涉及 $D$ 内有限位置及附近辅助点。因此固定 $D$ 后可在周期图上直接取充分接近全格的局部值。

按[首个倍增轴距 (2)–(4)](envelope.md#分离多点)在距离 $l$ 取共同的 $r$，写
$$
     A=g(r),\quad V=b_{r/64},\quad D_0=\sqrt{g(\lfloor l/4\rfloor)},
     \quad U=V D_0/\sqrt A .
$$
取 $C_*>16^{2\rho}$，则
$$
          U\lesssim B(l),\qquad
                 D_0^2/A\lesssim(r/l)^3,\qquad
                    (D_0^2/A)V\lesssim B(l).                       \tag{3}
$$
第二项用 $2\rho>3$ 和此前各档大于 $C_*$ 的增益。首次试探的比例先取充分小，保证 $A/D_0^2$ 有所需的固定大下界。

对每个 $j\in I$，在 $E$ 内独立均匀选择辅助点 $y_j$，使
$$
       r\le |y_j-x_j|_\infty\le 11r/10,\qquad G(y_j-x_j)\ge c A .
$$
每个集合至少 $c r^3$ 个点。取指向胞内的轴，在轴点稍远侧用[反射差](average.md#从近端换到一座可平均的盒)，其余两坐标也可各取指向胞内的一侧。必要时把倍增条件及试探公比从 $16$ 统一改成更大常数。取 $Q=\sum_{j\in I}(x_j-y_j)$，由[多个偶极的分母 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)有 $C(Q)\gtrsim_m A^k$，只用各偶极的下界和跨中心的普通上界 $D_0^2$。

[逐腿权递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)允许用这些 $y_j$ 作辅助点，其他中心也配同类点。确实其中 (8) 只要求伙伴距离至少 $r$。(9) 的镜面仍取距中心 $2r$，反射后四位置间距至少 $r$，中心的反射像距仍为 $4r$。辅助点到本中心的普通二点至多 $A$。由此在没有外端 $w$ 的一表，裸双荷可付 $U$，连着一枚异号辅助腿的双荷连同该腿付 $V\sqrt A$，孤普通端付 $D_0$。所用 $r$ 和各项权都先按**中心间距** $l$ 选定。

冻结两表各 $x_j$ 的一枚共同正腿，从 $P$ 的 $-w$ 用[多标签交换 (4)](../../large-charge/labelexchange.md)。输出为 $P+w-\xi$ 与 $Q-w+\xi$，$\xi=x_j$ 或 $y_j$，$j\in I$。平方根和式平方时只损固定阶常数。

* $\xi=y_j$ 时，前表上界为 $C_m V\sqrt A\,D_0 U^{m-1}=C_m A U^m$。后表只含普通端，至多 $C_m A^{k-1}\sum_{j\in I}h_{x_j}$。
* $\xi=x_j$ 时，前表上界为 $C_m D_0^2 U^{m-1}$。后表中除 $2x_j$ 外只含普通端。抽去其它普通正端，若 $w$ 留到最后就余 $H_{w y_a}(x_j)$，若已配走则最后一项由[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)至多 $C A V$。故后表至多
  $$
       C_m A^{k-1}\left[V\sum_{a\in I} h_{x_a}
                                  +\sum_{a\in I}H_{w y_a}(x_j)\right].
  $$

两类都除以 $C(Q)$。在第二类平均辅助点，每一枚 $H$ 的费用是 $r^{-3}$ 倍的胞内和，含 $a=j$。用 (3) 的 $D_0^2/A$ 将这个费用换成 $O(l^{-3})$，也把 $V$ 换成 $O(B(l))$。这就证明 (2)。只用粗界 $A U^{m-1}$ 估第二类前表会漏掉所需的改进。

## 分格自洽

为明确 (2) 的用途，取 $m\ge p$ 为奇数且 $\alpha=m(3-\rho)-3>0$。对 $D$ 逐层各轴等分为 $L$ 份，格点数允许相差一。当下一层的 $l$ 小于 (2) 门槛时结束。记 $Z$ 为一及所有出现的胞 $A'$ 的
$$
        \frac{1}{h(A')m(a)}\sum_{t\in A'}\int T_{A'}\,d\mu_{wt}
$$
的最大值，$a$ 为胞的边长，略去零分母。对任一 $A'$ 设
$$
       U_j=\sum_{t\in A'}\sum_{E\ {\rm 在下方第}\ j\ {\rm 层}}
                                      \int T_E^m\,d\mu_{wt}.
$$
边长 $d\asymp a/L^j$。给定路径在 $E$ 的时间，从它独立抽 $m$ 枚均匀时间。若分离条件的概率不足一半，必有半径约 $l=d/L$ 的球承载固定比例的时间，常数只依赖 $m$。这是对各标记对及到 $w,t$ 的距离作并集界。每个球只遇到有界个子胞，故这部分以 $C_m U_{j+1}$ 控制，$C_m$ 与 $L$ 无关。另一部分至多两倍分离标记的积分，由[奇数枚时间切口](../traceaxis/active.md#普通链的绝对时间)以 (2) 的各交替号表之和上界。具体地沿链各切开一个选中接合，原来两端改为负腿，各切口按行进顺序交替放正负双荷，首尾为正。所得收缩非负，接回可逆，额外计数只依赖阶数。

在每个 $E$ 内有 $\sum_{x,z\in E}H_{wz}(x)\le2Z h(E)m(d)$。将 (2) 对其余 $m-1$ 个标记、各子胞及 $t$ 求和，得
$$
       U_j\le C_m U_{j+1}
                    +C_{m,L} Z h(A')a^3 d^{3(m-1)}B(d)^m .
$$
取整只改变常数。底层用 $T_E\le |E|$ 得 $U_j\lesssim_{m,L}h(A')a^3$。取 $L^\alpha>C_m$，由 $B(d)\le(a/d)^\rho B(a)$ 求和得 $U_0\lesssim Z h(A')m(a)^m$。Hölder 回代给 $Z\lesssim Z^{1/m}$，再插值即得 (1)。全程没有使用球面图的一般增边比较。

## 第二端放到固定倍数的大胞

设 $D'$ 为 $D$ 的固定倍数同心放大，或任一含 $D$、直径 $O(s)$ 的格胞。则
$$
          \sum_{t\in D'}\int T_D^p\,d\mu_{wt}
                                   \lesssim_p h(D)m(s)^p .          \tag{4}
$$
分格仍只分 $D$，在 $U_j$ 中对 $t\in D'$ 求和，故分离项中外层位置数为 $O(s^3)$，(2) 的 $H_{wz}(x)$ 两个局部位置仍在 $E$，直接用已证 (1)。底层用 $T_E^m\lesssim_{m,L} T_E$ 以及
$$
           \int T_i\,d\mu_{wt}=H_{wt}(i)/2\lesssim h_i F_{ti}
                                                       \lesssim h_i
$$
逐点付出 $O(s^3 h(D))$，中间不等式为普通配对上界。得到充分大奇数阶的 (4)。一次矩需要单独说明，因为对 $t\in D'$ 插值时零次质量为 $h(D')$。在 $D$ 内的端点已由 (1) 控制；下面统一处理全部端点。

固定 $x\in D$，在 $D$ 的 $y$ 上对[三角式 (3)](../traceaxis/active.md#换端时的两项)平方再求和，得
$$
   H_{wt}(x)\sum_{y\in D}F_{xy}
       \lesssim F_{xt}\sum_{y\in D}H_{wy}(x)
                          +h_x\sum_{y\in D}H_{yt}(x).
$$
左边行和至少 $c X_s$，取朝胞内的一个八分体，用固定倍率盒和比较。右边对 $t\in D'$ 求和，第一项的普通行和至多 $C X_s$。第二项的双和至多 $C X_s m(s)$，由[一访的盒上界 (2)](average.md#结论)放大到完整盒。除掉 $X_s$ 再对 $x\in D$ 求和，用 (1) 的一次矩得 (4) 的一次矩。与大奇数阶插值即得全部所需阶。

若 $s$ 是[二荷纪录](regular.md)且放大倍数充分大，还有
$$
          \sum_{t\in D'}\int T_D\,d\mu_{wt}\gtrsim h(D)m(s).         \tag{5}
$$
这里要求 $D'$ 包含各 $x\in D$ 的半径 $Cs$ 邻域。记 $f=\mathbf1_{D'}$，对 $x\in D$，由同一三角式的两个相同端点版本或[负二次型 (1)](../traceaxis/active.md#一访的矩阵)，
$$
       2 H_{w f}(x) F_{xf}\ge h_x H_{ff}(x).
$$
具体地把 $f-(F_{xf}/h_x)w$ 代入 $\ker F_{x,\cdot}$，舍去 $H_{ww}\ge0$；$h_x=0$ 时平凡。由[一访壳和下界 (2)](regular.md#结论)，$H_{ff}(x)\gtrsim s^6 g_s b_s$，而 $F_{xf}\lesssim X_s\asymp s^3 g_s$。对 $x$ 求和即得 (5)。此处 $m(s)\asymp m_s$。
