# 两组标号的实稳定分离

**有限维引理，研究推导待复核。** 为把[奇偶读数](sign.md)扩到未测量的完整自旋，先在实稳定多项式上处理任意有限组奇偶标号。以下 $I=A\sqcup B$ 是一组有限指标，$d=|I|\ge2$。对偶数大小的子集 $S$ 给非负数 $m_S$，奇数大小取零，假设
$$
     P(z)=\sum_{S\subset I}(-\mathrm i)^{|S|} m_S \prod_{i\in S} z_i
$$
在各变量开上半平面内无零点。设 $L\ge2$，$m_\varnothing\ge L^{-1}$，所有 $m_S\le L$，并有
$$
                         m_{ij}\le h\qquad (i\in A,\ j\in B).
$$
则存在绝对常数 $C$，对任意 $U\subset A,\ V\subset B$ 有
$$
 \boxed{\qquad
       |m_{UV}m_\varnothing-m_Um_V|\le (dL)^{Cd} h .
          \qquad}                                                   \tag{1}
$$
下标连写表示并，单点下标略去集合号。指数代价只随未测指标的数目增长。

## 变换两个标号

对任一偶数大小的非空 $S$ 及 $j\in S$，有
$$
  \sqrt{m_\varnothing m_S}\le
       \sum_{i\in S\setminus j}\sqrt{m_{ij}m_{S\setminus\{i,j\}}}.
                                                                    \tag{2}
$$
确实将 $S$ 外变量设零，$j$ 处为 $u$，余者为 $w_i t$，$w_i>0$。得到
$$
               Q(t)-u R(t).
$$
其中 $Q$ 偶、$R$ 奇。若 $m_S>0$，$\deg R=|S|-1$。$Q$ 为非零实根多项式，$R/Q$ 在上半平面虚部非负。后一项由关于 $u$ 的根 $Q/R$ 不在开上半平面即知。实有理函数有这一性质时，真极点均一阶且留数非正，多项式部分至多一次且线性系数非负。在任一实极点或无穷远处考察上半圆的辐角变化即可。因此 $\deg Q=|S|-2$，$R/Q$ 在零的导数不小于它在无穷远处的线性系数，得到
$$
  m_\varnothing m_S\le
     \left(\sum_{i\ne j}m_{ij}w_i\right)
     \left(\sum_{i\ne j}\frac{m_{S\setminus\{i,j\}}}{w_i}\right).
$$
两和均限在 $S$ 内。优化正数 $w_i$ 即证 (2)，零项用极限。若 $m_\varnothing=0$ 或 $m_S=0$ 则不等式自动成立。

还允许在 (2) 的每一个下标上取与同一偶数集 $F$ 的对称差。事实上对每个 $i\in F$ 作 $z_i\mapsto-1/z_i$ 并乘 $z_i$，保持无零点，系数恰是上述换标乘公共因子 $\mathrm i^{|F|}$。例如取 $a,b\in A\setminus F$，$F\subset A,\ V\subset B$ 都为偶数集，$S=\{a,b\}\cup V$，以 $j=a$ 为支点，分别用 $F$ 及 $Fab$ 作对称差。两式相减的比较给
$$
 \left|\sqrt{m_F m_{FabV}}-\sqrt{m_{Fab}m_{FV}}\right|
     \le \sum_{i\in V}
            \sqrt{m_{Fai}m_{Fb(V\setminus i)}}+
           \sum_{i\in V}
            \sqrt{m_{Fbi}m_{Fa(V\setminus i)}} .                    \tag{3}
$$
实际上右侧两和的最大值已足够。

## 奇偶分开

把 $H=d L$。若 $U,V$ 均奇，则按 $|U|+|V|$ 递推 (2)，得
$$
                          m_{UV}\le H^{4d}h .                        \tag{4}
$$
每次从 $U$ 指定一枚支点，用右侧平方至多为 $d$ 乘各项平方之和。若第二点在 $V$，本对已付 $h$，余项至多 $L$。若在 $U$，余下两边仍奇。每轮至多再付 $H^4$。若只有一边奇，(1) 左侧为零。

现在两者都偶，固定 $V$，令 $b=m_V/m_\varnothing\le L^2$，$h_*=H^{4d+2}h$。按 $U$ 归纳
$$
                  |m_{UV}-b m_U|\le H^{10|U|}h_* .                 \tag{5}
