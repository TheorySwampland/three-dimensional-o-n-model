# 任意分量的二荷与普通二点平方的比

**研究推导，待复核。** 三维最近邻铁磁单位球面、固定有限整数 $N\ge3$、零场，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。以下不用 W。用[固定远点合腿](fuse.md#一枚固定远腿)及[同窗三次比较](../returnpath/cube.md#有限图)，将[三、四分量的跨距式](../reconnect/product.md#任意两尺度的二荷下界)移到任意分量。不需要平面角 Gram 不等式在物理球面上成立。

## 结论

令 $z_i=s_i^1+\mathrm i s_i^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，
$$
   X_r=\sum_{j\in Q_r}G(0,j),\qquad g_r=G(0,r e_1),\qquad
              b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle .
$$
固定 $3/2<\rho<3$ 及两个常数。对二进 $1\le r\le s$，若
$$
        b_l\le C_0(r/l)^\rho b_r\quad(1\le l\le r),\qquad
                                   X_s\le C_1 s^3 g_s ,
$$
则
$$
                 \boxed{\qquad
                    \frac{b_s}{g_s^2}\gtrsim \frac{b_r}{g_r^2} .
                         \qquad}                                  \tag{1}
$$
外端不需二荷条件，两端之间不需普通增长。常数只依赖模型及固定参数。特别在任意两次同参数的二荷纪录之间成立，因为[普通增长 (1)](../twoplane/regular.md#结论)提供外端条件。

### 固定原点为合点

先令 $r$ 充分大，$s/r$ 大于充分大固定常数。由外端条件、轴值不增和轴向对数凸，$g_{t s}\asymp g_s$ 于任一固定正倍率紧区间。具体地 $g_{s/2}\lesssim X_s/s^3$，用对数凸性向外延长即可。取 $W$ 为 $4s e_1+Q_{s/8}$ 上的均匀概率。由普通二点的两种位置比较及盒和上界，
$$
      G(x,k)\asymp g_s \quad(x\in\operatorname{supp} W,\ |k|\le s),
      \qquad G(W,W)\lesssim g_s .
$$
故可取[合腿 (2)](fuse.md#一枚固定远腿)的 $y=0$，$x,x'$ 用 $W$ 独立平均。用 $F$ 表 $Q_{\delta r}$ 上的均匀概率，$a_r=X_r/r^3\asymp g_r$，得
$$
   \langle z_W^2\bar z_0^2\rangle
           \gtrsim \frac{b_r}{g_r}
                           \langle z_W^2\bar z_0\bar z_F\rangle .   \tag{2}
$$
合点不移动。对左侧使用格面 $x_1=s/2$ 的反射 Cauchy。近端的反射平方为 $b_s^2$，远端为 $\langle z_W^2\bar z_{\theta W}^2\rangle\lesssim g_s^2$，后者只用四标签上界。故左侧至多 $C b_s g_s$。

令 $G_*$ 为普通桥 $0\to W$ 读完后的实际二点，桥按自身质量归一。由[同窗配对与三次比较 (1)](../returnpath/cube.md#有限图)，
$$
   \begin{aligned}
     \langle z_W^2\bar z_0\bar z_F\rangle
       &=2G(0,W)\,\mathbb E_{0W} G_*(F,W)\\
       &\gtrsim
        \frac{G(0,W)G(F,W)^3}{G(F,F)G(W,W)}
                              \gtrsim \frac{g_s^3}{g_r} .
   \end{aligned}                                                     \tag{3}
$$
等式在有限偶周期图使用，取极限只需传递两侧的几枚普通矩。末步用了 $G(F,F)\lesssim_\delta g_r$。合并 (2)–(3) 即为 (1)。

当 $s/r$ 有界时，用[纪录倍率比较 (6)](../twoplane/envelope.md#二荷纪录处的普通轴值)。当 $r$ 有界时，由[单点的双角比较](../newton/width.md#条件核和停留)，给定平面平方半径后的真实角二点四次幂至多为同点二荷二点，再平均和使用 Jensen 即得 $g_s^4\le b_s^2$。这就覆盖全部半径。

## 普通磁纪录上的推论

固定 $3/2<\alpha\le2$，设某个二进 $R$ 满足
$$
             X_l\le C_2 (l/R)^\alpha X_R\quad(1\le l\le R).
$$
则对全部 $1\le l\le R$ 有
$$
            \boxed{\quad b_l\lesssim (R/l)^{6-2\alpha} b_R .\quad}  \tag{4}
$$

事实上由[外端普通条件](../newton/magnetic.md#只在取得二荷最大值处用内端条件)有 $g_R\asymp a_R$，且 $g_h/g_R\lesssim (R/h)^{3-\alpha}$ 于全部 $h\le R$。令 $\nu=6-2\alpha\in[2,3)$，在二进 $h\le R$ 上最大化 $h^\nu b_h$，把最大点记作 $r$。用轴值不增性把内端条件推广到整数，故 (1) 取 $\rho=\nu$ 给
$$
               b_r/b_R\lesssim (g_r/g_R)^2\lesssim(R/r)^\nu .
$$
由最大性及向下取整得到 (4)。在 $\alpha=2$ 仍取 $\nu=2$，没有端点对数费。

(1) 与[逐尺度传递](../newton/relay.md)可在同一对尺度上取强者。后者在 W 下还能多取 $(s/r)^{1-\epsilon}$ 因子，不要求 W 时则在磁振幅下降很慢的区间更有利。本文只用两端，不能由此排除中间出现纯接触标度极限。
