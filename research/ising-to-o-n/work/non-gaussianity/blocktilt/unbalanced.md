# 不对称的两荷灵敏度去掉分量限制

**研究推导，待复核。** 取[固定倍率下界](carrier.md#结论)的假设、根势归一、内外轴盒及取限次序。把分量数扩至**全部固定有限整数 $N\ge3$**。这里给出[按真实响应归一的报告](reach.md)的变式，在熵权很小时仍保留这一份权的一次方。

## 结论

固定 $p$。以 $m_p$ 表[轴盒内的最小响应](carrier.md#结论)。有与外倍率上限 $L$ 无关的 $M,c>0$，使
$$
         \boxed{\qquad
               \liminf_r m_p(s)/m_p(r)\ge c
                         \qquad(Mr\le s\le Lr).
                \qquad}                                             \tag{1}
$$
特别[连续好档 (7)](carrier.md#连续好档)对所有上述分量数成立。这里不要求内端的归一磁响应有正下界。

## 允许两根轴的复报告

在[横向报告 (1)](reach.md#记号与结论)中把 $c_i$ 换成两份权 $0\le c_i^\pm\le C_*$。只要求
$$
               c_i^+ a_{j,i}(h)\le C_*,\qquad K(i,h)\le C_* .
$$
其余条件不变，$c_i^\pm$ 在 $D$ 外补零。置
$$
 \begin{aligned}
     U_i&=\frac{\mathrm i}{\sqrt{2n}}
                     (c_i^+\bar S_i-c_i^- S_i),\\
     A&=(c^+Kc^-+c^-Kc^+)/(2n),\qquad \Gamma=I+\gamma A,\\
     T&=I-\frac{\gamma}{2n}c^+\Gamma^{-1}c^- K .
 \end{aligned}                                                       \tag{2}
$$
则[全部混合项的非负下极限 (3)](reach.md#记号与结论)仍成立，$\gamma_0$ 的依赖不变。

给出所需改动。使用实记录 $y$，插入
$\exp(\sqrt\gamma\,y^\top U-\gamma U^\top U/2)$，不取复共轭。两权严格正时，这是[逐点 Lorentz 报告](boost.md#实锥)，取 $q_i=\tfrac12\log(c_i^+/c_i^-)$，$v_i=\gamma c_i^+c_i^-$。允许一权为零，逐个格距令这份权从正侧降到零，积分在复紧集上一致收敛，以保持实稳定逼近。原配分与带固定闭锥插入的积分为实数。$A$ 是双线性的协方差，行绝对和一致有界，故取小 $\gamma_0$ 后 $\Gamma\succ I/2$。它给真正的参考高斯，不要求原报告给出正测度。

[高阶界 (6)](reach.md#只控制报告位置的高阶)仍然成立。直接在每处取两种实稳定坐标
$$
                      -\mathrm i c_i^+\bar S_i,\qquad
                      -\mathrm i c_i^- S_i .
$$
不必对 $c_i^\pm$ 取逆。$U_i$ 是两种坐标之差乘固定系数再除以 $\sqrt n$。在[插入后的两点](reach.md#插入后的两点)中，带 $\bar S_i S_k$ 的二点误差乘 $c_i^+c_k^-$。平方根差上界用的是 $a_{j,i}$，故 (4) 仍为 $O(1+\sqrt{K_{ik}})$。两个 $\bar S$ 或两个 $S$ 时，按该页 (5) 分别乘两份 $c^+$ 或两份 $c^-$，同样有界。于是稳定矩 Wick 界、有限次插值和全部固定次数的几何尾原样可用。

参考律为 $y\sim\mathcal N(0,\Gamma)$。$\Lambda$ 表原报告有号密度除以参考密度，$\nu$ 为逐记录相除后的归一泛函。两者均在参考律下使用。零配分只在零测集，因为配分关于 $y$ 实解析、积分后为一。非零测试窗下各 $\nu[V^j e^{W_f}]$ 不恒零也同理，未归一积分的 $j$ 次系数按参考律平均仍严格正。由
$$
                   \pi[U W_f]=c^- K f/\sqrt{2n}
$$
把[条件生成式](reach.md#匹配参考与条件稳定)中的 $d(f)$ 换成 $\sqrt{\gamma/(2n)}\,\Gamma^{-1/2}c^- K f$。用[有号 Hermite 等式](../forecast/signal.md#恒等式)，仍有 $\Lambda\to1$ 于二阶，乘 $\Lambda$ 后的各固定系数一致可积。应用[最高项的符号](leading.md#在一批记录上积分)时，可先把 $\Lambda\le0$ 的事件去掉，因其参考概率趋零，乘 $\Lambda$ 后的系数在此的贡献趋零。在余下事件只用实稳定性、紧性及普通系数的收敛。

最后按参考律积分时，只须把 $\Lambda$ 乘回去，按给定原自旋的高斯指数恒等式作复延拓。在每个固定格距上所有信号有界，故逐次积分合法。线性项的负荷部分用 $c^+$，恰为 $W_{Tf}$，证明所述混合项结论。

## 只调内端

现在取达到 $m_p(s)$ 的外窗 $W$，不调其权。内窗从[两份权](carrier.md#适合报告的两份权)中的 $P^0$ 起，固定支撑和 $G(0,P)=1$。令 $P'=g_r P,W'=g_rW$，以 $h=P'+W'$ 代入 $Q_j$。极小化
$$
         \sum_{j=1}^p\log Q_j(h)
                           - C\sum_i G(0,i) P_i^0\log P_i,
                        \qquad C>p(p+1).
$$
边界处分母的下界可以依赖本次的有限位置集，故可取内点极小。所有导数非负，关于 $P$ 的总 Euler 导数不超过 $\sum_j j$。乘子方程给
$$
           P\le2P^0,\qquad n P'_i a_{j,i}(h)\lesssim 1
                                 \quad(i\in I_r,\ 1\le j\le p).
$$
确实乘子方程的每一行是
$P_i\sum_j\partial_{P_i}\log Q_j+\lambda G(0,i)P_i=C G(0,i)P_i^0$
且 $\lambda\ge C/2$。取
$$
              D=I_r,\qquad c_i^+=nP'_i,\qquad c_i^-=1\quad(i\in D).
$$
按[两座轴盒 (3)](carrier.md#适合报告的两份权)，$K(i,W')\asymp1$ 于 $D$。其余报告条件均满足，$K(i,P')$ 只用内端行和。

写 $B=(I-T)W'$。对固定充分小的 $\gamma>0$，有
$$
      B_i\asymp\gamma P'_i,\qquad
      F_i\asymp\gamma P'_i,\qquad F=T^{-1}B.                        \tag{3}
$$
两者均支在内盒。对 $B$，用 $\|\Gamma^{-1}-I\|_{\infty\to\infty}\lesssim\gamma$ 于 $D$，再乘回最外侧的 $c_i^+$。对 $F$，注意 $I-T$ 在支于内盒且以 $P'_i$ 为单位的最大模范数下的算子范数为 $O(\gamma)$，因为 $K(i,P')$ 有界。故 $F=B+O(\gamma^2 P')$ 逐点成立。全部常数可独立于 $L$。

## 不再用逐项积正性

用 (2) 的报告取 $f_1=W', f_2=F$。这两窗均由固定倍 $h$ 支配，$n$ 倍平方和在固定 $L$ 时有界。格距极限中 $Q_p$ 在 $TW',TF$ 上的每个混合系数除以 $Q_p(h)$ 后有非负下极限。又
$$
      W'=TW'+TF,\qquad W'+B=TW'+2TF .
$$
逐项比较得
$$
     2^p Q_p(W')\ \ge\ Q_p(W'+B)-o(Q_p(h))
                 \ \ge\ (c_2^p-o(1))Q_p(h)
$$
其中第二步只用 (3)、$W'+B\ge c_2 h$ 及原表系数非负。因为 $P\in\mathcal H_r$，有
$$
          Q_p(h)\ge Q_p(P')\ge p!\,g_r^{p/2}m_p(r),\qquad
          Q_p(W')=p!\,g_r^{p/2}m_p(s).
$$
这就给出 (1)。没有用[对称报告中的粗比较 (5)](carrier.md#适合报告的两份权)，因此不要求两个平面的逐项积正性。
