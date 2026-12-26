# 两枚远端任意时，一处真二荷可换成两枚普通窗

**研究推导，待复核。** 采用[单端下界](sphere.md)的三维临界球面模型、选态和记号，任意固定 $2\le N<\infty$。以下把两枚远正腿的共同费用保留为**原来的四点**，在标记分格之后解一个自洽不等式。由此[两团独立宽度](../exact.md)的下界不需要无穷普通臂、增边单调性或先验的裂腿上界。

## 一端替换

先固定半径 $r,R$，$r/R$ 充分小，$r$ 充分大，$B(n)\le C_* b_n$ 于 $n=r,R$，其中 $3/2<\rho<3$。记 $a=a_r,b=b_r,A=a_R,B=b_R$。固定两枚正腿 $x,x'$，允许重合。它们与 $Q_{4r}$ 的距离均在 $R$ 的固定正倍率间，并设 $G(x-z)\asymp G(x'-z)\asymp A$ 于 $z\in Q_{4r}$。置
$$
      U(i,j)=C(x+x'-i-j),\qquad K_i=U(i,i),\qquad
      M=\sum_{i,j} f_i f_j U(i,j),
$$
$f$ 为 $Q_{3r}$ 中的概率窗，在 $Q_{5r/2}$ 上至少为 $c_0 r^{-3}$。则存在 $c>0$，使
$$
       \boxed{\qquad
          \frac{1}{r^3}\sum_{y\in Q_{\lfloor cr\rfloor}} K_y
                            \ \lesssim\ d_r M .
                   \qquad}                                         \tag{1}
$$
这一步只对**近团**取平均，常数对两远腿的间距完全一致。

用[单端下界 (3)–(4)](sphere.md#选取三条远近边)的 $u,v,D_v,\mu,P_y,T$。其中 $u,v$ 分别均匀取于 $2re_1+Q_{r/16}$ 和 $Q_{r/16}$，$D_v$ 在 $v+\lfloor\eta r\rfloor e_1$ 的 $\delta r$ 邻域，取 $0<\delta\ll\eta<1/64$。横线表示对 $u,v$ 平均，$\mathcal K=\overline{\operatorname{av}_{y\in D_v} K_y}$。$y$ 的边缘在 $Q_{\lfloor cr\rfloor}$ 上至少为 $c' r^{-3}$，故只需证 $\mathcal K\lesssim d_r M$。由该处两方向的四标签三角和直配消去，
$$
         a\mathcal K\lesssim b M+
                     r^{-3}\limsup_{\rm vol}\overline{\int T\,d\mu}.
                                                                    \tag{2}
$$
注意负端 $(v,y)$ 虽非独立，联合质量仍受 $C f\otimes f$ 支配。以下所有 $\mu$ 只除以真空配分。

## 保留两种读数的标记估计

取奇数 $m$ 充分大，使
$$
             \gamma=m(3-\rho)-3-2\rho>0 .
$$
我们的估计是
$$
        \limsup_{\rm vol}\overline{\int T^m\,d\mu}
                        \lesssim (M+\mathcal K/d_r)(r^3 b)^m .       \tag{3}
$$
先取 $D_v$ 中 $m$ 个互距至少 $l$ 的标记，$1\le l\le2\delta r$。在通往 $v$ 的路上按实际次序切开，以 $I$ 表奇位、$J$ 表偶位，$n=|I|=(m+1)/2$。如[切口 (6)](sphere.md#两枚同号远腿的分离费用)，乘积 $\prod P_i$ 的积分由各次序的下列磁矩之和乘固定常数上盖，
$$
              C(P),\qquad
              P=x+x'-2\sum_{i\in I}i+2\sum_{j\in J}j-u+v .
$$
写 $V=b(r/l)^\rho$，$\mathcal D=I\cup\{u\}$。断言
$$
  C(P)\lesssim V^m(r/l)^{2\rho}
          \left(\frac1{d_r}\sum_{i\in I}K_i+
                      \sum_{\substack{i,j\in\mathcal D\\i\ne j}}
                                                        U(i,j)\right).
                                                                    \tag{4}
$$

取 $l$ 充分大。在 $I$ 留一枚 $w$，对其余点设 $p_i=i+\lfloor l/L_0\rfloor e_1$，$L_0$ 为大固定常数，令
$$
       Q=x-w+\sum_{i\in I\setminus\{w\}}(p_i-i),\qquad
       D=g_{\lfloor l/L_0\rfloor},\qquad
       D'=g_{\lfloor l/(8L_0)\rfloor}.
$$
由[普通增长比较 (1)](../../non-gaussianity/twoplane/regular.md)，$a\lesssim D\le D'\lesssim a(r/l)^\rho$。因此 $D'/D\lesssim(r/l)^\rho$，不用假设 $l$ 处有倍增。另有
$$
                            C(Q)\gtrsim A D^{n-1}.                   \tag{5}
$$
从 $x-w$ 起逐次添入短偶极。在[四标签三角](../../large-charge/labelexchange.md#三角不等式)中取已加的 $k$ 个短偶极 $E$ 为背景，四枚可选腿为 $x,-w,p_i,-i$。两项分别是
$$
 \sqrt{C(E+x-w)C(E+p_i-i)},\qquad
 \sqrt{C(E+x-i)C(E+p_i-w)} .
$$
这里 $E$ 只列 $k$ 个已加的短偶极。第一项由归纳至少为 $c_k\sqrt{A D^{2k+1}}$，其中纯短偶极的下界按[局部偶极分母](../../large-charge/tensorhardy.md#多个辅助偶极的分母)的同一归纳。第二项在 $C(E+p_i-w)$ 中必有一对跨不同中心，至多付 $g_{\lfloor l/2\rfloor}\lesssim D/L_0$，由[轴向尺度比较](../../continuity/prediction.md#逐点的尺度比较)。其余普通配对及另一份中的远配对给第二项至多 $C_k\sqrt{A D^{2k+1}/L_0}$。取 $L_0$ 足够大，用 $C(E)\lesssim D^k$，三角下界给下一步。这证得 (5)。

对 $P,Q$ 冻结共同的 $x$ 和各枚 $-i$，以 $x'$ 作[单标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)。去掉平方根，有限个选择只付固定倍数。各终点的两份输出上界如下，记 $U_*=\sum_{i\ne j\in\mathcal D}U(i,j)$。
$$
 \begin{array}{c|c|c}
  t&C(P-x'+t)&C(Q+x'-t)\\ \hline
  t\in I & A D' V^{m-1}
               & K_t D^{n-1}+U_* V D^{n-2}(D'/D)\\
  t=u    & A V^m & U_* D^{n-1}\\
  t=p_i  & A D' V^m & U_* D^{n-2}
 \end{array}                                                        \tag{6}
$$
所有减号只是按交换指示移去相应标签，特别到 $p_i$ 时第一份新增一枚正普通腿，第二份移去它。

* 中列只有一枚远腿。用[单端下界 (6) 的权](sphere.md#两枚同号远腿的分离费用)，最小近距改为 $\lfloor l/(2L_0)\rfloor$。每枚双荷付 $C V$，局部普通腿付 $\sqrt{D'}$，远腿付 $A/\sqrt{D'}$。该处只需[纪录近腿 (3)](../../non-gaussianity/twoplane/regular.md)的逐点上界，无需再在远端平均。第一行留下 $m-1$ 枚双荷和三枚局部普通腿，另两行分别留下 $m$ 枚双荷及一、三枚局部普通腿。
* 末列后两行用[两枚指定标签的共同抽取 (2)](exchange.md#同号的两根远腿)于 $x,x'$。它们的伙伴是 $\mathcal D$ 中不同的两个位置。保留该四点 $U$，其余普通配对至多付 $C D$。
* 末列首行写作 $x+x'-2t+E$，$E$ 包含 $n-1$ 对普通腿，负腿全在 $I\setminus\{t\}$。再同 $x-t$ 交换 $x'$，分母 $G(x-t)\asymp A$。到 $t$ 时得 $K_t$ 乘 $C(x-t+E)\lesssim A D^{n-1}$。到 $E$ 中负腿 $j$ 时得 $U(t,j)$ 乘 $C(x-2t+E+j)\lesssim A V D^{n-2}(D'/D)$。最后这个上界先抽取 $-2t$ 的两名伙伴。含远腿的三点用 $C A V$，其余 $n-2$ 对普通腿各付 $C D$。不含远腿时三点用 $C D' V$，剩下的普通配对付 $C A D^{n-3}$。后一种只有 $n\ge3$ 时才可能。

逐行相乘除以 (5)，用 $D'\lesssim V/d_r$ 和 $D'/D\lesssim(r/l)^\rho$，即得 (4)。对有界 $l$，直接抽取两枚远腿的普通伙伴，若伙伴重合则是 $K_i$，否则是 $U(i,j)$，剩余矩有界。因 $V\gtrsim1$ 且 $d_r\lesssim1$，仍得此式。

## 按原来两种读数分格

对宽度 $L^j\le r$ 的嵌套格胞，$L$ 为充分大固定整数。令 $S(q)$ 为边宽 $q$ 各胞内的 $T$ 份额的 $m$ 次幂，对胞求和、按 $\mu$ 积分再取 $u,v$ 平均及体积上极限。与[普通桥分格](../../non-gaussianity/twoplane/average.md#普通桥分格)相比，只需说明 (4) 中没有取上确界的磁矩怎样计费。

固定 $v$。取一枚 $i\in I$ 时，另 $m-1$ 个在同一胞中的标记只有 $O(q^{3(m-1)})$ 种选择，故所有胞合计后 $K_i$ 的总和至多为此数乘 $\sum_{i\in D_v} K_i$。对于 $U(i,j)$，由[四标签三角](../../large-charge/labelexchange.md#三角不等式)，以远腿 $x$ 为锚，对独立的中间点 $z$ 用 $f$ 平均，有
$$
     U(i,j)\lesssim\sum_z f_z\big(U(i,z)+U(j,z)\big).
$$
这是在背景 $x'$ 上用 $x,-i,-j,-z$，并用 $G(x-\cdot)\asymp A$。若 $i$ 为标记，保留 $i$，其余位置同上计数。若 $i=u$，先按 $u$ 平均，标记共 $O(r^3q^{3(m-1)})$ 种选择。故所有 $U$ 的总和至多 $C r^3 q^{3(m-1)} M$。由此分离的 $m$ 枚标记取 $l=q/L$ 后，费用至多
$$
              C_{m,L}(M+\mathcal K/d_r)(r^3 b)^m (q/r)^\gamma .
$$
若按质量抽 $m$ 点时分离概率不到一半，则一枚子格至少占 $1/(54m^2)$，得到递推
$$
        S(q)\le (54m^2)^m S(q/L)
                  + C_{m,L}(M+\mathcal K/d_r)(r^3 b)^m(q/r)^\gamma.
$$
底层 $S(1)\lesssim r^3 M$，由 $\mu$ 的质量及 $P_y\le1/2$ 得出。$b\gtrsim r^{-\rho}$ 及 $\gamma>0$ 允许取 $L\ge1/\delta$ 使 $(54m^2)^m L^{-\gamma}<1/2$，几何求和得 (3)。

在 (2) 的第一矩上用 Hölder，$\xi=\mathcal K/d_r$ 满足
$$
            \xi\lesssim M+M^{1-1/m}(M+\xi)^{1/m}.
$$
故 $\xi\lesssim M$，证得 (1)。

## 两团独立缩放

设 $r,s,R$ 为三个二进近纪录，$r,s$ 均充分大且小于 $R$ 的充分小固定比例。两窗 $f,g$ 分别在 $0,Re_1$ 附近，按各自宽度 $r,s$ 支于三倍盒，在 $5/2$ 倍盒有相应密度下界。由[轴点邻域反射差](../../large-charge/endpointspread.md)，在足够小的固定比例下，两团之间 $G\asymp A,\ K\asymp B^2$。先在 (1) 中使 $x=x'$ 位于另一团，于是把一端的真二荷换成普通窗要获得至少 $c/d_r$ 的因子。再交换两团，在正团作 (1)，对负团两点以 $f\otimes f$ 平均。得到
$$
   \boxed{\qquad
       \langle Z(g)^2\overline{Z(f)}^{\,2}\rangle
                        \gtrsim B^2/(d_r d_s).
            \qquad}                                                \tag{7}
$$
特别只在两团分别有二荷近纪录的条件下，仍可把两种实际荷比的损失全部保留。这里没有推出一般球面模型的反向上界。
