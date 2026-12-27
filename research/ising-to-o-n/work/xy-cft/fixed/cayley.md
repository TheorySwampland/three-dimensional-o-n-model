# 物理盘的四分之一模幂与球面能量

**研究推导，待复核。** 对三维最近邻自由 XY 在 $\beta_\chi$ 的[任一伸缩不动聚点](../surplus/rigid.md#结论)，用[原磁网等于磁外网](equal.md)、[磁词的径向空间](../stress/fusion.md#只假定共形子列时)及[有限能带](../multiplication/uniform.md#结论)。这里给出局部量子读数与球面谱共用的一份线性映射。半径改变由径向热半群精确传递，时空位移在每份有限谱带上是三角多项式。没有假定任意正时的径向热迹有限。

## 映射

记 $\mathcal H$ 为原磁空间，$\mathcal H_{\rm rad}$ 为单位球内的磁词反射空间，径向能量记作 $D$。将欧氏正时间半空间送入单位球，写
$$
   d=(1+\tau)^2+|y|^2,\qquad
   g(\tau,y)=\left(\frac{\tau^2+|y|^2-1}{d},\frac{2y}d\right).
$$
每个磁点乘 $(2/d)^\Delta$，依此推前得酉
$C\colon\mathcal H\to\mathcal H_{\rm rad}$，两份真空相应。因为 $g$ 将时间反射共轭成球反演，配以标量权重后，两侧点词的 Gram 表相同。严格正、时间互异的点词足以生成，两端的普通磁窗均可用分离点逼近，见[共形子列的球反射](../stress/fusion.md#只假定共形子列时)和[磁场重构](../../os/field.md#重构与非退化性)。

$D_r$ 表中心在原点、半径 $r$ 的开时空双锥，$M$ 表磁网，$L_\sigma$ 按物理长度放大 $\sigma$ 倍的真伸缩酉，$U(t,y)$ 为实平移。置
$$
    B=-\frac1{2\pi}\log\Delta_{M(D_1)},\qquad
             \mathcal J\xi=C e^{-\pi B/2}\xi .
$$
若 $(\xi,\xi^\sharp)$ 在 $M(D_1)$ 真空图内，按谱 Cauchy 有
$$
                   \|\mathcal J\xi\|^2\le\|\xi\|\|\xi^\sharp\|.
                                                                    \tag{1}
$$
在此图上，对 $0<\sigma\le1$ 有
$$
          \boxed{\quad
           \mathcal J L_\sigma\xi=\sigma^D\mathcal J\xi .
                  \quad}                                           \tag{2}
$$
记 $E_{\le h}=\mathbf1_{D\le h}$。用[径向生成元](../stress/radial.md#截能生成元)中的平移 $P_j,\ j=0,1,2$，第零坐标为 $g$ 的第一坐标。对 $|t|+|y|+\sigma<1$，
$$
 \boxed{\quad
 E_{\le h}\mathcal J U(t,y)L_\sigma\xi
       =E_{\le h}\exp\!\left(-itP_0+\sum_{j=1}^2 y_j P_j\right)
                            \sigma^D E_{\le h}\mathcal J\xi .
        \quad}                                                      \tag{3}
$$
右边只取到 $\lfloor h\rfloor$ 次，每次作用都使能量升一。固定任意有界能带时这些等式都适用，未对无界生成元作全空间的指数幂级数假设。

## 径向坐标中的实时间生成元

下文的算子计算在磁空间上进行。用 $L_{e^r}=e^{irA},\,
U(t,y)=e^{itH+i\sum y_j T_j}$。在双锥内的光滑磁词真空向量上，$iA,iH,iT_j$ 分别对各实时间点求和作用
$$
     t\partial_t+y\cdot\partial_y+\Delta,\qquad
                  \partial_t,\qquad\partial_{y_j}.
$$
由[全词的模酉作用](equal.md#从一次空间回到原磁网)，$iB$ 相应为
$$
       \frac{1-t^2-|y|^2}{2}\partial_t-t(y\cdot\partial_y+\Delta).
$$
可先取全坐标 Gevrey 紧支词，其位置微分及全部上述作用仍是此类词的有限线性组合。

用 $K_j,M_{ij}$ 表同一径向空间上的特殊共形和转动生成元，置
$$
   A_0=-\frac i2(P_0+K_0),\qquad
      G_j=\tfrac12(P_j-K_j),\qquad F_j=\tfrac12(P_j+K_j).
$$
下表指对任一上述词向量 $x$，第一列算子 $Z$ 满足
$C Zx=Z_{\rm r} Cx$，后一式只须同任意有界径向能带向量配对，将右端算子移到测试侧。

| $Z$ | $Z_{\rm r}$ |
| --- | --- |
| $iB$ | $A_0$ |
| $iA$ | $G_0$ |
| $iH$ | $iD+A_0$ |
| $iT_j$ | $G_j+M_{0j}$ |

核对此表。在欧氏正时间互异的点词上置 $t=i\tau,\ \partial_t=-i\partial_\tau$，按 $g$ 的坐标及每腿权重作链式求导。写 $g=(w,z)$，则
$$
    g_*(-\partial_\tau)=D-F_0,\qquad
    g_*(\tau\partial_\tau+y\cdot\partial_y+\Delta)=G_0,\qquad
    g_*(\partial_{y_j})=G_j+M_{0j}.
$$
例如第三式的向量场分量为
$( (1-w)z_j, ((1-w)^2+|z|^2)\mathbf e_j/2-z_jz )$，标量项为 $-\Delta z_j$。又 $H-B$ 的微分式变成
$$
      \frac{\tau^2-|y|^2-1}2\partial_\tau+
                                   \tau(y\cdot\partial_y+\Delta),
$$
推前即 $D$。上述都是正规点词上的微分式，不是在欧氏点词上先宣称实时间无界算子有定义。

将这些恒等式与任一有限能带向量配对。按[截带的伴随关系 (1)](../stress/radial.md#截能生成元)，右端的每个生成元都可移到有限带一侧。此后两边均为同类正时间词及其多项式系数导数的配对，按[有序时间解析延拓](../../os/field.md#重构与非退化性)传到实时间边值。具体地，按算子次序取 $0<\operatorname{Im} t_1<\cdots<\operatorname{Im}t_k$，先涂抹空间。有序词向量对这些变量全纯，其范数平方由反序共轭后拼接的 $2k$ 点核控制，靠边为有限负幂。可先对正时间词的稠密向量验证全纯性，由该范数界延至所有 Hilbert 测试。实边用每个时间变量的紧支光滑涂抹，向量收敛由同一 $2k$ 点的温和分布边值得到，亦适用于分部积分后的导数。故虚时间开片上的配对等式给出表中实时间的等式。为此步骤只使用核的解析延拓，未对整个复时轨道施以盘模酉。

## 在四分之一处求值

记 $V_s=e^{isB}$。在以上弱读法中，对上述 $Z$ 和实 $s$ 有
$$
        C V_s Zx=(\exp(s\,\operatorname{ad} A_0) Z_{\rm r})
                                      C V_s x .                     \tag{4}
$$
这里 $\operatorname{ad} A_0$ 仅在十个径向生成元的复线性包上作矩阵指数。确实 $V_s x$ 始终是双锥内同类磁词向量。与固定有限带向量配对，每次求导都可把一枚 $A_0$ 移到有限带一侧。按[截能生成元 (2)–(5)](../stress/radial.md#截能生成元)相乘 $m$ 次所得向量的范数至多 $C_h^{m+1}m!$ 乘原范数，故两端实解析。零点的各次导数由
$$
       A_0^m Z_{\rm r}
         =\sum_{j=0}^m {m\choose j}
                      (\operatorname{ad} A_0)^j(Z_{\rm r})A_0^{m-j}
$$
相等。每一等式只需和有限带向量配对，实际有限次的计算始终处于有界谱带。

对 $Z=iA,iH,iT_j$，(4) 右端的生成元依次为
$$
  \begin{aligned}
       &\cosh s\,G_0-i\sinh s\,D,\\
       &A_0+i\cosh s\,D-\sinh s\,G_0,\\
       &G_j+\cosh s\,M_{0j}-i\sinh s\,F_j .
  \end{aligned}
$$
这些由 $[K_i,P_j]=2\delta_{ij}D-2M_{ij}$ 和相应移带、旋转关系直接得到。$x,Zx$ 均在真空图内，故 $V_s x,V_s Zx$ 对 $0<\operatorname{Im}s<\pi$ 全纯且连续到实边。将生成元移到测试侧后，有限和系数仍按原式全纯延拓。由实边唯一性可在 (4) 置 $s=i\pi/2$。于是
$$
 \begin{aligned}
       \mathcal J iA x&=D\mathcal J x,\\
       \mathcal J iH x&=-iP_0\mathcal J x,\\
       \mathcal J iT_j x&=P_j\mathcal J x ,
 \end{aligned}                                                       \tag{5}
$$
每式先投到任意有限谱带。

## 传到真空图

取 $x$ 为上述紧内磁词，沿 $\log\sigma\le0$ 变动时两槽同时光滑，故可在 $\mathcal J$ 之后按图求导。对每个有限谱带积分 (5) 首式即得 (2)。在 $\sigma$ 固定后沿 $u(t,y)$，$0\le u\le1$，作平移。整个过程中支撑仍严格留在单位双锥内。每个 $P_j$ 只升一层，故 (5) 其余式在投到 $E_{\le h}$ 后闭合，在有限维中直接积分即得 (3)。

最后[整向量与磁词逼近](entire.md#闭场与原格代表)给出任一真空图向量的两槽同时逼近。对固定的长度缩小和内部平移，两槽都经同一个酉搬动，仍在所需图内。由 (1) 及每份有限带上的有界性，(2) 和 (3) 都传到所给图。特别 (2) 允许 $\sigma=1$。这些公式是磁图上的精确作用，真实物理算子通过[压缩 (4)](lift.md#连通开区的单次压缩)使用，见[局部量子读数](readout.md)。
