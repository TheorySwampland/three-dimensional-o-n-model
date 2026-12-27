# 四分量真实二次势在真面上的解析逼近

**研究推导，待复核。** 在[变方向二次势](../blocktilt/ordered.md#结论)的三维最近邻零场球面取 $N=4$。在偶周期磁化率端点先取该温度的周期热力学极限。设 W，取 $3/2<\rho<2$ 的宽二荷纪录和混色磁链的共同子列。不假设二荷局部可积。

## 真面空间

固定第一坐标零面，反射记作 $\theta$，给定面上自旋的条件期望记作 $\Pi$。取实对称无迹阵
$$
 D=\operatorname{diag}(1,1,-1,-1),\qquad
 V_R(v)=\frac1{R^3 b_R}\sum_i v(i/R)s_i^\top D s_i .
$$
$v$ 为开负侧的实光滑紧支窗，可变号。允许在固定有限维窗族取实参数。对充分小的 $t$，写
$$
 L_R(t)=\frac{\Pi\exp(t V_R(v))}
                         {\langle\exp(t V_R(v))\rangle},
 \qquad L_{R,k}=[t^k]L_R(t).
$$
则对某个 $a>0$ 有
$$
 \boxed{\begin{aligned}
    \lim_{n\to\infty}\limsup_R
      \Big\| L_R(t)-\sum_{k=0}^n t^k L_{R,k}\Big\|_2&=0
                                        &&(|t|<a),\\
    \lim_{M\to\infty}\limsup_R
    \mathbb E\big[L_R(t)^2\,;\, L_R(t)>M\big]&=0
                                        &&(|t|<a).
 \end{aligned}}                                                   \tag{1}
$$
还可把第二行的 $L_R(t)^2$ 换成任意固定的 $|L_{R,k}|^2$，随之在事件中使用 $|L_{R,k}|$。第一行只在先格距后阶数的意义使用。下文也给出真面内积的极限。

## 势下圈表的矩

写 $\ell_\gamma(u)$ 为无色圈在窗 $u$ 上的实际时间除以 $R^3 b_R$，$Q$ 为包含所用窗的固定大盒。先给 $D$ 加非负小势 $t v_+$，这里 $v_+=|v|,\ t\ge0$。圈按[无色配分](../fock/pressure.md)换权，给定无色表后各圈独立分到两平面，平均符号为 $\tanh(t\ell_\gamma(v_+))$。任意固定 $p\ge1$ 有
$$
       \|S_4\|_{p,t}\lesssim_p1,\qquad S_j=\sum_\gamma\ell_\gamma(Q)^j .
$$
这是[分格 (4)](../fock/pressure.md#三次和的二阶矩)，小势的窗口不读 $p$。

取固定表 $0\le h_{ij}\le1$，两处位置均在 $Q$。记
$$
   U_\gamma=\sum_{ij}h_{ij}\ell_\gamma(i)\ell_\gamma(j),\qquad
   S=\sum_\gamma U_\gamma,\quad
   Y=\sum_\gamma U_\gamma\tanh(t\ell_\gamma(v_+)).
$$
以 $\ell_\gamma(i)$ 简记在 $i/R$ 上的原子质量。若 $h$ 只取两位置相距至少固定 $\delta>0$ 的对，则
$$
                    \|S\|_{p,t}\lesssim_{\delta,p}1 .               \tag{2}
$$
更精确地，若把 $h$ 限制在相对边长 $r\le1$ 的一只小盒，两点至少相距 $\delta r$，则右端多得 $r^{2\lambda}$，$\lambda=3-\rho>1$。最小档 $r=1/R$ 允许重合。

为证，写 $A,B$ 为按圈号分到第一、第二平面的两份和。沿用[两平面的差 (1)](../blocktilt/fair.md#有限图)。给定平方振幅 $a$，两份条件独立，其条件均值 $f(a),g(a)$ 是方向相反的单调函数，因为倾斜只用 $a$，两块角图未变。振幅律仍满足 FKG。取 $g'$ 与 $g$ 同律、与 $f$ 独立，有
$$
   \|f-\mathbb E_t B\|_{p,t}\le\|f-g'\|_{p,t}
       \le\|f-g\|_{p,t}\le\|A-B\|_{p,t}.
$$
对 $g$ 同样，且由条件独立 $\|A-g\|_{p,t}\le\|A-B\|_{p,t}$。所以
$$
 \|S-\mathbb E_t S\|_{p,t}
    \le C\|A-B\|_{p,t}
    \le C_p\left\|\left(\sum U_\gamma^2\right)^{1/2}\right\|_{p,t}
                                + C\|Y\|_{p,t}.                      \tag{3}
$$
末式按无色表给定后的独立符号中心化，用独立副本对称化及 Khintchine。首项由小盒四次和给 $O_p(r^{2\lambda})$。
对 $\epsilon>0$，将 $\tanh$ 按是否超过 $\epsilon$ 拆开，写 $Q'$ 为小盒，则
$$
  Y\le\epsilon S+C_\epsilon\sum_\gamma\ell_\gamma(Q')^2\ell_\gamma(Q)^2
     \le\epsilon S+C_\epsilon S_4(Q')^{1/2} S_4^{1/2}.
$$
后项的 $p$ 阶范数仍为 $O_{\epsilon,p}(r^{2\lambda})$。按[两点开口](../fock/pressure.md#给两枚不同的圈分平面)，$\mathbb E_t S$ 至多为同一表上第一平面二荷的积分，由[势下短表](sector.md#短表)至多为 $C_\delta r^{2\lambda}$。取 $\epsilon$ 小，吸收即得 (2) 和小盒版本。去掉小盒限制时直接用大盒的四次和。

于是 $\|S_3\|_{p,t}\lesssim_p1$。按最大距离二进档 $r$，基座为 $O(r^{-3})$ 个固定倍 $r$ 盒 $Q'$。每只盒里有一对相距 $\gtrsim r$，仍以最小档为例外。对 $\ell_\gamma(Q')\le r^\lambda$ 的圈用 (2) 多付第三枚 $r^\lambda$，其余用 $r^{-\lambda}S_4(Q')$。逐档共付 $C r^{3\lambda-3}$，可求和。

将 (3) 用于任意 $h$，此时 $Y\le Ct S_3$，有
$$
            \|S-\mathbb E_0 S\|_{p,t}\lesssim_p1 .                  \tag{4}
$$
确实只须解释更换中心。$2\mathbb E_t A=\mathbb E_t(S+Y)$ 是第一平面二荷的和，$2\mathbb E_t B$ 为第二平面的和。[两种染色](sector.md#有限图)使两者分别在原值 $\mathbb E_0 S$ 的上下两边。故中心误差至多 $\mathbb E_t Y$。有号的有界 $h$ 按正负部相减。

## 真值与系数的交叉内积

令 $w=v\circ\theta$，并以 $C(v,w)$ 记 $\langle V_R(v)V_R(w)\rangle$ 的极限，即用 $K$ 的分离二点积分。定义
$$
 A(v)=A_{\rm tens}(vD),\qquad
 B(t,s)=e^{ts C(v,w)}
            \frac{A(tv+sw)}{A(tv)A(sw)}
$$
其中 $A_{\rm tens}$ 用[分离级数](../fock/tensor.md#二点扣除)，故 $B$ 在某一双盘内解析。由[两份真势 (1)](../blocktilt/ordered.md#结论)及反射，
$$
               \mathbb E L_R(t)L_R(s)\longrightarrow B(t,s).
                                                                    \tag{5}
$$
$t,s$ 是充分小的实数。两个变量都改为任意固定次数的取系数时，按该文的逐项版本仍成立。断言还可只对 $s$ 取系数，保留 $t$ 的真实值。
在零势无色表上用随机整函数
$$
 P_R(t,s)=\exp\{-\tfrac12\langle V_R(tv+sw)^2\rangle\}
              \prod_\gamma\cosh(t\ell_\gamma(v)+s\ell_\gamma(w)).
$$
其期望即扣二点的真配分，记 $Z_R(t,s)$。只要证明
$$
         [s^k]Z_R(t,s)\longrightarrow [s^k] A(tv+sw)                \tag{6}
$$
即可，因为 $C_R(v,w)$ 也有极限，原点附近分母有正下界。

[系数平方 (3)–(4)](../blocktilt/product.md#两份符号)原样适用于有限多变量。具体将两份符号的窗各取为 $tv+sw,t'v+s'w$，读四个次数指标 $(j,k,j,k)$，由分离级数在共同小多盘的 Cauchy 界得
$$
     \limsup_R\mathbb E\left|[t^j s^k]P_R\right|^2
                    \le C a_0^{-2j-2k}
$$
对某个 $a_0>0$。同文的整函数紧性也适用，实二次和按极化取有限个，四次和由 $S_4$ 控制。因此在任一整函数聚点测度下，期望可在小双盘逐项求和，系数和正是 $A(tv+sw)$。要传递 (6)，只剩 $[s^k]P_R(t,s)$ 在零势下的一致可积性。
取 $t$ 为实数。$P_R(t,0)$ 由窗 $|v|$、剂量 $|t|$ 时的正函数乘常数上控，见[定心差 (4)](../blocktilt/ordered.md#在真实剂量取绝对值)。该正函数期望有固定正上下界，按[无色配分的熵界 (1)](../fock/pressure.md)一致可积，按它归一倾斜就是 (2)–(4) 的圈律。考察
$$
     \partial_s^l\log P_R(t,s)\big|_{s=0},\qquad 1\le l\le k .
$$
当 $l=1$，将 $\tanh(t\ell_\gamma(v))$ 换为 $t\ell_\gamma(v)$，绝对误差总和至多 $C S_3$，其余恰为 (4) 的中心二次和乘 $t$。$l=2$ 时将 $\operatorname{sech}^2$ 换为一同理。$l\ge3$ 时直接用 $\log\cosh$ 的实轴高阶导数有界，付 $C_l(S_3+S_4^{l/4}\mathbf1_{\{l\ge4\}})$。所以
$$
                  \frac{[s^k]P_R(t,s)}{P_R(t,0)}
$$
在支配的圈律下有全部固定阶矩，乘回去即得一致可积性。由此证明 (6)。

将 (5) 的三个版本用于第一行 (1) 的差的平方。先取格距极限，恰为 $B$ 的 Taylor 级数中两个次数都超过 $n$ 的部分在 $(t,t)$ 求值。故第一行成立。

## 由分离的时间层逼近

对固定 $k$，$L_{R,k}$ 是下列 $j\le k$ 的向量的线性组合，系数有极限，
$$
        \Pi[t^j]\exp\{t V_R(v)-t^2\langle V_R(v)^2\rangle/2\}.
$$
这由除以 $Z_R(t,0)$ 即得。将第 $j$ 个向量极化，它相当于在 $j$ 个位置对二次势作所有部分匹配的二点扣除。把第一坐标时间分成有限多个宽 $\delta$ 的小段，两端各去 $\delta^2$。在该向量中只保留 $j$ 个位置各在不同的小段内芯的项，仍对保留表作同样扣除。记所得向量为 $F_{R,j,\delta}$。

固定 $\delta$，这是有限多个乘积窗，故该截断引起的真面平方误差可由[逐项极化](../blocktilt/ordered.md#结论)求极限。计算时，两个同侧的扣除都保持，跨面没有扣除。这正是分离的 $W_{[j]}$ 向量对应的反射平方，积分限于两侧各自未被保留的位置表。确实全表扣除改成只扣两侧内部的配对，相差的生成因子正是 (5) 的跨面指数，系数也适用于分片窗。由[反射可积性 (1)](../fock/tensor.md#二点扣除)，未保留部分的积分范数趋零。这里两时间相同是零体积，全部边带的体积也趋零。

每个固定 $j,\delta$ 的 $F_{R,j,\delta}$ 有一致四阶界。二点常数均已分离，故只需证明若干时间互离的真二荷乘积传到面的四阶界。按时间从远向近递推，用[相向读数 (1)](../flux/bridge.md#结论)，在每处读数与上一步的远侧变量之间留出一张中间面，先将该变量预测到中间面。具体可从常数一的 $L^\infty$ 开始，每次把范数的倒数增加 $1/(4j)$，取近侧测试在新范数的对偶空间。此时两测试倒数阶数之和严格小于一，各步用过的空带宽度可取固定正比例，常数只依赖 $j,\delta$ 和几何。于是所得预测有四阶界，再用三角不等式作窗积分。

所以每个 $L_{R,k}$ 都能在先取格距上极限的二阶范数下由具有一致四阶界的向量逼近。由第一行 (1)，真实 $L_R(t)$ 也有同样性质，故得平方一致可积。以上在真面上使用原温度的热力学极限，固定 $R$ 时所有支撑都有限。若先在偶周期图上用本面和相对面，固定 $R$ 后预测的平方及与局部面测试的内积都由反射和局部矩传递。用极限面上有界柱函数在二阶空间的稠密性也给相同的逼近。
