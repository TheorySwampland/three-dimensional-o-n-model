# 加源球柱热步在原能量下的精确正则性

**研究推导，待复核。** 使用[全部物理荷的磁迹](field.md#结论)及[实磁源热步](tilt.md#结论)。取实方向窗 $g\in L^2(S^2;\mathbb R^2)$，$\Delta\in(1/2,3/4)$，$X=X(g)$，$A=D-X$。全部范数在完整物理空间上，球面积元为通常面积。令 $E_{\ge R}=\mathbf1_{[R,\infty)}(D)$，$\Lambda=D+1$。

## 结论

对 $0<h\le1$，
$$
        \boxed{\qquad
          \|(1-e^{-hD})X\Lambda^{-1}\|
                     \le C h^{1-\Delta}\|g\|_2 .
                 \qquad}                                            \tag{1}
$$
对每个 $\eta\in\operatorname{Dom}D$ 有精确极限
$$
         \boxed{\quad
          \lim_{h\downarrow0}h^{-2+2\Delta}
                  \|(1-e^{-hD})X\eta\|^2
             =\frac{\pi(2-4^{1-\Delta})}{1-\Delta}
                                       \|g\|_2^2\|\eta\|^2 .
                \quad}                                               \tag{2}
$$
因此任意 $s>0$、$R\ge1$ 上，
$$
         \boxed{\qquad
             \|E_{\ge R}e^{-sA}\|
                         \le C_{s,g} R^{-2+\Delta}.
                 \qquad}                                            \tag{3}
$$
常数在 $s$ 的正紧段及 $g$ 的有界球上一致。特别 $e^{-sA}$ 有界地映入每个 $\operatorname{Dom}D^{2-\Delta-\epsilon}$，$0<\epsilon<2-\Delta$。若 $g\ne0$，它的每一根非零输出都**不属于** $\operatorname{Dom}D^{2-\Delta}$。最后一段是非零源的有限阶梯热步也具有这个界和同一临界次数。

## 磁对中间的二次差

给两个不同球面方向 $n,m$，用 $Y_i(n)=Y(M_i,n)$。置
$$
      K_b(t;n,m)=e^{-bD}Y_i(n)e^{-tD}Y_j(m)e^{-bD},
                        \quad 0<b\le1,\qquad d=\min(b,|n-m|).
$$
下标 $i,j$ 省略。在 $t=0$ 先用两点互离的解析值。有
$$
  \begin{aligned}
       \|K_b(t)\|&\le C d^{-2\Delta} \qquad(t\ge0),\\
       \|K_b(0)-2K_b(h)+K_b(2h)\|
          &\le C d^{-2\Delta}\min(1,h^2/d^2) .
  \end{aligned}                                                       \tag{4}
$$

给出复半径的细节。令 $b'=b/2$。先在 $\Re z>0$ 读
$$
       F(z)=e^{-(b'-z)D}Y_i(n)e^{-2zD}Y_j(m)e^{-(b'-z)D}.
$$
在左半盘将两点连同标签互换，$z$ 换成 $-z$。这在 $|z|<c d$ 内拼为同一个弱全纯函数。确实按[一复变量换序](../copy/euclidean.md#一复变量的换序)的有界近似证明，在虚轴处两个物理小双锥仍严格类空。常数 $c$ 可统一，因为球柱紧时间在单位球面上有光速一；亦可把两点同时转入一份固定紧坐标片，用光滑图的长度比较。在该文的点标签因缩放带来的两个磁标量因子 $e^{\pm\Delta z}$ 正好相消。两端这里可取任意单位向量，因外侧已有热隙，单位带间的多项式上界可直接求和。半盘极限及公共内盘的拼合均适用。

先在两半开盘中按[球壳单点热界](../oddgain/touch.md#一段有隙的球壳)得 $\|F(z)\|\le C|\Re z|^{-2\Delta}$，中间热步均分。对任一单位矩阵元取 $0<p<1/(2\Delta)$ 次绝对幂，按半径与 $d$ 可比的盘作次平均，故较小盘中 $\|F(z)\|\le C d^{-2\Delta}$。又
$$
                K_b(2z)=e^{-(b'+z)D}F(z)e^{-(b'+z)D}
$$
在右半盘成立。因此 $t$ 在零附近半径 $c'd$ 的盘内有同阶上盖。$t\ge c'd/2$ 用两次单点热界即可。取 Cauchy 的二阶导数估计及三项各自上界即得 (4)。

## 在一侧的全部能层求和

球面窗的乘积同按 (4) 积分的读数相等。若 $t>0$，按[磁迹公式 (1)](field.md#结论)给每枚点留中间一半热步。令 $t\downarrow0$，左侧用 $X e^{-bD}$ 有界及热步强连续，右侧用 (4) 首行及球面核的绝对可积性。实窗时取同一算子的伴随相乘，得
$$
       \|(1-e^{-hD}) X e^{-bD}\|^2
           \le C\sum_{i,j}\int
                |g_i(n)g_j(m)|\, d^{-2\Delta}
                     \min(1,h^2/d^2)\,dn\,dm .
$$
对 $h\le b$ 固定 $n$。$|n-m|\le b$ 的核积分至多 $C h^{2-2\Delta}$，在距离 $h$ 处分开即可，余下区域至多 $C h^2 b^{-2-2\Delta}$。由对称性和 Cauchy 得

$$
       \|(1-e^{-hD}) X e^{-bD}\|
                \le C\|g\|_2 (h^{1-\Delta}+h b^{-1-\Delta}).
                                                                    \tag{5}
$$
在输入 $\Lambda\in[L,2L)$ 上，$L$ 取正二幂含一，先取 $L\le h^{-1}$。置 $b=1/L$，在右端接 $e^{bD}\Lambda^{-1}$，该段代价至多
$C\|g\|_2(h^{1-\Delta}/L+h L^\Delta)$。更高段直接用[一侧热界 (2)](field.md#结论)，代价至多 $C\|g\|_2 L^{-1+\Delta}$。三项各自对相应二幂求和，即是 (1)。特别
$$
                  \|E_{\ge R}X\Lambda^{-1}\|
                         \le C\|g\|_2 R^{-1+\Delta}
                                             \qquad(R\ge1).        \tag{6}
$$

## 最前面的单位项

为证明 (2)，先取光滑 $g$，取 $\eta$ 在有限能带，并将范数平方极化，左槽的向量另取为 $\zeta$。为直接使用欧氏球内展开，$\zeta$ 先取为一枚严格球外点在单位球的反射向量，外点距球心大于二，标签可在有限带内任取。这些 $\zeta$ 在 $\operatorname{Dom}D$ 的图范数下张成稠密子空间，因令外点趋于无穷远，反射标签可指定为任一固定有限带标签，内向量 $e^{x\cdot P}\zeta_0$ 在 $x\to0$ 时按图范数收敛至 $\zeta_0$，见[球外单点及换心 (4)](../copy/fusion.md#单球之外的有限插入作为有界算子)。

在 $\langle X\zeta,e^{-tD}X\eta\rangle$ 的积分中，按[球面场的半径变换 (3)](../copy/cylinder.md#球面和正半径)，被积核可用
$$
             e^{-t\Delta}
                  \langle\zeta,Y(M_i,n)Y(M_j,e^{-t}m)
                                                       e^{-tD}\eta\rangle .
$$
给定 $n\ne m$，允许 $t=0$。记 $r=|n-e^{-t}m|$。在 $r$ 充分小时，用[完整物理球内展开 (1)](../copy/fusion.md#结论)绕两点的中点作展开，内半径取 $2r$，外半径取固定小常数。缩小后两枚磁点的相对位置互离且留有固定余量，内向量范数至多 $C r^{-2\Delta}$。外端由原点的 $e^{-tD}\eta$ 和已取的球外点组成，外向量范数有共同上界。真空以上有严格正的径向谱隙，故取充分小的 $\delta>0$ 后，上式为
$$
              \delta_{ij}(2\cosh t-2n\cdot m)^{-\Delta}
                      \langle\zeta,\eta\rangle
                        +O_{\eta,\zeta}(r^{-2\Delta+\delta}).       \tag{7}
$$
这里已把 $\langle\zeta,e^{-tD}\eta\rangle$ 换回零时，其差为 $O(t)=O(r)$。所有端点均固定时误差对近对角的方向一致。单位项的系数只用磁二点的归一。

对 (7) 的实际核作 $t=0,h,2h$ 的二次差。在 $|n-m|\le B h$ 上，$B$ 固定，误差积分为 $O_B(h^{2-2\Delta+\delta})$。在其余部分，用 (4) 的二次差上盖；这里 $\zeta,\eta$ 均可取出一份固定正热隙。积分至多

$C B^{-2\Delta}h^{2-2\Delta}+C h^2$，对单位项本身也有此界。

在前一区域将球面切向坐标除以 $h$，先固定 $B$ 送 $h\downarrow0$。单位项的奇性为二维局部可积的 $|x|^{-2\Delta}$，故可取极限。再放开 $B$，得到极化式，其系数为
$$
 \begin{aligned}
  &\int_{\mathbb R^2}
          \left(|x|^{-2\Delta}
               -2(1+|x|^2)^{-\Delta}+(4+|x|^2)^{-\Delta}\right)d^2x\\
                 &\hspace{24mm}=\frac{\pi}{1-\Delta}
                                                  (2-4^{1-\Delta}).
 \end{aligned}
$$
直接以 $|x|^2$ 为积分变量，在有界圆盘上积分后放大即可。剩余的角积分为 $\sum_i\int g_i(n)^2dn$。由 (1) 对两槽的图范数及 $g$ 的二阶范数共同有界，按稠密性推广，取 $\zeta=\eta$ 即证 (2)。

## 恢复加源热步

给 $\eta=e^{-sA}\xi$。由[全物理图范数 (1)](tilt.md#结论)，$\|\Lambda\eta\|+\|\Lambda A\eta\|\le C_{s,g}\|\xi\|$，第二项只须把时间分为两半，对一半用 $A$ 的谱界。按
$$
                     D\eta=A\eta+X\eta
$$
在高带 $D\ge R$ 用 (6)，第一项另有 $R^{-1}$ 衰减，最后再除以 $R$ 即得 (3)。二幂分段后对任何严格较小的正次数给可和的平方尾。

若 $\eta\in\operatorname{Dom}D^{2-\Delta}$，则 $X\eta=D\eta-A\eta\in\operatorname{Dom}D^{1-\Delta}$。对这一定义域的向量 $w$，
$$
                     h^{-1+\Delta}\|(1-e^{-hD})w\|\to0
$$
由谱定理和支配收敛，因 $1-\Delta<1$。这同 (2) 矛盾，只要 $\eta\ne0$ 且 $g\ne0$，因为 $\Delta>1/2$。故临界次数的失败也是实际非零源热步的结论。最后一段为自由热步时当然可以得到任意高次正则性。