$$
空集成立。对非空 $U$ 选支点 $a\in U$，在 $b'\in U\setminus a$ 中取
$F=U\setminus\{a,b'\}$ 使 $f=m_F$ 最大。由 (2) 得 $m_U\le H^4 f$。又由 (2) 在 $UV$ 上用同一支点、(4) 及所有较小项的归纳式，有
$$
           m_{UV}\le H^4\big(b f+H^{10(|U|-2)}h_*+h_*\big).
$$
若 $f\le H^{10(|U|-2)}h_*$，这两个估计即给 (5)。否则 $m_{FV}\le (1+b) f,\ m_{UV}\le H^4(2+b)f$。由 (3)、(4)，两平方根之差至多为 $h_*$，和至多为 $H^8 f$。故
$$
 \begin{aligned}
    |m_{UV}-b m_U|
       &\le f^{-1}|f m_{UV}-m_U m_{FV}|
                         +(m_U/f)|m_{FV}-b f|\\
       &\le H^8 h_*+ H^4 H^{10(|U|-2)}h_* .
 \end{aligned}
$$
这证明 (5)，也给出 (1)。特别这里没有除以一串可能极小的条件概率。

## 还有连续的坐标

下面的应用需要每个标号保留一份实源。取固定有限图，带最近邻铁磁 XY 作用，可有某些点固定 $Y$，也可事先插入偶数个 $X$ 的乘积。对 $I$ 内的标号对应的不同点写
$$
      m_S(u)=\left[e^{\sum_{i\in I}u_iY_i}\prod_{i\in S}X_i\right],
                        \qquad u\in\mathbb R^I .                    \tag{6}
$$
方括号表示固定分母的积分，含原有的源插入，$X$ 可以在同一点重复。由[锥稳定性及指定符号](sign.md#记录后仍有锥稳定性)，奇次项为零，偶次项非负。对每个 $u$ 若 $m_\varnothing(u)>0$，则其 $P$ 实稳定。一个直接证明是保留每点的锥源 $-\mathrm i x X+y Y$，作 $1+z\partial_x$。以开锥内方向算导数，沿该方向的对数导数虚部非正，而 $\operatorname{Im}(-1/z)>0$。故这一步保留原锥和新变量的无零点性。由极限推广到闭锥方向，在各点逐个作这种变换即可。

在从 $0$ 到 $u$ 的坐标盒中，假设上述 $L,h$ 对每个实源值同时有效。则对同样的 $U,V$ 有
$$
 \boxed{\qquad
  |m_{UV}(u)m_\varnothing(0)
                  -m_U(u_A,0)m_V(0,u_B)|
       \le C (1+\|u\|_1)^2(dL)^{Cd}h .
        \qquad}                                                     \tag{7}
$$

首先，$m_\varnothing$ 的对数在 $A,B$ 各取一个方向的混合导数绝对值至多为 $L h$，用[两实方向](sign.md#记录后仍有锥稳定性)。积分并以正数的较大者乘对数差，给出 (7) 在两下标都空时的结论。其次，对于 $U$ 非空且为偶数集，$j\in B$，有
$$
     |\partial_{u_j}m_U-(m_U/m_\varnothing)\partial_{u_j}m_\varnothing|
                           \le (dL)^{Cd}h .                         \tag{8}
$$
仍按前面的方法从 $U$ 删两点 $a,b'$ 得 $F$，$f=m_F$ 最大。若 $f=0$ 则 $m_U=0$，且 (6) 中固定所有 $Y$ 后的系数非负，所以 $m_U$ 恒零。否则用[奇偶和实坐标 (6)](pairing.md#一个奇偶和一个连续坐标)的证明，事先再插 $F$ 的各个 $X$，以 $X_a,X_{b'}$ 替代两个符号。第二处所乘 $1-\mathrm i t X_{b'}$ 即上段的微分算子，实特化仍适用。得到
$$
        |f\,\partial_{u_j}m_U-m_U\partial_{u_j} f|
            \le 2\sqrt{f m_U m_{Faj}m_{Fb'j}}
            \le 2 H^{4d+2} f h .
$$
最后用了 (4) 和 $m_U\le H^4 f$。除以 $f$，再把 $F$ 的归纳式乘 $m_U/f\le H^4$，每轮仅付 $H^4$ 和上述加项，故 (8) 成立。对 $m_U/m_\varnothing$ 积分，得到比值改动 $u_B$ 的费用。交换 $A,B$ 给另一比值。将这两项、空下标式和同一 $u$ 处的 (1) 合并即得 (7)。
