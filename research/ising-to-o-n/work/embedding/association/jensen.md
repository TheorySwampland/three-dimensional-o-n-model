# 两条独立普通桥的交叠与融合损失

有限铁磁 XY 图，零外场，每点的度数及边强之和均至多 $D$，先设图连通且边强严格正。记 $G_{ab}=\langle z_a\bar z_b\rangle$，$H_{ab}(w)=\langle z_w^2\bar z_a\bar z_b\rangle$。固定 $i\ne x,y$，允许 $x=y$。取两条独立的普通有向流开迹 $i\to x,i\to y$，各自按本身的有源质量归一，记
$$
                      P_x(w)=H_{ix}(w)/G_{ix}
$$
及相应的 $P_y(w)$，即[普通桥的访问概率](../../switch/visit/ordinary.md#一访与二访)。

## 结论

有
$$
           \boxed{\qquad
           \log\frac{2G_{ix}G_{iy}}{H_{xy}(i)}
                        \le C_D\sum_w P_x(w)P_y(w) .
           \qquad}                                                          \tag{1}
$$
这把二荷的对数损失控制在两条**独立普通桥**的共同访问点数期望内。更精确的常数见 (4)。在三维自由无限格，$\beta_\chi\le\beta\le\beta_m$，此式也成立。另一端可以再令 $y\to\infty$，得到 $i=0$ 时
$$
 \boxed{\qquad
       \log\frac{2G(x)}{A(x)}\le C_\beta\sum_w P_x(w)A(w),\qquad
       \log\frac{2G(x)^2}{K(x)}\le C_\beta\sum_w P_x(w)^2 .
 \qquad}                                                                    \tag{2}
$$
这里 $A$ 是无限普通臂的访问概率，$K(x)=\langle z_0^2\bar z_x^2\rangle$。第二个级数总收敛，第一个级数在 $\beta<\beta_m$ 时也收敛，端点处先允许无穷。

## 一次访问处的时间与重数

对一条普通桥 $i\to x$，给定有向箭头和 $w$ 以外各处的配对，在 $w$ 处先不配对。含外腿计半度数 $m_w$。是否访问 $w$ 已经确定，因为可从 $i$ 出发追到首次触 $w$ 或终点。若访问，除从起点来和向终点去的两段外，还有 $m_w-1$ 段从 $w$ 回到 $w$。起点或终点在 $w$ 时，其中一端直接用外腿表示。

在 $w$ 补均匀配对，则普通桥在 $w$ 用掉的配对个数 $a_w$ 在 $1,\ldots,m_w$ 上均匀。可把从起点来的入口与终点出口合成一枚特定标签，其余返回段各为一枚标签，在均匀排列中读含该特定标签的循环长度。给定全部箭头和配对，每个点的时间由逐点阶乘积分给出。若 $a_w=a>0$，总耗时 $T_w$ 服从 $\mathrm{Beta}(a,m_w+1-a)$，因为 $a$ 份时间和剩余部分的联合密度给剩余份额的 $m_w-a$ 次幂。平均 $a=1,\ldots,m_w$ 后按二项式公式，$T_w$ 在 $(0,1)$ 均匀。故令 $p_w=\sqrt{1-T_w}$，
$$
                     \mathbb E_{ix}[-\log p_w]=\tfrac12 P_x(w).
                                                                            \tag{3}
$$
定义 $N_w$ 为步在 $w$ 的端点重数，进入和离开分别计。于是
$$
           \mathbb E_{ix}[N_w+\mathbf1_{w=i}+\mathbf1_{w=x}]
             =2\mathbb E_{ix}a_w
             =P_x(w)\left(1+\mathbb E_{ix}[m_w\mid w\text{ 被访}]\right).
$$
条件均值在所有位置一致有界。事实上在 $w$ 拆配对，反转起点至 $w$ 的首达段，得散度 $2w-i-x$ 的普通有向流。入射度不变，再用[有限荷下的重数界](../../switch/visit/mark.md#余荷固定时的边占用矩)对各条边求和。$w=i,x$ 时无需反向，直接用原图的有源度数估计。

## 一次削弱的代价

在电荷 $2i-x-y$ 里，任取一枚 $i$ 腿与 $x$ 相接，按两种选择求和。[单链时间分解](last-exit.md#在同一剩余图中多放一枚正腿)给出
$$
          \frac{H_{xy}(i)}{2G_{ix}G_{iy}}
                     =\mathbb E_{ix}\!\left[p_i p_y
                                       \frac{G^p(i,y)}{G_{iy}}\right].
$$
两枚负外腿同址时也须保留两枚标签。第二条桥用[真空配分比下界](endless.md#真实单链的改图价)，右边至少为独立两桥上的
$$
              \mathbb E_{ix}\mathbb E_{iy}
                \exp\!\left(\sum_w
                  (N'_w+\mathbf1_{w=i}+\mathbf1_{w=y})\log p_w\right).
$$
$N'_w$ 只读第二条普通桥，$p_w$ 只读第一条。Jensen 与 (3) 即给
$$
       \log\frac{2G_{ix}G_{iy}}{H_{xy}(i)}
        \le \tfrac12\sum_w P_x(w) P_y(w)
                 \left(1+\mathbb E_{iy}[m_w\mid w\text{ 被访}]\right),
                                                                            \tag{4}
$$
从而 (1) 成立。

## 无限格上的传递

固定 $i=0$。先取两端固定，$P_x(w)\le G(w)G(x-w)/G(x)$ 由背景开迹三角不等式得到。在大自由盒中，分子可放大到整格值，分母最终有固定正下界。用 $G(w)\le C/(1+|w|)$，(1) 右边由可和函数支配。因此 (1) 在整格成立，特别可取 $x=y$ 得 (2) 第二式。

对 (2) 第一式无需把远点端的二点卷积上界直接送到无穷，采用有限改动的长腿。把第一条有限端普通桥的剩余半径记为 $p$。由[普通桥的第二根腿](exact-cost.md#用一次切开插入第二根远腿)，
$$
                 A(x)/(2G(x))=\mathbb E_{0x}[p_0\lambda_0(p)] .
$$
给定这条有限桥，对 $\lambda_0(p)$ 用[真空配分比下界](endless.md#真实单链的改图价)，再在独立无限臂和有限桥上用 Jensen。式 (3) 保持，$\mathbb E_0[N_w+\mathbf1_{w=0}]\le C A(w)$ 可先对有限步取远端极限，再放开步数。得 (2) 第一式，在 $\beta<\beta_m$ 时级数收敛。事实上 $P_x(w)A(w)\le C_xG(w)^3$ 在远处成立，且由[内壳温度估计](../../os/temperature.md)，$\sum_j 2^j G(2^j e_1)<\infty$，各二进壳以该序列的三次幂控制。

## 记录半径上的定量后果

记
$$
            B_R^A=\sum_{Q_R}A(w)^2,\quad
            B_R=\sum_{Q_R}G(w)^2,\quad
            X_R=\sum_{Q_R}G(w),\quad D_R=X_R^2/R^3.
$$
在任一组满足
$$
           X_l/X_R\le C(l/R)^s\quad(1\le l\le R),\qquad s>0             \tag{5}
$$
的半径上，对 $x=R e_1$ 有
$$
 \boxed{\quad
     \log\frac{2G(x)^2}{K(x)}
       \le C'\left[
          \left(1+\frac{B_R}{D_R}\right)B^A_{4R}
           +\sum_{j\ge1} 2^{-2j}B^A_{2^{j+2}R}\right].
 \quad}                                                                    \tag{6}
$$
若 $s>3/2$，则 $B_R/D_R$ 有一致上界。常数允许依赖 (5) 的参数。

先用[融合的 Gram 核](../../xy-threshold/fusion.md#从弱极限读同一臂)。写 $e=v_\infty$，$t_u=A(u)/G(u)$，由[零融合](../../xy-threshold/zero.md)有 $\|e\|=1$。因此
$$
    \frac{H_{uv}(0)}{G(u)G(v)}
        = t_u+t_v-\langle v_u-e,v_v-e\rangle
        \le(\sqrt{t_u}+\sqrt{t_v})^2 .
$$
平移给出
$$
         P_x(w)\le
           \frac{2\left(A(w)G(x-w)+A(x-w)G(w)\right)}{G(x)} .
                                                                            \tag{7}
$$
由 $w\leftrightarrow x-w$，平方求和只须估计第一项的平方和。对 $|w|\le R/2$，有 $G(x-w)\le C G(x)$，因为[记录尺度固定倍率](../../xy-threshold/record.md#纪录上的固定倍率)给 $G(x)\asymp X_R/R^3$。对于 $R/2<|w|\le2R$，有
$$
                          A(w)^2\le C B_R^A/R^3 .
$$
这里用了[同侧反射](relative.md#以访问概率抽点)及面对角面推移，给 $A(|w|_1 e_1)\le A(w)\le A(|w|_\infty e_1)$。故 $Q_{\lfloor R/6\rfloor}$ 内各点的值都至少为 $A(w)$。另有 $B_{3R}\lesssim B_R$，由位置比较和 $G$ 的外壳上界得到。于是这一段至多贡献 $C B_R^A B_R/D_R$。在外壳 $2^jR<|w|\le2^{j+1}R$，$j\ge1$，由[滑动红外界](../../infrared/scale.md)，
$$
         G(x-w)\le C X_{2^jR}/(2^jR)^3
                              \le C' 2^{-j}G(x).
$$
代入 (2) 即得 (6)。若 $s>3/2$，按二进壳向内求和 $B_R$，由 (5) 得到以 $2^{-(2s-3)}$ 为比的几何级数。

例如，若
$$
     \limsup_{R\to\infty}\frac{\log X_R}{\log R}>\tfrac32,\qquad
     \sum_{Q_R}K=R^{o(1)},
$$
则
$$
                     \limsup_{R\to\infty}\frac{B_R^A}{\log R}>0 .
$$
确实取 $s$ 严格介于 $3/2$ 与该上极限之间，选 $X_R/R^s$ 的无界记录。由[二荷同侧比较](../../xy-threshold/third.md#不能只在稀疏尺度上比较两个常数)，$K(Re_1)\le C R^{-3}\sum_{Q_R}K$，所以 (6) 左端至少为 $(2s-3-o(1))\log R$。若 $B_R^A=o(\log R)$，则右侧因 $s>3/2$ 及 $\sum_j 2^{-2j}(1+j)<\infty$ 而为 $o(\log R)$，矛盾。

这里只从二荷的相对压低得到了普通访问平方和的对数限制，没有由此排除所有 $K$ 的次幂小量。
