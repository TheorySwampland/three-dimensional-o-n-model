# 给两条接入臂补回实色开边后的平方上界

**研究推导，待复核。** 采用[两臂都非空](live.md)的全部假设，包括相对单位的秩一式，固定有限 $N\ge3$。本页同时适用于 $c_s/c_r\to0$ 和有正极限的情形。$X,Y,Z$ 是三根不同实轴，含 $\sqrt2$。给内区两枚非负光滑概率磁窗 $f,g$，分别用这两根端点确定 $X,Y$ 色的接入臂。以下先送偶周期热力学极限，再送格距，最后才去普通磁场的平滑。

## 正测度

按 $d\pi=2d\Pi(w,f;w,g)/h$ 读两臂，补上共同余图的 FK 开边，再把两臂分别按 $X,Y$ 色加回，见[余图补开](../reconnect/join.md#给定路径后仍有一份余图开边)。加回以后，对每色所有块另抽独立等概符号。用 $u_e(p),v_j(p)$ 表加回后 $X,Y$ 块的普通磁窗质量，格点权 $p(i/r)/(r^3\sqrt{g_r})$，每处各乘相应实际绝对值。记 $c,d$ 为两色中含 $w$ 的块。测度总质量趋一。以下把这份带开边和独立符号的测度仍记作 $\pi$。

忘掉路径以后，这份测度也可由原图的开边和符号律乘
$$
                    \frac{2}{h}|X_w Y_w|\,u_c(f)v_d(g)
$$
得到。确实两色各有一对磁腿，在给定绝对值下分别按 Ising 的源重数和开边展开，迫使各自两端连通。在原轴直接读 $\langle X_w Y_w X_f Y_g\rangle$ 也恰好迫使两份指定配对。这里和下文 $X_f$ 等都已按内尺度定标。

## 结论

非负光滑紧支 $v$ 记
$$
     D_X(v)=\frac1{2r^3 b_r}\sum_i v(i/r)(X_i^2-Z_i^2),\qquad
     S_A^\epsilon(v)=\frac{\alpha}{2}\int v(x) A_{\eta_{\epsilon,x}}^2\,dx ,
$$
$A=X,Z$，$\eta_{\epsilon,x}$ 是非负对称光滑紧支近似单位，$\alpha=1/\sqrt2$。定义
$$
            R_X^\epsilon(v)=D_X(v)-S_X^\epsilon(v)+S_Z^\epsilon(v).
$$
令 $L_X$ 为第一条臂的真实定标占用。在任意共同聚点中，
$$
                \boxed{\qquad 0\le R_X\le2 L_X .\qquad}              \tag{1}
$$
这里 $R_X$ 是按上述顺序 $R_X^\epsilon$ 的极限，可对位置测试取联合聚点。特别是余项只能留在对应的布朗路径上。换 $Y$ 得相同结论。两份余项的位置测度相互奇异，因为两份占用测度相互奇异。

还可平均 $X$ 块的全部符号。以
$$
        S_{X,\mathrm{diag}}^\epsilon(v)=
                   \frac{\alpha}{2}\int v(x)
                              \sum_e u_e(\eta_{\epsilon,x})^2\,dx
$$
代 $S_X^\epsilon$，得到的余项极限满足更强的 $0\le R_{X,\mathrm{diag}}\le L_X$。本页未证明余项为零。

## 有号磁腿给正量上界

对任一 $j\ge0$，有格点正测度比较
$$
       \int_\pi (S_X^\epsilon(v))^j F
       \ \le\
       \frac2h\left\langle X_w Y_w X_f Y_g
                         (S_X^\epsilon(v))^j F\right\rangle          \tag{2}
$$
其中 $F\ge0$ 只读 $D_X(v)$ 与 $Z$ 的磁窗。
事实上在右边先平均 $Y$ 符号，得到 $|Y_w|v_d(g)$。再对 $X$ 写 $X_w=|X_w|\sigma_c$，展开 $X_f$ 及其余普通磁窗。$F$ 不读这些符号，留下的非零项全非负。其中 $X_f$ 取 $u_c(f)\sigma_c$ 这一项即为左边。即使 $u_c(f)=0$ 也不需要除这个数。

固定 $j,\epsilon$，右边关于所述变量的测度在格距极限中为
$$
     \mathbb E_{\rm G}\left[
        X_k X_f\,(S_X^\epsilon(v))^j F\big(D_X(v),Z\big)\right],
       \qquad D_X(v)=\frac{\alpha}{2}\int v\,\big({:X^2:}-{:Z^2:}\big).
                                                                    \tag{3}
$$
右边用独立的牛顿高斯场，$k$ 取光滑非负壳窗，使 $G*k$ 在所有位置测试及 $f,g$ 的支撑上为一。确实对任一有限组的任意固定阶矩，[多方向磁势式](copy.md#结论)及 $\ell=1$ 恰给两根外腿的 Wick 公式。所有直接项都为零，因为外端用 $XY$，沿路的每一枚真张量都是对角矩阵。等价地，按[矩阵式 (1)](matrix.md#矩阵势公式)对 $T=\operatorname{diag}(v,0,-v,0,\ldots)$ 展开，$A_C$ 为零，$Y$ 轴只留下 $m(g)=1$。这也核对了 (3) 的常数。

(2) 右边是正测度。(3) 中写出的高斯乘子可以有号，它定义的测度有小正指数矩，所以全部矩仍能确定这份测度。可把 $S_Z^\epsilon(v)$ 作为一个变量一起取限。固定平滑度时，各个位置积分都能按[多色积分界](color.md#对混色表先证积分的一致性)及普通磁窗的统一上界使用，中心移动量只改变光滑母窗的系数。故 (2) 在任一联合聚点上适用于任意有界连续非负 $F$，右边换成 (3)。各变量的固定 $\epsilon$ 紧性由 (2) 的 $j=0$ 及 $F=1$ 的各阶给出。

## 任意固定正参数

现在取任意 $t>0$。在固定 $\epsilon$ 的聚点中给 (2) 用
$$
           F=\exp[-t(D_X(v)+S_Z^\epsilon(v))]
$$
的有界截断，再对 $j$ 乘 $t^j/j!$ 求和。对充分小的 $\epsilon$，得到
$$
   \mathbb E_\pi e^{-t R_X^\epsilon(v)}
               \le \mathbb E_{\rm G} X_k X_f
                        \exp[-t R_X^\epsilon(v)] .                  \tag{4}
$$
这里没有声称格点的负平方源有统一大指数。对每一固定截断及有限部分和先取格距极限，右边要去掉截断并求和时，用
$$
            |X_k X_f|\,e^{-t R_X^\epsilon(v)}
$$
在高斯侧支配所有部分和。确实 $S_X^\epsilon(v)\ge0$，而高斯的 $R_X^\epsilon(v)$ 是中心化二次型，其二阶范数趋零，由 $G^2$ 局部可积和 Wick 平方逼近即得。中心化二次型的 $p$ 阶范数至多为二阶范数的 $C p$ 倍，故对每个固定 $t$，$\epsilon$ 充分小时该支配可积，且右边随 $\epsilon\to0$ 趋于 $\mathbb E_{\rm G}X_k X_f=1$。

## 余图和补开后的符号

用 $q$ 表已扣去两臂的余图，$Z$ 在补开前后不改。精确地
$$
                          D_X(v)=D_X^q(v)+L_X(v) ,
$$
因为第一臂只在 $X$ 上加回两倍实际时间。由[两臂的余图极限](higher.md#结论)及磁高斯 Wick 平方逼近，
$$
              D_X^q(v)-S_X^{q,\epsilon}(v)+S_Z^\epsilon(v)
                                      \longrightarrow0               \tag{5}
$$
于迭代二阶均方。余图普通磁场在计算 $S_X^{q,\epsilon}$ 时给每个余图块用自己的独立等概符号。$D_X^q,S_Z^\epsilon$ 不读这些符号。因此 (5) 仍可把 $S_X^{q,\epsilon}$ 换成其符号均值 $S_{X,\mathrm{diag}}^{q,\epsilon}$，也说明余图的各异块项系数的平方和均值趋零。

补开后除所选 $X$ 块 $c$ 外，其余 $X$ 块都是完全未变的一份余图块。事实上 $X$ 的绝对值增加只发生在第一条路径上，未由路径边打开而补开概率发生变化的边至少有一端在该路径上。由此
$$
 \begin{gathered}
      K_\epsilon(v)=S_{X,\mathrm{diag}}^\epsilon(v)
                    -S_{X,\mathrm{diag}}^{q,\epsilon}(v)\ge0,\\
      H_\epsilon(v)=\alpha\sum_{e\ne c}\sigma_c\sigma_e
                              \int v(x)u_c(\eta_{\epsilon,x})
                                                u_e(\eta_{\epsilon,x})\,dx,\\
      R_X^\epsilon(v)=L_X(v)-K_\epsilon(v)-H_\epsilon(v)+o_{L^2}(1).
 \end{gathered}                                                       \tag{6}
$$
剩余异块项只在未变块之间，故其平方和由上面余图的总平方和控制。给定路径、绝对值和分块，$H_\epsilon$ 的符号可同时反号，保持其它所列读数不变。

由 (4) 先取 $t=1$，$R_X^\epsilon$ 的负部紧。$L_X$ 已有占用极限，故 (6) 及符号对称性给 $K_\epsilon+|H_\epsilon|$ 的紧性，也就有 $R_X^\epsilon$ 的紧性。在任一极限中对 (4) 用 Fatou 得 $\mathbb E e^{-tR_X(v)}\le1$ 对每个正整数 $t$ 成立，因此 $R_X(v)\ge0$。再按 (6) 的两种符号取同一结论，
$$
                          K(v)+|H(v)|\le L_X(v).
$$
这同时证明 (1) 及其对角版本。对可数个有理线性组合和非负位置窗同时取极限，正性与 $L_X$ 的支配使各式延拓为测度式。对 $Y$ 同时作同一构造即可。
