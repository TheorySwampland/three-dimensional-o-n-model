# 无迹星对加一枚磁窗时的两种旋转分量

**研究推导，待复核。** 在[净二荷的符号与实横场](lateral.md)的条件下，包括 $N\ge3,v>0$。本页给出一个跨缝必要条件。两份可由同一旋转生成元相连的读数在净二荷的非负记录上渐近互斥。仅凭这个条件还不能排除 $v>0$。

## 互斥的结论

沿用 $u=-\Delta f$、$p$ 为实光滑紧支窗，$f,p$ 均非零，支在同一严格半空间。令 $Y=z_t(u)$，$D=X_t^3(u)$，定义两个单侧读数及其净二荷记录，
$$
  C=Y^2 X_t^3(p),\qquad B_1=Y D z_t(p),\qquad
                   C_\lambda=[C],\quad B_\lambda=[B_1].
$$
二者没有同侧普通二点收缩。取[选择记录](palm.md#选择记录)的 $d\eta$ 和 $c_f$，则
$$
 \boxed{\begin{aligned}
     \int C_\lambda^2\,d\eta
          &\longrightarrow \lim c_f\cdot g\langle p,P*(\theta p)\rangle,\\
     \int B_\lambda^2\,d\eta
          &\longrightarrow \tfrac12\lim c_f\cdot g\langle p,P*(\theta p)\rangle,\\
     \int |C_\lambda B_\lambda|\,d\eta&\longrightarrow0 .
 \end{aligned}}                                                       \tag{1}
$$
可取 $p\ge0$ 使头两项严格正。特别，第三式允许乘任意依尺度而变、绝对值至多一的记录筛选。

前两行用[三次乘积的反射式 (4)](../plateau/self.md#与三次乘积的反射内积)，或直接取相应六点分拆。两侧共四枚星必须恰组成一个四阶块才有一阶贡献。取复色 $+$、$-$ 和实色 $3$，两种收缩分别为 $C_{++,--}=4v$，$C_{+3,-3}=v$，后者另有一对普通复色给实色二点的二倍。

## 一次横场导数不能离开原来的支撑

令
$$
       E_s=[Y^2\exp(s X_t^3(p)-s^2 G_t(p,p)/2)],\qquad A=E_0 .
$$
则对每个固定实 $s$，
$$
       \|(E_s)_+\|_{L^2(d\eta)}\longrightarrow0,\qquad
       \|E_s-A-s C_\lambda\|_{L^2(d\eta)}\lesssim s^2
                                              \quad(|s|\le1).       \tag{2}
$$
第二式由[有星的整函数界](palm.md#三枚星的-wick-系数消失)取两次导数。第一式沿用[振荡母窗的二乘二矩阵](lateral.md#净二荷的符号)，逐缝 Lorentz 不等式在实横场下仍成立。两侧粘合的四星内积中额外的横色指数只给极限因子 $e^{s^2 g\langle p,P*(\theta p)\rangle}$。确实横色不能与平面腿组成二点，而且四枚星须恰占去一个四阶块，其余才可由普通二点配平。在整函数上取固定四个平面偏导，六阶及以上的余项照该界消去。所以振荡母窗之间仍可用同一光滑核消去振荡项。这证明 (2)。

在 $|C_\lambda|>2|A|/s$ 上按 $C_\lambda$ 的符号选择 $E_s$ 或 $E_{-s}$，$0<s\le1$。因 $A+s|C_\lambda|\ge s|C_\lambda|/2$，有
$$
    \limsup\|C_\lambda\mathbf1_{\{|C_\lambda|>2|A|/s\}}\|_{L^2(d\eta)}
                                                    \lesssim s .    \tag{3}
$$
另一方面，[横场星的高斯配对 (2)](lateral.md#横场星)对 $Y z_t(p)$ 和单枚横场星 $D$ 给出 $B_\lambda/A\to0$ 于 $A^2\,d\eta/c_f$ 的概率。这里聚点结论对任意子列都可再取，故得到依概率收敛。比值的二阶矩由 (1) 头两行有界，所以
$$
                           \int |A B_\lambda|\,d\eta\to0 .
$$
在 (3) 的例外集用 Cauchy，其余处用 $2|A|/s$，再送 $s\downarrow0$ 即得 (1)。

## 旋转给出的非对角项

在自旋多项式上记 $D_j s^j=s^3,\ D_j s^3=-s^j$ 为所有位置共同的角导数，其它分量导数为零，$j=1,2$。平面净荷二的空间保留于 $K=-D_1^2-D_2^2$。直接微分得
$$
          K C=4 C+4 B_1,\qquad K B_1=6 B_1+2 C .
$$
因此 $\int [K C] B_\lambda\,d\eta$ 的极限等于 (1) 第二行极限的四倍。这里 $K$ 作用于积分前的自旋读数，不能由 (1) 将它当成记录上的有界乘法。一个简单的代数例子是把两枚独立三维实向量 $x,y$ 的前两分量写成复坐标 $z_x,z_y$。$z_x^2 y^3$ 和 $z_x x^3 z_y$ 的两处平面角 Fourier 指数分别为 $(2,0)$ 与 $(1,1)$，支撑不交，依然有上述非对角旋转公式。若要用这条限制，还须利用两种读数来自同一片区域上的自旋这一事实。
