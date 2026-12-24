# 两根异色桥的布朗相交点都在原图真实交量的支撑上

**研究推导，待复核。** 采用[同色相交](collision.md)的三维最近邻球面模型，$N=3$、周期磁化率端点 $\beta_*$、W 和可积牛顿纪录。先送热力学极限，再送格距。仍允许 $b_R/g_R\to0$。这次两条普通桥在同图上用不同实色。

## 结论

用实色 $X$ 取有编号的 $\gamma:f\to g$，用 $Y$ 取 $\omega:a\to b$，$f,g,a,b$ 是非负光滑紧支磁窗。真实自旋与开边单位见[异色真交](../reconnect/sign.md#两轴的独立符号)。给两根桥的实重数图分别补开 FK 边，记所属的 $X,Y$ 块为 $c,d$，绝对值为 $x_i,y_i$。设
$$
                  L^{XY}_{cd,R}(v)=
            \frac1{m_R}\sum_{i\in c\cap d}v(i/R)x_i y_i .
$$
取两根带时长路径及此正测度的任一共同极限。则
$$
      \boxed{\qquad
          \operatorname{range}(\gamma)\cap\operatorname{range}(\omega)
                 \ \subset\ \operatorname{supp} L^{XY}_{cd}
                                     \quad\text{几乎处处}.
             \qquad}                                               \tag{1}
$$
这里左边的两根路径有独立布朗桥的未归一乘积律，右边取的是**格点上实际交集**的定标质量。只要两条路径在开集内相遇，该开集内两枚 FK 块就有正的极限交量。本结论未证明两根有编号的格路自身在该开集内有实际交点，也没有下界比较 $L^{XY}_{cd}$ 与两条布朗桥的交点局部时间。

相应联合律是紧的，因为两色的配对各自唯一，忘掉路径后只在开边表上多权
$\sum_c c(f)c(g)\sum_d d(a)d(b)$，有全部固定阶矩。各紧区的 $L^{XY}_{cd,R}$ 用全部交量平方和开根控制，后者不超过真实混色张量窗平方的符号平均再开根。路径边缘用[整条普通桥](../saturation/zero.md#牛顿平台)及[指定配对](../arrival/linear.md#结论)。

## 在第二根桥上换一根不动色

固定光滑紧支非负窗 $v$，写 $O=\{v>0\}$。记共同极限为 $\Pi$，$D=\mathbf1_{\{L^{XY}_{cd}(v)=0\}}$。取递减趋零的门槛 $\epsilon_R$，使
$$
                 D_R=\mathbf1_{\{L^{XY}_{cd,R}(v)\le\epsilon_R\}}
$$
也共同趋于 $D$。这可沿所用收敛列选取趋零的连续性点列逐次对角化；门槛只须沿该列趋零。

在 $\omega$ 的一次真实时间标记处，将后半段从 $Y$ 改为 $Z$。按[狄利克雷切开](trace.md#在一次停留中途换色)，$X$ 轴连同其路径、绝对值及开边不动，$Y$ 的振幅与开边只减。于是原来 $D_R=1$ 时，切开以后含 $a$ 端及标记的 $Y$ 块与原来的 $c$ 仍满足同一上界。以非负连续有界路径读数 $H(\gamma)$ 和光滑紧支非负窗 $w$ 计一次标记，$L_\omega$ 为定标路径时间占用。可得
$$
 \begin{aligned}
    \int D_R H(\gamma)L_\omega(w)\,d\Pi_R
       &\le \int H(\gamma)\,U_R Z_R(b) T_{YZ,R}(w)\,d\mu_{fg,R},\\
    U_R&=\sum_d \tau_d\,d(a)\,
                           \mathbf1_{\{L^{XY}_{cd,R}(v)\le\epsilon_R\}},
       \qquad
    T_{YZ,R}(w)=\frac1{m_R}\sum_i w(i/R)Y_i Z_i .
 \end{aligned}                                                       \tag{2}
$$
右边只先用 $X$ 取 $\gamma$ 和 $c$，记作单桥律 $\mu_{fg,R}$。在该律上补作 $Y$ 开边，$\tau_d$ 为块的独立等概符号。确实 $U_R$ 乘 $Y_i$ 的符号平均只留含 $i$ 的这一块，指示就给所需限制。$Z$ 的两枚端点是 $i,b$。按[逐块条件抽取](marked.md#冻结的整块也可以附上路径标记)，在其它两色带腿时 $X$ 仍可在 $c$ 内按原方法条件抽取 $\gamma$，这就验证了 (2)。

在单桥律中，$U_R$ 有全部固定阶矩的一致界。按符号展开取偶次矩时可去掉块限制，再按原图的选块权及磁高矩估计。沿进一步子列保留 $U_R\to U$，同时保留 $Y,Z$ 真实磁场与第一根路径及 $c$。由[带路径的静态独立 (1)](marked.md#结论)，给定 $c,\gamma$ 后，$Y,Z$ 是独立的两根牛顿高斯场。单桥标记不读 $Y$ 的块符号或 $Z$ 的符号，因而 $T_{YZ,R}$ 仍有原来的[磁点分裂](../reconnect/sign.md#两轴的独立符号)。具体按原图误差乘上 $\sum_c c(f)c(g)$ 取期望，固定窗高矩与 Hölder 即可。

于是按单桥共同极限 $\mu_{fg}$，
$$
      \int D H(\gamma)L_\omega(w)\,d\Pi
           \le \alpha \int H(\gamma) U Z(b)\,Y(wZ)\,d\mu_{fg}.
                                                                    \tag{3}
$$
这里 $Y(wZ)$ 表两色平滑乘积积分的二阶极限。给定 $Z$ 时 $wZ$ 几乎处处是合法磁窗，因为其磁能量平方均值为 $\iint w(x)w(y)G(x-y)^2\,dx\,dy$。取极限所需的时间矩由[路径给定后的占用](../saturation/zero.md#宽纪录)得到。

## 同一份真实交量给出一族正交约束

对于 $h\in C_c^\infty(O)$，$hc$ 有限牛顿能量，故可在独立的 $Y$ 上读 $Y(hc)$。有
$$
              \boxed{\quad
                  \mathbb E[U\,Y(hc)\mid c,\gamma,Z]=0 .
                   \quad}                                         \tag{4}
$$
给定的 $Z$ 是整份真实磁高斯场。关键是取 $U_R$ 时使用的 $L^{XY}_{cd,R}$ 和以下测试中的真交量为同一张开边表上的同一组系数。

在单桥律中有联合收敛
$$
             \sum_d\tau_d L^{XY}_{cd,R}(h)
                            \ \longrightarrow\ \alpha Y(hc).       \tag{5}
$$
确实用[异色交量平方和误差](../reconnect/sign.md#两轴的独立符号)替换，按 $\tau$ 平均平方并对 $c$ 取磁端权。换律权有固定高矩，误差平方和也可由更高次矩控制，因为两种交量的平方和都是相应带号量的条件二次矩。格距极限后平滑带号乘积有 $G^2$ 的积分界，固定阶高矩一致。故可先截断换律权再去掉截断。替换后只剩
$$
                 \alpha\int h(x)c(\eta_{s,x})Y_R(\eta_{s,x})\,dx .
$$
固定 $s$ 时按路径连同磁块的联合极限，再送 $s\downarrow0$。给定 $c$ 后，对应的窗在磁能量中趋于 $h c$。具体可先把 $h$ 移到 $c$ 的积分里，误差受 $O(s)$ 乘紧限制的 $c$ 在能量中的范数控制；再对有限能量测度作两次卷积即可。按给定 $c$ 的高斯二阶收敛即得依概率收敛，原来的统一高矩再给所需矩比较。这证明了 (5)。

用任意有界连续的 $(c,\gamma,Z)$ 测试，先在格点将 $U_R$ 乘 (5) 左边作块符号平均。因 $|h|\le C_h v$，对 $d(a)>\delta$ 的项，绝对值合计至多为
$$
                         C_h\epsilon_R\delta^{-1}\sum_d d(a)^2.
$$
其余项用
$$
       \Big(\sum_{d(a)\le\delta}d(a)^2\Big)^{1/2}
                  \Big(\sum_d |L^{XY}_{cd,R}(h)|^2\Big)^{1/2}
$$
控制。前一因子由[小磁块平方和](../positive/tiny.md#局部小块的质量)在先送格距再送 $\delta$ 时趋零，后一因子有共同二阶界，两项都允许另乘选块权并用高矩去尾。格点测试只用 $Z$ 磁窗、$c,\gamma$ 即不读 $Y$ 的符号。于是按 (5) 得到 (4)。

## 避开第一条路径的二阶代价

取 $\chi\ge0$ 光滑紧支于 $O$，用[路径约束下的对角界](obstacle.md#结论)中的 $w_l=\chi(\eta_l*L_\gamma)$。在 (3) 可用这类依赖 $\gamma$ 的 $w_l$ 或其有限凸组合代替 $H(\gamma)w$。确实固定这些平滑度，对 $\gamma$ 占用限制在稍大紧区并先截去大质量，再在平移中心作非负分割求和。右边在窗的上确界范数下取极限即可，因给定 $\gamma$ 后的 $Y,Z$ 乘积二阶矩有上述固定紧区的 $G^2$ 积分界。高矩和紧区时间矩允许撤去截断。

给定 $c,\gamma,Z$，从 $Y(w Z)$ 减去它在 $\{Y(hc):h\in C_c^\infty(O)\}$ 闭线性张成空间上的投影，记残差 $J$。该操作不改变 (3) 右边的积分，由 (4) 及条件 Cauchy 可知。具体可先在可数稠密测试的前有限项作投影，系数只读 $c,\gamma,Z$，再按条件二阶极限放开。注意 $U$ 本身可以依赖 $Y$。由[零值约束](obstacle.md#零值约束传至整条路径)，
$$
       \mathbb E[J^2\mid c,\gamma]
             =\iint w(x)w(y)G(x-y)G^{c,O}(x,y)\,dx\,dy .
$$
确实给定 $Z$ 后先读独立的 $Y$，剩余核为 $G^{c,O}$。再对 $Z$ 平均给出显式 $G$。该计算可先平滑 $Z$，使用 $0\le G^{c,O}\le G$ 和 $G^2$ 的局部可积性取限。于是由 Cauchy，
$$
      \int D L_\omega(w)\,d\Pi
          \le \alpha\|U Z(b)\|_2
             \left(\int d\mu_{fg}\iint w(x)w(y)
                        G(x-y)G^{c,O}(x,y)\,dx\,dy\right)^{1/2}.
$$
前因子与 $w$ 无关。按[粗细交叉项](obstacle.md#粗细交叉项)取 $l_j\downarrow0$ 及 $\bar w_n=n^{-1}\sum_{j=1}^n w_{l_j}$，得
$$
                      \int D L_\omega(\bar w_n)\,d\Pi
                                      =O(n^{-1/2}).                 \tag{6}
$$

## 从平均的平滑时间回到实际相交

取紧盒 $K\subset O$，并令 $\chi$ 在 $K$ 的邻域等于一。令 $E_K$ 为两条极限路径在 $K$ 中相交的事件。对每个固定 $\lambda>0$，
$$
        \int D\mathbf1_{E_K}\,d\Pi
            \le \lambda\int D L_\omega(\bar w_n)\,d\Pi
               +\int\mathbf1_{E_K}e^{-\lambda L_\omega(\bar w_n)}
                                      \,d\mathcal B_{fg}\,d\mathcal B_{ab}.
$$
第二项按指数的凸性至多是将 $\bar w_n$ 换成 $w_{l_j}$ 后的算术平均。在[固定轨迹的杀死论证](collision.md#穿过一条固定的典型布朗轨迹必受大势杀死)中，用 $\chi(\eta_l*L_\gamma)$ 作势，命中目标改为 $K\cap\operatorname{range}(\gamma)$ 即可。确实平滑势仍有该证明的统一小球上界，弱极限为 $\chi L_\gamma$。极限剩余势为零的结论先在 $\chi L_\gamma$ 几乎处处成立，到目标内每一点仍可用全部落在 $\chi=1$ 区域的小时间段作平均，故在目标上一致降到零。

由此，第二项的 $n$ 上极限随 $\lambda\to\infty$ 变成零，第一项对每个固定 $\lambda$ 由 (6) 消失。得到 $D=1$ 时几乎处处不发生 $E_K$。取可数个测试 $v$ 及紧盒 $K$，可在任何不碰 $\operatorname{supp}L^{XY}_{cd}$ 的相交点附近选一枚 $v$，使 $L^{XY}_{cd}(v)=0$，且该点属于某个 $K\subset\{v>0\}$。这就证明 (1)。
