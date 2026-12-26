# 在一份物理流中随机报告空边

研究推导，待复核。任意有限零场铁磁 XY 图。给普通有向 Taylor 流，在每条没有任何箭头的键 $e$ 上独立以概率 $c_e$ 报告为空。只有报告为空才称为闭边，其余称为开边。下文证明，$c_e$ 在一个只依赖耦合上界的正区间内时，任意报告条件下仍有余弦正相关、逐键单调与普通带荷配对上界。真空的开闭表有格条件。报告可以覆盖全图，允许任意指定一部分结果。

这里开边包含大量零流补开。给定物理整数净流后，非零流边必开，零流边的补开率为 $1-c_e/I_0(J_e)$。这个数没有降到[单向可达判据](../interface/flow.md)的 $I_1/I_0$。

## 报告之后的单边核

给未报告的普通键记 $c=0$。报告为闭边后该边消失。报告为开边时用核
$$
                W_{J,c}(t)=\exp(J\cos t)-c.
$$
这是因为两向 Taylor 次数都为零的项被扣去 $c$。也可以给定物理角差 $t$ 后独立以 $c e^{-J\cos t}$ 的概率报告为空。以下固定耦合上界 $B>0$，取 $0\le J\le B$，令
$$
        c_*=\min\left(\tfrac14 e^{-\sqrt2 B},
                           \frac{e^{-2B}}{4B}\right),
                \qquad C_B=8e^{2B}.
$$
各 $0\le c\le c_*$ 时核严格正，所有 Fourier 系数非负。图上每条边可独立指定 $J_e,c_e$。记 $G(P)$ 为中性整数表 $P$ 的 Fourier 矩，$C_P=\cos(P\cdot\theta)$。则
$$
 \boxed{\begin{aligned}
  &\operatorname{Cov}(C_P,C_Q)\ge0,\qquad
       \partial_{J_e}G(P)\ge0,\qquad
       0\le\partial_{c_e}G(P)\le C_B J_e\partial_{J_e}G(P),\\
  &G\left(\sum_{i=1}^m (x_i-y_i)\right)
      \le\sum_{j=1}^m G(x_1-y_j)
           G\left(\sum_{i=2}^m x_i-\sum_{k\ne j}y_k\right).
 \end{aligned}}                                                     \tag{1}
$$
位置代表其单位荷，全部外腿可以同址。特别，若 $J_e e^{C_B c_e}\le B$，可将该边换成强度 $J_e e^{C_B c_e}$ 的普通 XY 边，所有 $G(P)$ 只增不减。这是沿 $z\downarrow0$ 取 $c_e(z)=z$，$J_e(z)=J_e e^{C_B(c_e-z)}$ 的链式法则。若再把其它边也逐条换回，得到同一个普通图对全部条件核的上界。

### 两份角差的正半定性

设 $x=\cos a,y=\cos b$，两份角差为 $a+b,a-b$。有
$$
  W_{J,c}(a+b)W_{J,c}(a-b)
         =D_J(x,y)-2c H_J(x,y)+c^2,
$$
其中
$$
   D_J=e^{2Jxy},\qquad
   H_J=e^{Jxy}\cosh\big(J\sqrt{1-x^2}\sqrt{1-y^2}\big).
$$
作为 $[-1,1]$ 上的核，
$$
                     0\preceq H_J\preceq e^{\sqrt2 J} D_J .         \tag{2}
$$
为证，记 $v_n(x)=(2J)^{n/2}x^n/\sqrt{n!}$，则 $D_J$ 是 $v_n$ 的外积和。$H_J$ 是下列函数的外积和，
$$
        w_{m,k}(x)=
           \frac{J^{m/2+k}}{\sqrt{m!(2k)!}}x^m(1-x^2)^k
          =\sum_{i=0}^k(-1)^i b_{m,i} r_{i,k-i}v_{m+2i}(x),
$$
$$
     b_{m,i}=2^{-m/2-i}\sqrt{\binom{m+2i}{2i}},\qquad
     r_{i,l}=J^l\binom{i+l}{l}
                    \sqrt{\frac{(2i)!}{(2i+2l)!}}
                       \le \frac{(J/\sqrt2)^l}{l!}.
