# 两次分半的四面边缘与反射熵

**研究推导，待复核。** 采用[伸长方柱](../equality/extend.md#空图条件)的内外分割。这里将普通时间 $t$ 和空间 $y$ 同时分半，取每个四分之一的全部公共虚腿作权，不预留任何空段。以下归约不需曲率条件。

## 开口振幅

沿 $y$ 取正半周期，沿 $t$ 也取正半周期，$x$ 仍是完整圆周。分界穿过键，必要时用[两份半权](weight.md#留在真实外部的算子)表示时间端的实际自旋。两个时间端合并为一个开口，两个 $y$ 端也合并。记
$$
     A=\text{内柱时间开口},\quad B=\text{内柱 }y\text{ 开口},\quad
     C=\text{外柱时间开口},\quad D=\text{外柱 }y\text{ 开口}.
$$
某一面上实际没有内柱时，内侧对应的一项为一维。四分之一内外振幅按相同的公共虚腿 $U$ 写成
$$
       V:A\otimes B\longrightarrow U,\qquad
       W:C\otimes D\longrightarrow U.
$$
取实基。合回内外公共虚腿得到一份完全普通的平几何振幅
$$
                N=V^*W:C\otimes D\longrightarrow A\otimes B.
$$
以下 $\mathscr R$ 总把时间两指标排作行，$y$ 两指标排作列。对 $N$ 即
$(\mathscr R N)_{ac,bd}=N_{ab,cd}$。将四个开口直接反射接回，按时间、空间、时间、空间的次序绕一圈，得
$$
 \begin{split}
 Z&=\|\mathscr R N\|_4^4,\\
 \langle k,Hk\rangle &=\|\mathscr R(V^* h V)\|_4^4,\qquad
 \langle b,H^{-1}b\rangle =\|\mathscr R(W^* h^{-1} W)\|_4^4 .
 \end{split}                                                         \tag{1}
$$
$h$ 是 $U$ 上的正有界可逆实算子，$H$ 是它的四份反射张量积。第二行每个四分之一先把两份内柱或外柱的侧面用权相接，再与第一行作一样的四角闭合。权只出现在内外公共虚腿上，故两种重排都只连接真实的原图邻边。这里的范数是 Schatten 范数。

## 双重对偶

设
$$
         \mathcal C_{AB}=\{R\ge0:\|\mathscr R R\|_{4/3}\le1\},
$$
$\mathcal C_{CD}$ 同样定义。则有
$$
 \boxed{\quad
    \left(\inf_h\sqrt{\langle k,Hk\rangle
                           \langle b,H^{-1}b\rangle}\right)^{1/4}
      =\sup_{R\in\mathcal C_{AB},\,S\in\mathcal C_{CD}}
                          \|\sqrt R\,N\sqrt S\|_1 .
 \quad}                                                             \tag{2}
$$
这里可在所有矩阵上坚持实基和实正性。证明先注意对 $M\ge0$，
$$
       \|\mathscr R M\|_4
             =\sup_{R\in\mathcal C_{AB}}\operatorname{Tr}RM.
$$
事实上 $X=\mathscr R M$ 表示完全正映射，因 $M$ 分解成秩一项后，$X$ 是各个 $E_i\otimes\bar E_i$ 之和。若 $X\ne0$，达到范数的对偶为 $XX^*X/\|X\|_4^3$，仍表示完全正映射，故其逆重排为正。用此式于 (1)，按[一次分半的双重对偶](time.md#一段的双重对偶)缩放和极小极大交换。对偶集是 Schatten $4/3$ 单位球经重排再与通常正锥相交，按对应的弱拓扑紧，固定 $h$ 的目标连续。内层为 $VRV^*$ 和 $WSW^*$ 的保真度，极分解后即 (2)。开口振幅为 Hilbert–Schmidt 矩阵，故在可分 Gram 情形各个配对也有意义。若从有限实 Gram 表出发，复完全正映射只用于证明正性，实际最大元仍可取实。

## 二阶反射熵

把 $N$ 除以 $\|N\|_2$，向量化为 $ABCD$ 上的单位向量 $\psi$。记其各个约化为 $\rho$ 带下标。令
$$
 S_2(AC)=-\log\operatorname{Tr}\rho_{AC}^2,\qquad
 S_R^{(2)}(A:B)=-\log\|\mathscr R\sqrt{\rho_{AB}}\|_4^4.
$$
后一量是 $\sqrt{\rho_{AB}}$ 的标准纯化在 $A\bar A$ 上的二阶 Rényi 熵，$C:D$ 同理。于是 (1)、(2) 给
$$
 \boxed{\quad
   0\le \log\inf_h
       \frac{\sqrt{\langle k,Hk\rangle\langle b,H^{-1}b\rangle}}Z
      \le S_2(AC)-\tfrac12 S_R^{(2)}(A:B)-\tfrac12 S_R^{(2)}(C:D).
 \quad}                                                             \tag{3}
$$
下界由 Cauchy 得。为证上界，将 $N$ 的极分解写成
$(N N^*)^{1/4}U(N^*N)^{1/4}$。对 (2) 用 Hilbert–Schmidt 乘积不等式，有
$$
 \|\sqrt R\,N\sqrt S\|_1^2
   \le\|N\|_2^2
           \operatorname{Tr}(R\sqrt{\rho_{AB}})
           \operatorname{Tr}(S\sqrt{\rho_{CD}})
   \le\|N\|_2^2\,
          \|\mathscr R\sqrt{\rho_{AB}}\|_4
          \|\mathscr R\sqrt{\rho_{CD}}\|_4 .
$$
而 $Z=\|N\|_2^4\operatorname{Tr}\rho_{AC}^2$，代入得 (3)。特别是只需证明 (3) 右侧为 $o(d)$，即可给[无缝交换](../equality/extend.md#无缝结论)的空图输入。开口在 $AC:BD$ 间的交线长度为 $O(d)$，需要的是消去该长度项。

## 可缩小每个测试区

记 $J_A$ 为两份 $AB$ 之间交换 $A$ 的酉，$\gamma=\rho_{AB}^{\otimes2}$。直接展开指标有
$$
      e^{-S_R^{(2)}(A:B)}
                 =\operatorname{Tr}\sqrt\gamma J_A\sqrt\gamma J_A .   \tag{4}
$$
右端是两份密度 $\gamma,J_A\gamma J_A$ 的量子亲和度。对 $A,B$ 分别取任意子因子或施加局部迹保持完全正映射，此量只会增加。确实，施加两份相同的局部通道可将交换推至输出端，量子亲和度由相对模算子的平方根凹性在通道下单调。对偏迹也可直接用 Lieb 联合凹性，将被丢弃因子和它的副本一起作完全酉平均。有限维结论由平方根的 Hilbert–Schmidt 连续性传到可分情形。故 (3) 中的两个反射熵可分别用各自靠近公共交线的较小区域给下界。这里不能把任意多个小区所得的下界相加。

(3) 不是抽象的恒等式。例如取 $A,B,C,D$ 各 $m$ 维，$N_{ab,cd}=\delta_{ad}\delta_{bc}$。这里 $\|\mathscr R N\|_4=\sqrt m$，而 (2) 右端取 $R=S=I/m$ 已得 $m$。因此须利用原图的局部性，不能只用四个空间的对偶范数。
