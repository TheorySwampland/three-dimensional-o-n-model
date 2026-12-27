# 解析替代在短路上的两个不同余项

**研究推导，待复核。** 用[移动表与有限驻定弧](contact.md)的记号。$h$ 是[整闭包的解析生成元](../transport/valuation.md#结论)，与磁维数无关。取[解析替代 (1)](../transport/force.md#解析替代与相对配对)的 $N=1$，记为 $f$，相应对称正定矩阵为 $G$。若 $F\equiv0$ 已可用[满维片](../joining/sheet.md)。以下 $F$ 不恒为零。

## 两份解析参照

取[磁图满秩检测行](../analytic/frame.md) $P$，记 $\mathbf Z_0=\mathbf Z(0)$，并写
$$
     \phi(x)=P(\mathbf Z(x)-\mathbf Z_0),\qquad
     J=D\phi(0),\qquad g^\circ(x)=J f(x).
$$
实解析 $\phi$ 在零处局部可逆。确实在 $a=t v\bmod t^2$ 用[有限弧极限 (1)](contact.md#结论)就有
$$
       D(P\mathbf Y_s)(0)\longrightarrow J ,
$$
左侧有[共同逆界](../analytic/coordinate.md#以实际位置为原点)。写 $\mathfrak W,\mathfrak D$ 为[实际磁柱控制场](../analytic/coordinate.md#两条约束)，特别 $\mathfrak D(\mathbf Z_0)=0$。在字母参数 $x$ 中定义一形式
$$
 \begin{split}
      \Omega_Y &= d\mathbf Z-\mathfrak W(\mathbf Z)\,d\phi,\\
      \Omega_g &= dg^\circ-\mathfrak D(\mathbf Z)\,d\phi .
 \end{split}                                                        \tag{1}
$$
第一式在任意预留表权的空间中取。

对[一次变换的短路](resolve.md#在一份图内先到零层)从 $z$ 到 $x$ 有
$$
 \boxed{\qquad
      \int_\gamma\|\Omega_Y\|\le C|h(x)|,\qquad
      \int_\gamma|\Omega_g|=o(1)|h(x)| .
        \qquad}                                                     \tag{2}
$$
小量在 $x\to0$，不限定 $|h(x)|$ 与 $|x|$ 的关系。只在第二式需要小量。对第一式的后续使用总有一次额外的路长因子。

## 先在实际层求导

设 $a(t)$ 是任一过零的实解析弧，$m=\operatorname{ord} h(a)<\infty$。由[阶数相等](../transport/valuation.md#结论)及解析替代，
$$
             F(a)=c\,t^m+O(t^{m+1}),\qquad
             f(a)=c\,t^m+O(t^{m+1}) .
$$
$m\ge2$。在实际基时刻 $s$ 写
$$
 \begin{aligned}
    \phi_s(y)&=P(\mathbf Y_s(y)-\mathbf Y_s(0)),\\
    b_s(y)&=\phi_s(y+f_s(y))-\phi_s(y) .
 \end{aligned}
$$
实际磁柱漂移 $g_s$ 满足 $b_s\sim g_s\circ\phi_s$，$\sim$ 沿用[有界系数环](../analytic/germ.md#有界系数的意义)。在代入 $a$ 以前沿 $y$ 求导，按[两条约束](../analytic/coordinate.md#两条约束)
$$
    d\mathbf Y_s\sim\mathfrak W(\mathbf Y_s)d\phi_s+H_s f_s,\qquad
    db_s\sim\mathfrak D(\mathbf Y_s)d\phi_s+L_s f_s ,
                                                                    \tag{3}
$$
这里的乘子为逐阶一致有界的形式一形式，因 $b_s$ 由有界矩阵乘 $f_s$ 得到。

在 $a$ 上，[固定位置极限](../analytic/shift.md#固定位置的系数)给 $f_s(a)\to F(a)$ 到每个有限次数。[有限驻定弧](contact.md#结论)给
$$
      \mathbf Y_s(a)\to\mathbf Z(a),\qquad
      \phi_s(a)\to\phi(a)\pmod {t^m}.
$$
但漂移还多一次。由
$$
     b_s=\left(\int_0^1 D\phi_s(y+u f_s(y))\,du\right)f_s(y)
$$
及 $f_s(0)\to0$，括号内常数项趋于 $J$，其它各固定次有界，遂得
$$
                   b_s(a)\longrightarrow Jc\,t^m
                                    =g^\circ(a)\pmod {t^{m+1}} .
$$
此处先于取极限按[带小常数的代入](../analytic/germ.md#有界系数的意义)截到任一充分高的固定次即可。

对 (3) 沿弧读出并令 $s$ 趋于无穷。右边两个乘子项在 $t^m$ 以下均趋零。第一式可读出至 $t^{m-2}$。第二式可多读 $t^{m-1}$，因为 $d\phi_s(a)/dt$ 在该次的未知系数只乘 $\mathfrak D(\mathbf Y_s(0))\to0$。所有全纯运算在固定的表权间距内用逐阶连续性。因此
$$
       \operatorname{ord}\,\Omega_Y(a)[\dot a]\ge m-1,\qquad
       \operatorname{ord}\,\Omega_g(a)[\dot a]\ge m .
$$
用[逐弧到实路 (5)](resolve.md#更弱的逐弧输入)即得 (2)。无需形式漂移本身收敛，也未用实驻定片的切向张满整个磁三次层。