$$
末步逐个用 $a/\sqrt{(2a)(2a-1)}\le1/\sqrt2$。先将列 $(v_n)$ 送到 $((-1)^i b_{m,i}v_{m+2i})_{m,i}$，因为每个 $n$ 对应的 $b_{m,i}^2$ 之和不超过一，此算子收缩。再按 $l$ 平移并用 $r_{i,l}$，二范数算子界为 $e^{J/\sqrt2}$。平方即 (2)，级数可直接对有限个 $x$ 的线性组合使用。

故双角核至少为 $D_J/2$，特别正半定。两份自旋作角度的和差变换，再取两份 $C_P$ 的差乘两份 $C_Q$ 的差，得到同一个实测试 $\sin(P\cdot\theta)\sin(Q\cdot\theta)$ 在两列角度上的乘积。全部底边核的乘积正半定，积分非负。这就得到 (1) 的第一个符号。这个证明不要求 $\log W_{J,c}$ 有非负的余弦系数。

### 单边的两个导数

固定其它边，令 $A(J)$ 为在删边图中 $e^{J\cos t}$ 的均值，$g(J)$ 为仅在这条边取普通强度 $J$ 时的 $G(P)$。有 $A\ge1$，$0\le A'\le A$。且
$$
                   0\le g(J)-g(0)\le J e^{2J}g'(J).                 \tag{3}
$$
确实 $A(J)^2 g'(J)$ 的双角展开在该键上是 $D_J$，关于 $J$ 各次系数的核都正半定，其余边保持刚证的正半定性，故每个系数非负。积分并用 $A(J)\le e^J$ 即得。

采用开边核时的同一读数为
$$
        g_c(J)=g(J)+\frac{c}{A-c}(g(J)-g(0)).
$$
于是
$$
  \partial_J g_c=\frac{A}{A-c}
       \left[g'-\frac{c A'}{A(A-c)}(g-g(0))\right]\ge\tfrac12 g',
       \qquad
       \partial_c g_c=\frac{A}{(A-c)^2}(g-g(0)).
$$
这里用 (3) 和 $2c B e^{2B}\le1/2$。再用 $A/(A-c)^2\le4$，得 (1) 第一行。

### 单条路径的剩余权

将有源图按两向 Taylor 箭头展开，底边全空时另乘 $1-c_e$，其余项仍用普通权。给外腿标签，在各点均匀配对入出半边。沿 $x_1$ 的外腿所接的路走到配上的 $y_j$，给定有序步列，逐边数选出的编号箭头以消去相应的阶乘。允许零步路。对经过 $k$ 次的点，若还有 $l$ 对半边，用
$$
      \frac1{(k+l)!}=\frac1{l!}
        \int_{\tau_i\ge0,\,\sum_{i\le k}\tau_i\le1}
                     (1-\textstyle\sum_{i\le k}\tau_i)^l\prod_{i\le k}d\tau_i.
