# 同一正剂量段的局部导数恢复全部零场割线

**原格推导，待复核。** 取[全部阶乘密度](table.md)的三维临界自由 XY、整数 $b\ge2$、$R=b^i$、$c=3\log b$、$I=[-c,0]$。$h_R(u)$ 是总强度 $e^u$ 的齐次场，记
$$
            A_R=M(h_R(0))=\frac1{R^3h_R(0)}\asymp a_R .
$$
采用[全尺度单位 (1)](../operator/field.md#全尺度单位)中的 $\alpha>1/2$、$\beta_0<3/4$。本页只在同一正剂量段中给步长增加一组子盒导数，不在分母预先放入零场矩。所得相对界使用**增加后的**分母。不主张与之前步长等价。

## 结论

令 $z_j=e^{\mathrm i\theta_j}$，$\sigma=\pm1$，按格胞平均测试，写
$$
 \begin{aligned}
      Z_R^\sigma(x)&=A_R^{-1} z_{\lfloor R x\rfloor}^{\sigma},\\
      C_{i,k}^u(\boldsymbol x,\boldsymbol\sigma)
           &= E_{h_R(u)} \prod_{\nu=1}^k Z_R^{\sigma_\nu}(x_\nu),
            \qquad C_{i,k}^{-\infty}=E_0\prod_{\nu=1}^k Z_R^{\sigma_\nu}(x_\nu).
 \end{aligned}
$$
无穷体积的零场态和所有正场态均取自由穷竭。记 $\Delta$ 为第 $i+1$ 张表减第 $i$ 张表，同一 $u$ 和同一物理位置。下文 (4) 定义实际步长 $d_i$ 与包络 $a_i^*$，星号用以区别于普通磁单位。对 $i\ge0$、固定任意号表，$L\ge1$，有
$$
 \boxed{\quad
       \|\Delta C_{i,k}^{-\infty}\|_{L^2(Q_L^k)}
        \le C^k\sqrt{k!}\,
          L^{(3/2-\alpha)k}(1+\log L)^{M+1} a_i^* .
       \quad}                                                      \tag{1}
$$
$Q_L$ 可为任意边长 $L$ 的物理立方体，$M>1$ 是步长的折扣指数。常数与 $L,k,i$ 无关。实自旋分量的任意指定序列也满足 (1)。另有 $w(x)=c_0(1+|x|)^{-4}$、$\int w=1$ 下的全空间界
$$
          \|\Delta C_{i,k}^{-\infty}\|_{L^2(\prod w\,dx)}
                            \le C^k\sqrt{k!}\,a_i^*.               \tag{2}
$$
在有界支撑内，尚未积到的弱场尾在同一单位下指数小，见 (6)。

## 正场子盒的实际坐标

对 $0\le j\le i$ 令 $S=b^{-j} R$，在 $v\in I$ 记录
$$
     Y_{i,j,k}(v;\boldsymbol x,\boldsymbol\sigma)
       = \partial_v\left[
                A_S^{-k} E_{h_R(v)}
                       \prod_{\nu=1}^k z_{\lfloor S x_\nu\rfloor}^{\sigma_\nu}
                          \right].                                \tag{3}
$$
物理位置在 $R$ 表中是 $b^{-j}x_\nu$。按[场端阶乘矩 (6)](../operator/cloud.md#局部全变差)，括号内就是正场端点密度乘 $(2/(R^3h_R(v)A_S))^k$ 后换位置。单位比可以由较早的实际标尺读出。没有将括号内的正场换成零场，也没有用下次测量预先定义当前步。其余 $j$ 置零。

取任意 $s\ge2$，取 $\theta>0$ 足够小，下节可取 $\theta<\alpha/2$。在[真实单段 Hilbert 坐标 (3)](table.md#单一实际步长)的 $x_i$ 上直和附加
$$
        \left(
          b^{\theta j}\frac{\delta^k}{\sqrt{k!}}Y_{i,j,k}
                    \right)_{j\ge0,\,k\ge1}
$$
得到 $\widetilde x_i$。空间取 $H^s(I;L^2(\prod w\,dx))$，各号分别计入平方和，$\delta>0$ 足够小。定义
$$
       d_i=\|\widetilde x_{i+1}-\widetilde x_i\|,\qquad
       a_i^*=\sup_{l\in\mathbb Z}(1+|l-i|)^{-M}d_l .              \tag{4}
$$
若 $i<0$ 不添 (3)。[整段割线](packet.md)的双向内积实现和[实际剂量展开](dose.md)在这个增加后的分母中仍适用。附加坐标本身只用剂量 $v\in I$ 时的端点表及实际标尺。若原格沿一列趋于尺度 $b$ 固定的磁场，则这些坐标的相邻差及 $a_i^*$ 均趋零。

## 一条带场腿的取消

给一串有向位置 $J$，用 $W_J(h)$ 记未定标的磁矩。在有限自由图求导，由 Ginibre、[实场单腿抽取 (4)](../../large-charge/fieldpair.md#实场下的单腿抽取)及 Ward 恒等式，
$$
 \begin{aligned}
      0\le\partial_{h_y} W_J
         &=\tfrac12(W_{J+y}+W_{J-y})-M_y W_J\\
         &\le\sum_{a\in J}K_h(y,x_a) W_{J\setminus a},\\
      0\le h\,\partial_h W_J(h)
         &\le M(h)\sum_{a\in J} W_{J\setminus a}(h).
 \end{aligned}                                                     \tag{5}
$$
确实从新增的任一号出发，接到场端的上界恰为 $M_y W_J$，抵消导数的减项。接到其它腿时只有其中一个号能接，每条链的因子二抵消均值的二分之一。第二行中 $K_h$ 是实横向核。最后一行取齐次变化，磁化可补强到全格。由共同正实复邻域的有界性，导数传给无限格。

对 (3)，$M(h_R(v))/A_S\lesssim b^{-\alpha j}$。其余 $k-1$ 枚腿按[共同上盖 (2)](table.md#全部读数的共同上盖)的部分配对估计，每对付 $C(1+|x_a-x_d|^{-2\beta_0})$，未配付至多常数。实际上这里用的是 $G_0/A_S^2$，所需尺度是 $S$，$M(h_R(v))\lesssim A_S$ 即够。由 (5)，$X_R(v)\le1$，
$$
          \|Y_{i,j,k}(v)\|_{L^2(\prod w\,dx)}
                     \le C^k\sqrt{k!}\, b^{-\alpha j} .
$$
$k$ 重求和的费用已吸入 $C^k$。原来 $J$ 为偶数枚时，剩下奇数枚中至少一枚未配，可另得 $b^{-\alpha j}$，下文不用。

在稍大的实区间仍有同一估计。又由标记比的[共同复带](mellin.md#共同的复带)，括号和 $Y$ 在稍小复邻域至多 $C^k\sqrt{k!}$。故在 $I$ 上取至 $s$ 阶导数后，可统一保留 $b^{-\alpha j/2}$。一种直接做法是取足够小的实步长 $d\asymp b^{-\alpha j/(2s)}$，用 $2s+1$ 点插值公式。第 $l\le s$ 阶导数至多付 $C_s d^{-l}$ 乘实轴上盖及 $C_s d^{2s+1-l}$ 乘共同的高阶导数上盖。故 (4) 的坐标有一致可和平方尾，包括随 $i$ 新出现的那一层。任一固定 $j,k$ 的收敛由较早及当前的正场标尺、局部阶乘密度强收敛和[实段导数传递](table.md#单一实际步长)得到。这里较早标尺也可由连续剂量的强度逆函数给出，因为 $h_S(0)=h_R(j c)$，固定 $j$ 时该实点有限。故任一磁收敛子列有同一组强极限，由该磁律决定。对倍率固定场，所有有限整数偏移的极限相同，证 (4) 后的消失结论。

## 指向真空的积分

对 $u\le0$，取 $j\ge0$ 使 $v=u+jc\in I$。正场单位的精确换元给
$$
          \partial_u C_{i,k}^u=Y_{i+j,j,k}(v),
              \qquad \partial_u\Delta C_{i,k}^u
                         =\Delta Y_{i+j,j,k}(v).
$$
定义 (3) 中使用 $A_S$ 使位置和全部振幅在此等式中都相同。由 (4) 和段内求值，
$$
   \boxed{\quad
      \|\partial_u\Delta C_{i,k}^u\|_{L^2(\prod w\,dx)}
          \le C^k\sqrt{k!}\,(1+j)^M b^{-\theta j} a_i^* .
       \quad}                                                       \tag{6}
$$
在 $u=0$，$C_{i,k}^0=2^k\rho_{i,k}(0)$，故零处的割线也有 (2) 所需的上界。按长度为 $c$ 的各段从零向负无穷积分，即得 (2)。为核实积分的终点，可在 (5) 中继续对其余腿作实场抽取。令齐次场趋零，任何未配腿因子均趋零，而零场 Wick 上界在较高阶不必取等。因此还需说明有限表的实际极限。由[全正硬壁的单臂界](../column/history.md)，半径趋于无穷时任意外角对零场内区的非零荷一臂趋零；也可直接用 (5) 从零开始积分。后一做法在有限自由盒先从零场积分，固定 $J$ 时余矩至多一，统一误差不超过
$|J|\int_0^h M(v)\,dv/v$。由[小剂量正幂](../operator/field.md#全尺度单位)，此尾趋零。先取自由极限即确定终点为原来零场自由态。再对 (2) 用 Fatou，或由可积的 (6) 直接取 $L^2$ 极限。

## 大物理盒

令 $b^\ell=B$ 满足 $L\le B<bL$，$S=BR$。同一零场矩逐点有
$$
      C_{i,k}^{-\infty}(\boldsymbol x)
        =(A_S/A_R)^k C_{i+\ell,k}^{-\infty}(\boldsymbol x/B).
$$
$A_S/A_R\le C B^{-\alpha}$。由 $h_R(0)=1/(R^3 A_R)$ 与[标尺的单段积分](mellin.md#自主平移)，
$$
      \left|\Delta\log(A_S/A_R)\right|
                 \le C\sum_{j=0}^{\ell-1}d_{i+j}
                 \le C(1+\ell)^{M+1}a_i^* .
$$
缩小后 $Q_L/B$ 可按两格距共同的格周期平移到一个固定立方体内。单表的 $\|C_{i+\ell,k}^{-\infty}\|_{L^2(\prod w\,dx)}\le C^k\sqrt{k!}$ 用同一个部分配对估计。对两份表相减，核的差用 (2)，比例幂的差用 $\max(r_1,r_2)^k k|\log r_1-\log r_2|$。再取回 $B^{3k/2}$ 的范数 Jacobian 即得 (1)。

## 对测试和单位的解释

实分量由 $z,\bar z$ 的线性组合得到，系数绝对值之和为一。对固定紧支光滑测试，若以 $f(j/R)$ 代替格胞平均，测试在每胞上改变至多 $C\|\nabla f\|_\infty/R$，单表的上界使误差至多 $C_f^k\sqrt{k!}/R$，只在使用点采样时另加。改用任一固定非退化磁窗的标准差作单位时，用 $k=2$ 先控制单位比的差；单位比的两侧固定界及第 $k$ 次幂的微分仍只付 $C^k\sqrt{k!}$。同样的换算在有限盒的混合矩中可逐项作。这里没有得到固定磁点互离时的逐点相对正则性，也没有从本页增强步长推出其非零切向必可由固定磁窗读到。
