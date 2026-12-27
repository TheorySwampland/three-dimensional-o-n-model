# 用带源配分的凸性拼回整个改键盒

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$，逆温在正紧集，齐次场 $0\le h\le1$。在偶周期体极限上对有限键集重权。用[热响应](energy.md)的点积 $G(x,y)$ 与 $a_d$，$d=1+|x-y|_\infty$。$x,y$ 可以在改键盒内或盒外。

## 结论

在边长 $T\ge1$ 的格立方体内取读数族 $Y_i$，每个格点所挂读数个数一致有界，允许支撑伸出盒固定步数。可选下列两种族及相应尺度 $L_s$。

* 真键能 $Y_i=E_e$。可以用 $L_s=s^{59/24}$。有[共同温度二阶商](../thresholdshell/contrast.md#实方向上的估计) $K_h(\beta)<\infty$ 时也可以用 $L_s=\sqrt{K_h(\beta)}\,s^{3/2}$。最后在 $T$ 处取两者之小。
* 任意混合的 $Y_i=D_e$、$U_j-U_k$、$U(z)-U(z+e_l)$，记号见[实表的次高斯费用](../thresholdshell/contrast.md)。用 $L_s=s^{3/2}$。

令 $W(t)=\sum_i t_i(Y_i-\langle Y_i\rangle)$，$Z(t)=\langle e^{W(t)}\rangle$，$G_t(x,y)=\langle(s_x\cdot s_y)e^{W(t)}\rangle/Z(t)$，$A=\sqrt{a_d a_{\min(d,T)}}$。有常数 $c,C>0$ 使在整个复多圆盘上
$$
 \boxed{\begin{aligned}
    \max_i|t_i|\le c/L_T\quad\Longrightarrow\quad
       &|Z(t)-1|\le\tfrac12,\qquad |G_t(x,y)|\le C A ,\\
       &|G_t(x,y)-G(x,y)|\le C A L_T\max_i|t_i|,\\
       &\sum_i |\partial_{t_i} G_t(x,y)|\le C A L_T .
 \end{aligned}}                                                     \tag{1}
$$
因此 $d\lesssim T$ 且 $G(x,y)\gtrsim a_d$ 时点对保留双边，只须按比较常数缩小 $c$。这里没有额外的 $\sqrt{\log(1/G)}$ 代价，盒中允许每条键独立取号。在零场，按内旋转可直接换成 $z_x\bar z_y$ 的期望。若 $d/T$ 无界而一端在盒内，本页只保留式中的 $A$。

## 一张表在同一个空带内

对任一实表 $v$，若支撑含至多 $C_0 s^3$ 个读数且 $\|v\|_\infty L_s\le1$，则
$$
                 \|\exp W(v)\|_2\le C .
                                                                    \tag{2}
$$
用[立方体上界 (3)](../pressure/gradient.md#有号键表)或[次高斯上界 (1)–(2)](../thresholdshell/contrast.md#实方向上的估计)。对第一种尺度这里 $s^3(s^{-59/24})^{72/59}=1$。对有重叠的方向差，读数到实际键的线性映射在每个 $\ell^p$ 上范数有界。记 $L_s=L_1s^\xi$，始终用同一选择，$\xi\ge3/2$。

把表分组。若挂点到两端的较小距离至少 $d$，一律归入远组，给该组记大小 $s=T$。其余挂点按较小距离加一分成二进档 $r<2d$，记 $s=\min(r,T)$。每档点数 $O(s^3)$。只有固定多个档可以有 $r\ge T$，因为距离函数在盒内振荡至多 $T$。每一档和远组还各细分为至多固定多组，使同一组有
$$
        |\langle(s_x\cdot s_y) H\rangle|
             \le C\sqrt{a_b a_d}\,\|H\|_2                            \tag{3}
$$
对只读该组支撑上自旋的任意 $H$ 成立，其中 $b=r$，远组取 $b=d$。

证明分组。对每个挂点 $w$，可以选坐标或面对角单位法线 $n$，使 $x-w,y-w$ 在 $n$ 上的投影绝对值分别至少为各自距离的固定比例。否则由紧性有两个单位向量的线性式之积在三个坐标方向及三个两两和方向全为零，矛盾。把选择的方向、两处投影的符号及哪一端较近均固定，就是细分。若 $b$ 充分大，整份支撑与近腿有 $c b$ 的投影空带，与远腿有 $c d$ 的投影空带。在远组两个空带都可取 $c d$。两腿同侧时，一次整面反射，另一边的磁四点平方界与[可分离时的磁腿](crossing.md#任意齐次场的预备)一样。两腿异侧时，将两磁腿各投到本侧空带内的整层，给定中间真实条带，两边条件独立。由[整层预测四范数](projection.md#格上估计)和 Hölder 得 (3)。有界小 $b$ 的档直接对远腿单独反射，若 $d$ 也有界则只用有界性。这里远组挂点再远也无需增添档数。

## 在对数键强中拼接

记每组为 $j$，其挂点表为 $t^{(j)}$，对应实际键的改动为 $u^{(j)}$，即 $W(t^{(j)})=\sum_e u^{(j)}_e E_e^\circ$。设 $u=\sum_j u^{(j)}$。取严格正数
$$
        \lambda_j\asymp s_j/T,\qquad \sum_j\lambda_j\le1/2 .
$$
可以统一选取，因为 $s_j<T$ 的档为二幂，每档固定多组。若 $T$ 比 $d$ 大得多，远组仍用固定正常数。

在有限周期的实际场图上，令 $P=s_x\cdot s_y$，定义
$$
 \mathcal F(w)=\left\langle P
          \exp\bigg(\sum_e\beta(e^{w_e}-1)E_e\bigg)\right\rangle .
$$
对实 $w$，在 $e^{w_e}$ 上的幂级数系数全非负。可将共同场接到鬼点再作零场展开。故 $\log\mathcal F$ 凸，且 $\mathcal F$ 逐坐标不减。固定有限表取体极限后仍然成立。对实表 $\|t\|_\infty\le c/L_T$，所有键仍为正。由 $\log(1+u_e/\beta)\le u_e/\beta$ 及凸性，
$$
 \begin{aligned}
 \langle P e^{W(t)}\rangle
   &\le G(x,y)^{1-\sum_j\lambda_j}
      \prod_j
      \left[e^{-\sum_e u^{(j)}_e\langle E_e\rangle/\lambda_j}
             \mathcal F\big(u^{(j)}/(\beta\lambda_j)\big)\right]^{\lambda_j}.
 \end{aligned}                                                      \tag{4}
$$
取 $c$ 小使 $\|t^{(j)}\|_\infty L_{s_j}/\lambda_j\le1$，用 $\xi\ge3/2$ 即可。方括号内是 (3) 的 $H=\exp W(t^{(j)}/\lambda_j)$ 另乘一项。该项只用该组支撑且逐表至多
$$
 \exp\left(C\sum_e |u^{(j)}_e/\lambda_j|^2\right)\le C
$$
因为 $\beta(e^w-1-w)=O(w^2)$。故由 (2)–(3) 方括号至多 $C\sqrt{a_{b_j}a_d}$。又 $G(x,y)\lesssim a_d\lesssim A$，由盒和不减及 $a_l$ 的固定倍数比较，
$$
        \sum_j\lambda_j\log_+(a_{b_j}/a_{\min(d,T)})
             \le C\sum_j(s_j/T)(1+\log(T/s_j))\le C .
$$
这就给出 $C A$。这里只用了初态的预测，上式没有要求改动后的图仍可反射。

## 任意复方向

复改动 $u$ 时，在分子上用相同的非负展开取模。由
$$
       |\beta+u_e|\le \beta\exp(\operatorname{Re}u_e/\beta+C|u_e|^2)
$$
可在 (4) 改用实部各组，剩余权重 $\lambda_0=1-\sum_j\lambda_j\ge1/2$ 分给 $w_e=C|u_e|^2/\lambda_0$。这组的 $\mathcal F(w)$ 至多是 $G(x,y)$ 的固定倍数，因为实际键强改动总和有界，在[指定配对的单边重数 (1)](../../../ising-to-o-n/work/non-gaussianity/reconnect/edgecount.md#结论)中把两枚外腿留在有鬼点的零场图，沿线积分对数导数即可。

对分母，(2) 的实指数矩同样控制 $\pm\operatorname{Re} W$ 和 $\pm\operatorname{Im} W$。在全盘先取较小固定半径用 Cauchy，中心值一，缩盘得到与一的差至多 $1/2$。分子除以分母后在复多圆盘有界。对任意复方向的单位上确界球再缩盘作 Cauchy，取相位使各个偏导数同向，就得到 (1) 中的梯度界，沿线积分给差的估计。所有固定高阶的多线性范数也同样有 $C_j A L_T^j$ 的界。
## 大常数与端点附近的系数

上述论证对未归一分子另有下列结果。取 $T\to\infty$，$d\asymp T$，读数及端点均在一只边长 $C T$ 的盒内。固定 $C_*>0$，任意复系数满足
$$
         |t_i|\le C_* L_T^{-1}
          \left(\frac{T}{1+\min(|w_i-x|_\infty,|w_i-y|_\infty)}
          \right)^{1/2}                                            \tag{5}
$$
时，$Z$ 与 $\langle(s_x\cdot s_y)e^{W(t)}\rangle/a_d$ 在绝对值上一致有界，常数允许依赖 $C_*,C$。这里 $w_i$ 是挂点。右边的幂可换成零。在 (4) 中仍取 $\lambda_j\asymp s_j/T$，各组的 $\|t^{(j)}\|_\infty L_{s_j}/\lambda_j$ 现在至多固定常数，因为 $\xi\ge3/2$。故指数余项仍只付常数，系数超过一时 (2) 的常数可依赖 $C_*$，且 $\sum |u_e|^2\lesssim_{C_*}1$。分母的上界可以直接按组用 Hölder。于是原证不变，没有在大盘上先要求分母非零。

特别，$W_j$ 若取幅度 $L_T^{-1}$ 的任意实表，且其中一份支在某一端的 $\delta T$ 邻域内，$T\ge1/\delta$，则
$$
      |\langle(s_x\cdot s_y)\prod_{j=1}^k W_j\rangle|
                                  \lesssim_k a_d\sqrt\delta .        \tag{6}
$$
在 (5) 中把这份表的复参数半径放大到 $\delta^{-1/2}$，其余取一，用 Cauchy 即可。

## 用于分隔两组时的反射范数

设磁点零、一或两枚，位于同一个闭半空间，连同有限份 $W_j$ 的支撑均距一张整面至少 $cT$。若有两磁点，要求间距至少 $c T$。所有支撑均在边长 $C T$ 的同一盒内，反射面距该盒至多 $C T$。$W_j$ 各取幅度至多 $C_* L_T^{-1}$ 的表。则这组读数乘积在该面的反射二范数至多
$$
                     C_k\, a_T^{m/2},\qquad m=\text{磁点数}.        \tag{7}
$$
磁点可取任意指定实分量。在真实层上反射二范数就是半空间条件期望的二范数。证明时只需把每个 $W_j$ 换成 $e^{t_j W_j}$，$|t_j|\le1$，最后按向量值 Cauchy 取回多项式。反射平方中连同镜像总共有 $2m$ 枚磁点，每对相距 $\asymp T$，所有键的改动在上述线性族及其反射像内。若读数反射后改变挂点，固定步数的偏差不影响支撑条件。

对分量坐标取第一轴为场方向，普通复键取模后换成实键。用[任意实场的四点比较](crossing.md#任意齐次场的预备)，它对所换的任意非负实图都成立。该实图的实际点积至多 $C a_T$，因为分子由上述未归一估计及总和有界的二次修正控制，中心化实配分至少为一。实配分上界由 (2) 和总和有界的修正给出。$2m$ 腿遂至多付 $C a_T^m$。虚磁分量或任意转轴的磁点作常数项线性组合。这证明 (7)，同样可对带有一部分 $W_j$ 的任意子表使用。
