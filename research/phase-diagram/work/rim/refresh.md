# 每次退半径时重抽一个块的角度

**研究推导，待复核。** 依[球面散度](radial.md#指定源的散度)。本页的游走、各次退半径、角积分后的总权完全相同。但从末端往根恢复半径时，每次恢复后可立刻照新图的条件 Gibbs 律重抽任意包含该点的块。这样会改变根处的似然。其二阶矩控制一份新的真实散度解，代价是块内的**角** Poincaré 常数。只重抽所在点时这项代价为常数，而且可用反向的局部递推消去到达同一点时积累在该点的角记录。

## 非负权

有限图，$J\ge0$ 对称，$J_{ii}=0$，各点 $h_i+\sum_j J_{ij}\le C_0$，$h_i\ge0$。实自旋及作用仍取[原设定](radial.md#指定源的散度)的 $(Y_i,Z_i,S_i)$、$V(Z)$，$x_i=|Z_i|$，$\omega_i=Z_i/x_i$，隐藏角维数 $d\ge2$。这里只把 $Z$ 叫作隐藏部分，允许测试 $F$ 读它的全过程。给定 $x$，用
$$
      d\pi_x(\omega)=\frac{e^{V(x\omega)}}{\mathcal Z(x)}d\omega
$$
表所有 $Z$ 方向的条件律。按点选任意确定块 $A_i\ni i$，$P_i^x$ 在该律上只重抽 $A_i$ 的条件角。令 $x^{i,t}$ 只将 $x_i$ 乘 $t$，写作 $x'$。对非负表 $a$ 定义
$$
  \mathscr K_i a(x,\omega)=
   x_i^2\int_0^1 t^{d-1} P_i^x
        \left[e^{V(x'\omega)-V(x\omega)}a(x',\omega)\right]dt .
$$
在下式自零迭代取最小非负解，指定源 $\ell_i\ge0$。
$$
       a_i=\ell_i+\sum_j J_{ij} b_j,\qquad b_i=\mathscr K_i a_i .
                                                                    \tag{1}
$$
$b_i$ 不读 $A_i$ 内角。对任意 $x$，
$$
       \boxed{\qquad
          \pi_x b_i=(H(x)\ell)_i,\qquad
          H_{ij}(x)=\pi_x(Z_i^2 Z_j^2).
          \qquad}                                                   \tag{2}
$$
$Z_i^2$ 表第二分量。特别 $\ell\le h$ 时 $\pi_x b_i\le x_i$。

先说明迭代的收敛。沿任一有限路径，各次角条件期望是 Markov 算子，每次指数比有统一上界 $e^{C_0}$。对半径因子和 $t$ 积分作[原径向递推 (3)](radial.md#指定源的散度)，在路径经过点 $v$ 共 $k_v$ 次时仍至多给
$x_v^{2k_v}2^{-k_v}/(d/2)_{k_v}$，只需在作积分前已经用上述常数去掉指数比。故每条路径附加的费用至多指数级。固定图上总和由访问次数阶乘控制。将 $b_i$ 除以 $x_i^2$ 后也一样。在固定有限图上任意固定阶关于半径的导数只多路径长的固定次幂及固定阶乘因子，因每份显式密度和 Markov 核的各阶导数均由本身乘常数控制，退半径的内变量对原半径导数至多为一。

在 $\pi_x$ 下平均一步，恰得
$$
 \pi_x b_i=\frac{x_i^2}{\mathcal Z(x)}
       \int_0^1t^{d-1}\mathcal Z(x')\,\pi_{x'}a_i\,dt .
$$
所以 (2) 与[指定源原式 (1)](radial.md#指定源的散度)相同。更具体地，按 $b_i$ 倾斜 $\pi_x$ 并归一，可以先按原展开在 $x$ 下取一条路和沿路的 $t$，再按最终削弱半径的 $\pi$ 取角。倒走路，每次先把该步的半径恢复，再按**恢复后**半径的 $\pi$ 在该块重抽角。回到根后的整份角表就是所求角表。这由 $P_i^x$ 对 $\pi_x$ 自伴，逐步从上式立即验证。路径及 $t$ 的分布不因所选块改变。

## 只在块内支付角度修正

置 $D_{ia}Y_i=Z_i^a,\ D_{ia}Z_i^a=-Y_i$，其余坐标不动。记
$$
 \begin{aligned}
       L_i&=h_i e_1+\sum_jJ_{ij} Z_j,\qquad
       C_i=(1-P_i^x)\left[a_i-\frac{b_i}{x_i^2}\,Z_i\cdot L_i\right],\\
       U_i F&=\frac{b_i}{x_i^2}\sum_a Z_i^a D_{ia}F .
 \end{aligned}
$$
则对每个光滑 $F$ 有
$$
 \boxed{\qquad
          E[(\ell\cdot Y)F]=E\sum_i\left[U_i F+Y_i C_i F\right].
                  \qquad}                                          \tag{3}
$$
第二项可仅用 $F$ 在 $A_i$ 上的角导数控制。这里 $E$ 是实际完整自旋图。

事实上设 $\mathcal Z_i(x)$ 为固定 $\omega_{A_i^c}$ 后只积 $A_i$ 内角的未归一配分。由 (1)
$$
     x_i^{d-2} b_i\mathcal Z_i(x)=
       \int_0^{x_i} s^{d-1} \mathcal Z_i(x^{i,s/x_i})
                   P_i^{x^{i,s/x_i}}a_i(x^{i,s/x_i},\omega)\,ds .
$$
故在 $x_i>0$ 时，
$$
   \operatorname{div}_{Z_i}\left(\frac{b_i Z_i}{x_i^2}\right)
       + L_i\cdot\frac{b_i Z_i}{x_i^2}
      = P_i^x a_i+\frac{b_i}{x_i^2}(1-P_i^x)(Z_i\cdot L_i)=a_i-C_i .
$$
这里 $\partial_{x_i}\log\mathcal Z_i=P_i^x(Z_i\cdot L_i)/x_i$。对 $D_{ia}$ 分部，除上式乘 $Y_i$ 外只剩 $-b_i\sum_j J_{ij}Y_j$，合并即得 (3)。$x_i=0$ 时可先把 $U_i$ 乘一个在 $x_i<\epsilon$ 为零、$x_i>2\epsilon$ 为一的光滑截断，产生的导数误差由 $b_i=O(x_i^2)$ 及零点无原子得消失。其余角度在本次分部中只是参数。

任一确定位置集 $D$，若 $F$ 只读 $D$ 中自旋，置
$$
        D'=\{i:A_i\cap D\ne\varnothing\},
       \qquad m=\max_{j\in D}\#\{i:j\in A_i\}.
$$
假设 $i\in D'$ 时给定其它角和 $x$，$A_i$ 上用单位球面梯度的 Poincaré 常数至多 $P$。则
$$
 \boxed{\quad
  |E[(\ell\cdot Y)F]|^2\ \le\
    C(1+mP)\left(\sum_{i\in D'}E[a_i^2+b_i^2/x_i^2]\right)
                         E\sum_{j\in D}|\nabla_{s_j}F|^2 .
    \quad}                                                          \tag{4}
$$
(3) 的第一项仅用 $i\in D$，速度平方至多 $b_i^2/x_i^2$。第二项可将 $F$ 换成 $F-P_i^x F$，因给定 $x,Y,S$ 时 $Z$ 方向的条件律不变。用 Cauchy，
$E C_i^2\le2E(a_i^2+C_0^2 b_i^2/x_i^2)$，且
$$
     \sum_{i\in D'} E|F-P_i^x F|^2
        \le P\sum_{i\in D'}\sum_{j\in D\cap A_i}
             E|\nabla_{\omega_j}F|^2
        \le m P E\sum_{j\in D}|\nabla_{s_j}F|^2 .
$$
最后一步用 $x_j\le1$，得 (4)。

还可对 $\ell$ 支在 $D'$ 以外的情况把 $a_i^2$ 的和换成常数倍的
$$
         \sum_{j\in D'\cup\operatorname{nbr}(D')} E[b_j^2/x_j^2],
$$
这里 $\operatorname{nbr}$ 用图边，直接在 (1) 用 Cauchy 和列和界即可。

## 长方块的估计

取度数和场强有界的三维最近邻图。对边长均至多 $R$ 的长方块与图交集可取
$$
                       P\le C e^{C R^2}.                             \tag{5}
$$
确实给块逐层编号，使每个截口至多穿过 $C R^2$ 条边。对独立的两份块内样本，用第二份从头替换第一份的角，每一步改变一点。取平方和损失至多 $R^3$。在第 $j$ 步前两份样本交换整个前缀，穿过截口的边以外所有作用和两份先验均不变，故密度比至多 $e^{C R^2}$。这样可回到两份原图的样本，只交换第 $j$ 点，平方差的平均至多 $C E|\nabla_{\omega_j}F|^2$，因为条件于其余点后单点律与 Haar 比上下有界，由普通球面的 Poincaré 即得。求和吸收 $R^3$ 得 (5)。对若干互无连边的这样的小块的并，可取同样的上界，由条件独立作方差分解即得。

## 实际柱的条件

取[同轴端场 (1)](side.md#实际柱与强场的截断)中的同一实际柱和 $d=N-1$，用任一固定正比例中带 $I$。令 $I_+$ 在其两面各加一层。任取 $A_i$，只要求
$$
       A_i\cap I\ne\varnothing\ \Longrightarrow\ i\in I_+ .
$$
在 $I_+$ 内相应的重数为 $m$，上述角常数上界为 $P$。若自由盒固定中心有平移异常，则对 $\ell=L,R$ 各自有
$$
   \boxed{\quad
        (1+mP)\sum_{i\in I_+\cup\operatorname{nbr}(I_+)}
                           E[b_i^2/x_i^2]\ \ge\ c n^3/\log^2(2n).
     \quad}                                                         \tag{6}
$$
确实[右侧预测和梯度](side.md#只读一道高斯切口)取所用切口的时间平均，再对噪声平均得到一个只读 $I$ 的 $F$，且
$E[(L\cdot Y) F]\ge\Gamma$ 和 $E\sum|\nabla_{s_j}F|^2\le C/n$，末式用每点只在两步内出现。代入 (4)，另一端反向即得。$I$ 外的块若完全不碰 $I$，其大小与角常数无限制。也可将 $I_+$ 再扩大 $O(R)$ 层，只需保留到两端的距离为固定正比例。

另一方面，(2) 和[平均时去掉一个半径因子](side.md#只读一道高斯切口)给 $n^{-3}\sum_i E[b_i/x_i]\lesssim n^{-2\theta}\log^{2\theta}(2n)$。可取全部 $A_i$ 为以该点为中心、边长 $\lfloor c_1\sqrt{\log n}\rfloor$ 的格块与柱交集，$I_+$ 随之扩大。给定任意 $0<\eta<2\theta$，先取 $c_1$ 充分小，则 (6) 中只计 $b_i/x_i>n^\eta$ 的部分仍成立，只改正常数。因而即使每步恢复半径后立即**重抽一整个这样大小的块**，大似然仍然必要。这里没有证明重抽后的密度无大尾。