$$
这是[普通路径的时间积分](../erosion/once.md#有限图上的分离)，首尾都计。余图中各点取 $r_v=(1-\sum_i\tau_i)^{1/2}$，普通强度变为 $J'_{vw}=r_v r_w J_{vw}$，剩余外腿各另乘自己的 $r_v$。被路径用过的键原先已有箭头，即使拿掉后全空也不乘 $1-c_e$，所以这些键上要令 $c'_e=0$。其它键仍有 $c'_e=c_e$。

依 (1) 第一行，余图上剩余外腿的归一矩至多是原图的同一矩。提出这个上界后，步权、时间积分和余图真空的配分比完全是两腿 $x_1,y_j$ 的路径展开，求和正好为 $G(x_1-y_j)$。再对终点标签求和，得到 (1) 第二行。非负性允许按路径长度截断再放开。

## 真空格条件与物理有源流的同时耦合

回到原普通图。用 $P_0,P_a$ 表示真空及散度为 $a$ 的物理流上按前述方法抽出的开闭表，$G_{\rm ord}(a)>0$。开边取一，记单键变量为 $\omega_e$。有
$$
 \boxed{\begin{aligned}
     &P_0\text{ 满足格条件},\qquad
                   dP_a/dP_0\text{ 随开边表递增},\\
     &\exists\ \omega^a\ge\omega^0\ \text{的耦合使}\quad
      \Pr(\omega_e^a\ne\omega_e^0)\le
            c_e e^{2J_e} J_e\partial_{J_e}\log G_{\rm ord}(a).
 \end{aligned}}                                                     \tag{4}
$$
第一行对仅保留任意一组报告也成立。确实给定报告后，$dP_a/dP_0$ 为条件角图的 $G(a)$ 除以原来的普通矩。由 (1) 从闭到开只会增加 $G(a)$。要证真空格条件，给定其它全部报告，先将两条考察键都删去。由 (1) 第一项和开边核的非负 Fourier 系数，两开边核在这张角图上协方差非负，这恰是该条件二元表的行列式非负。真空开闭表的支撑在去掉确定坐标后是全立方，故有格条件。未读键直接还原普通核，论证相同。

于是可取有序耦合，改动概率就是开边概率之差。若 $c_e>0$，只看该边闭合时，余图是普通删边图，故
$$
     P_0(\omega_e=0)-P_a(\omega_e=0)
                =P_0(\omega_e=0)
                     (1-G_{\rm del\,e}(a)/G_{\rm ord}(a)).
$$
而 $P_0(\omega_e=0)=c_e/A(J_e)\le c_e$，由 (3) 得 (4)。$c_e=0$ 时两份都必开。

## 三维实心盒的条件影响

取 $0<\beta<\beta_c$，在三维自由盒中任意给普通强度 $0<J_e\le\beta$。取 $B=\beta_c$，并取 $0\le c_e\le c_0\le c_*$，$\beta e^{C_B c_0}\le\beta_c$。在一组报告点 $T$ 上，记 $A_{ef}$ 为真空中任意固定其余报告后，翻转 $f$ 对 $e$ 取开概率的最大影响，$A_{ee}=0$。去掉无随机性的坐标。则
$$
      \boxed{\qquad
      A_{ef}\le C c_e J_e J_f
                 \sum_{i\in e,j\in f}G_{\beta_c}(i-j)^2
             \qquad(e\ne f).
                    \qquad}                                       \tag{5}
$$
这里的常数可只依赖 $B$，并不随盒子、$T$ 或已给的开闭状态改变。

确实用 $\langle\cdot\rangle$ 表示固定其余记录并去掉 $e,f$ 后的角图，记 $U=\exp(J_e C_e), V=\exp(J_f C_f)$。两种开概率之差为
$$
   \frac{c_e\operatorname{Cov}(U,V)}
        {\langle U\rangle(\langle UV\rangle-c_f\langle U\rangle)} .
$$
分母有一致正下界。给 $e,f$ 放入从零到原强度的两个普通键，用对数配分的矩形差，得到
$$
    \log\frac{\langle UV\rangle}{\langle U\rangle\langle V\rangle}
       =\int_0^{J_e}\int_0^{J_f}\operatorname{Cov}_{s,t}(C_e,C_f)\,dt\,ds.
$$
由 (1) 第二行，协方差至多为两种交叉点积乘积的半和，第一行使每个点积至多为全格 $G_{\beta_c}$。配分比有界，即得 (5)。

特别在[均匀薄层的匹配 (1)](layer.md#结论)或[闭迹删点的匹配 (4)](contrast.md#远处一条键的合计亏量)中，以 $d=2p$ 取得测试集 $E$。在该集用同一固定的 $c_0>0$ 读取报告，真空中 $\sup_e\sum_f A_{ef}=o(1)$。这比只在未条件化时有小的平方行和多了对任意其它报告的控制。同时在整份 $E$ 表上，两种物理流可以耦合到以 $1-o(1)$ 的概率完全同表，由 (4) 和两种匹配的总响应上界即可。仍需控制按一条边净方向均值的平方改权后的真空亏量。开闭记录也没有显示开边上各支箭头的定向。
