# 真二荷不能小于一侧缩近的两枚磁腿

**研究推导，待复核。** 沿用[整张三次表](triple.md#输入和结论)的 $N=3,4$、三维最近邻零场、$\beta_*$ 同温偶周期极限、W、有效图列及 $S_W,h_s,h,\beta_s,\alpha,d$。这里不要求 $S_W$ 的方差有界。把[有界方差时的根测试](anchor.md#在两根之间及外面分别测量)保留在一批特别选定的有限方向上。

## 结论

取 $h$ 的 Lebesgue 点 $x$ 及任一序列 $j/s\to x$，满足
$$
          h_s(j)\to c=h(x),\qquad \beta_s(j)\to2c .
$$
对[向内合格半径](../frame/fan.md#相隔很远的尺度) $r\downarrow0$，即 $G(v)\lesssim(r/v)^{\rho'}G(r)$ 于 $0<v\le r$、$\rho<\rho'<2$，取 $x-\tfrac34 r e_1$ 周围半径 $r/16$ 球的均匀概率窗 $a_r$。也可用相反方向。记
$$
        Q_s(a,b)=\tfrac12
              \langle S_W^2\bar S_a\bar S_b\rangle_q,
        \qquad Q_s(a)=Q_s(a,a).
$$
球窗用格胞密度。先固定一列这样的半径，取共同子列使每个 $Q_s(a_r)$ 均有极限。若 $A_s=\langle S_W^2\bar S_j^2\rangle_q/(\alpha d)$ 沿所取列有极限 $A$，则
$$
       \boxed{\qquad
            \limsup_{r\downarrow0}\lim_s Q_s(a_r)
                       \le A/2 .
        \qquad}                                                     \tag{1}
$$
结论作用在每一个共同聚点。各球的格距极限在同一列上取，不能分别挑选格距列。

## 四次项和二次项各有一份未知量

若 $c=0$，由普通配对 $Q_s(a_r)\le (\int h_s a_r)^2$ 即得。设 $c>0$，将 $S_W$ 除以 $c$，以下先用 $c=1$ 的规范；$A,Q_s$ 同除以 $c^2$。在测量区域删去 $h_s>M$，取定 $M>2$。沿用[三次表](triple.md)的 $V,B,H,U,X,Y$，给出第一槽的密度 $a$ 使 $X=\int h_s a$，即 $w_{i,1}=-s^{-3/2}a_i$。

在任意固定有限批有界列上，按系数极限有
$$
  P_{V^2}=Q(a),\qquad
     P_{V^2 H}=Q(a)Y^2-2L(a)Y+A                                  \tag{2}
$$
其中 $Q$ 是 $Q_s$ 的二次型极限，$L$ 是实线性式。先在这些列中加入两槽分量及两枚调节 $X,Y$ 的列。按[有界外窗证明](anchor.md#初始的四次式只差常数)，只有将 $P_{V^2}$ 认作 $X^2$ 的一步需要方差界。次数上界仍为二、三、四，双次数未变，零阶 $A_s$ 仍有界。在三行 Rayleigh 中，第一行最高次给 $[P_{V^2B}]_3=Q(a)Y$，第二行给 $[P_{V^2H}]_4=Q(a)Y^2$。第三行在 $Y\ne0$ 处给
$$
                       P_{V^2H}\le (XY-2)^2 .
$$
剩余二次项对两槽分别线性。固定第一槽及 $Y\ne0$，在第二槽的等值超平面上可任意移动，故该项只能有 (2) 的形式。再对 $Y$ 取判别式，
$$
       (L(a)-2X)^2\le(4-A)(X^2-Q(a)),\qquad Q(a)\le X^2 .          \tag{3}
$$
后一式也可由两枚 $V$ 标签的 Rayleigh 直接读出。由普通配对，$Q_s$ 的双线性绝对值受两份 $\int h_s|a|$ 的积控制，故 $|L(a)|\lesssim\lim\int h_s|a|$。特别 (2) 中第一槽的变化只需按这个一次量控制。

## 有限方向上同时接近同一份平均

任取所给合格半径的一列趋零子列。对每个 $n$ 从中取 $n$ 个充分分离的球，使每球内 $h$ 与一的平均绝对差小于 $n^{-2}$。置 $\chi$ 为这些概率密度之和，$a_*=\chi/n$，在选定子网上读。取格距系数聚点，
$$
                   q_n=Q(a_*),\qquad l_n=L(a_*).
$$
定义 $L(a_*)$ 可在第二槽选一根 $Y=1$ 的辅助列。不同报告参数和根位置同时加到一列方向表，先取可数多个参数，$L(a_*)$ 是同一个数。由 (3) 可再沿 $n$ 子列得 $q_n\to q_*,\ l_n\to l_*$。

按[两份自配有界的设计](anchor.md#保持两份自配有界)，取 $\gamma=b/n$，$b>0$ 固定，报告
$$
   \mathcal B=2^{-1/2}\left(\sqrt{\gamma\chi},
                            -\sqrt{\gamma\chi}/G(x-\cdot)\right),
   \quad \Gamma=I+\mathcal B A_{\rm mag}\mathcal B^\top,
                    \qquad C=\mathcal B^\top\Gamma^{-1}\mathcal B .
$$
这里 $A_{\rm mag}$ 是原磁协方差，勿与 $A$ 混用。令 $R_0$ 为 $X,Y$ 的两行，$R_0 C R_0^\top$ 的两个对角及负的非对角均趋于 $m=b/(2+b)$。取 $R_0$ 的右逆 $J$，第一列只有第一槽，密度为 $a_*/\int h_s a_*$，第二列只含第二槽。用 $D_0=\Gamma^{-1/2}\mathcal B$。在[实根测试 (2)](../harmonic/roottest.md#结论)中取仿射位移
$$
      (I-C A_{\rm mag})w(u)=J(\xi-u),\qquad u=R_0D_0^\top z ,
$$
使更新均值恒为指定的 $\xi\in\mathbb R^2$。在格上用该测试中的实际斜率和收缩矩阵取精确根。固定 $b,n$ 时各列范数有界，允许依赖球表。

用 Hermite 均值时，未知的输入多项式只在 $J$ 的两列和 $C R_0^\top$ 的两列上被缩并。这四列的第一槽密度分别与 $a_*,0,m a_*,-m a_*$ 在 $\int h_s|\cdot|$ 下相差 $o(1)$，次序为先格距后 $n\to\infty$。前两列由定义。后两列在 $L^2(\chi\,dz)$ 写法下分别是
$$
           \frac{\gamma\chi}2\,\Gamma^{-1} h_s,\qquad
            -\frac{\gamma\chi}2\,\Gamma^{-1}(K(j,\cdot)/G(x-\cdot)).
$$
此处 $\Gamma^{-1}$ 作用在括号内的函数，乘 $\chi$ 后才还原成体积密度。由[球间秩一反演](../harmonic/shell.md#在一侧选许多球)及[截去大行](anchor.md#保持两份自配有界)，压到保留网后，括号内函数均与一相差 $o(\sqrt n)$，逆阵作用后与常数 $1/(1+b/2)$ 相差 $o(\sqrt n)$。用 $\gamma=b/n$、$h_s\le M$ 和 Cauchy 得所称一次误差。四列的 $Y$ 取值均有界，分别是 $0,1,-m+o(1),m+o(1)$。

因此在上述**有限列**上，(2) 可按原系数的逐项缩并替换为
$$
                     q_* X^2Y^2-2l_*XY+A .                        \tag{4}
$$
没有声称在所有列同时作这个替换。具体地，先固定 $n$ 取限，四次以上的方向系数已消失。由[一步 Hermite 恒等式 (1)](../forecast/signal.md#恒等式)，实根测试所用的期望是上述四列上至多四阶系数的有限线性组合，标量系数只用 $\xi$ 与 $R_0 C R_0^\top$，在固定 $b$ 和远离重根的参数下有界。故再送 $n\to\infty$ 的替换误差趋零。不能把 $C$ 与未定的整张二次型 $Q_s$ 直接取迹。

## 在靠拢的两个根上测量

令 $v>0,\ v\ne1$ 固定，取 $Y=\sqrt{mv}$，$X=2(1-m)Y/(Y^2-m)$。同[相邻两根](anchor.md#在两根之间及外面分别测量)，格上先用收缩矩阵的实际对角和非对角取根，导数可以取成 $-\operatorname{sgn}(v-1)$ 的符号。用 (4) 及实根期望，得
$$
 \begin{split}
   q_*[(X^2-m)(Y^2-m)+4mXY+2m^2]
                   -2l_*(XY+m)+A
                  \begin{cases}
                    {}\ge0 &(v<1),\\
                    {}\le0 &(v>1).
                  \end{cases}
 \end{split}                                                       \tag{5}
$$
先取有理 $b,v$ 即足够。令 $m\uparrow1$，再从两边令 $v\to1$，得到 $A=2l_*-2q_*$。另在固定 $m$ 先令 $v\to1$，左边的极点系数为
$$
                 4(1-m)\big[(1+m)q_*-l_*\big].
$$
它必须非正，再令 $m\uparrow1$ 得 $l_*\ge2q_*$，故 $A\ge2q_*$。

最后若某一趋零的合格半径子列上各 $Q(a_r)$ 均大于 $A/2+\eta$，则可用它挑球。删去 $h_s>M$ 的影响在各球上的 $\int h_s$ 单位趋零，由 $h_s\to h$ 一次强收敛及每球的平均偏差条件。由 $X^2-Q$ 作为二次型半正定，Jensen 给
$$
       Q(a_*)\ge\frac1n\sum_{r\ {\rm 所取}}Q(a_r)
                      -\operatorname{Var}_{r\ {\rm 所取}}
                                     \left(\int h\,a_r\right)-o(1).
$$
该方差趋零，故与 $A\ge2q_*$ 矛盾。还原 $c$ 证明 (1)。
