# 多边形的方向周长与圆盘精确斜率

假设[热迹界](thermal.md)和该页的自由内区前提。采用[全方向条带率](angle.md)的平移平均熵 $\mathscr S$、每单位欧氏长的条带率 $\sigma_v(w)$ 及宽度极限 $\sigma_v$。对固定平面多边形 $P$，若边 $e$ 的单位切向为 $v_e$，定义
$$
 \mathcal L(P)=\tfrac12\sum_e |e|\,\sigma_{v_e}.
$$

**结论。** 对任意固定凸多边形有
$$
 \lim_{r\to\infty} \frac{\mathscr S(rP)}r=\mathcal L(P). \tag{1}
$$
对圆盘 $D_r$ 和方向平均值 $\bar\sigma=(2\pi)^{-1}\int_0^{2\pi}\sigma_{e^{i\theta}}\,d\theta$，有
$$
 \boxed{\quad\lim_{r\to\infty}\frac{\mathscr S(D_r)}r=\pi\bar\sigma.\quad} \tag{2}
$$
这是 Ising II [圆盘斜率与长条](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/SweepUpper.lean)所需的主项。证明只用[固定比例的对数外围上界](cross.md)。另外，对每个固定 $w>0$，
$$
 \lim_{r\to\infty}\frac{\mathscr S(D_{r+w}\setminus D_r)}{2\pi r}
 =\bar\sigma(w),\quad
 \lim_{r\to\infty}\frac{E(D_r,D_{r+w})}{2\pi r}
 =\bar\sigma-\bar\sigma(w)
 \le \frac{C(1+\log w)^2}{w}\qquad(w\ge2). \tag{3}
$$
这里 $E$ 也取共同平移平均。第二个极限先固定宽度再令半径趋于无穷，尚未给出两者同时增长的一致界。

## 边界上一排小矩形

下面对固定的多边形区域 $P$ 不要求凸性，允许有限个角点和边界分支。取固定 $w>0$、$0<\epsilon<1$。沿 $rP$ 的每条边依次放入长 $L=\sqrt r$、相邻间隔 $\epsilon L$ 的线段，在端点留出 $O_P(L)$。每段的两侧分别向内、外取宽 $w$ 的矩形 $U_i,V_i$。端点余量取足够大，使不同边上的矩形也彼此远离。除去端点后有限条非相邻边间有正的相对距离，相交的邻边则用固定夹角即可。

这些小矩形的**内侧一组**有
$$
 \sum_i S(U_i)-S(\bigcup_i U_i)\le O_{P,\epsilon,w}((r/L)\log L). \tag{4}
$$
外侧同样。对此先固定格点平移。按任意次序将总相关熵展开为每个矩形对之前所有矩形的互信息之和。对每个小矩形，取边长 $L\max(|v_1|,|v_2|)+O(w+1)$ 的轴向包围正方形。沿长边投影较大的坐标看，同一边上其他矩形都在该正方形按固定比例略微放大后的外部，比例可只依赖 $\epsilon$。不同边上的矩形有上述端点余量。故[十字形的正方形比较](cross.md)逐个适用，得到 (4)。该论证保持平移参数共同，适用于实长度的取整。

由纯化和互信息的数据处理，
$$
 2S(rP)\ge I(\bigcup_i U_i:\bigcup_i V_i)
 \ge \sum_i I(U_i:V_i)-O_{P,\epsilon,w}((r/L)\log L).
$$
这里 $S(rP)$ 先指同一平移下的有限格点熵。第二个不等式在联合熵上用次可加性，在两侧分别用 (4)。对平移平均，每个矩形对的互信息为
$$
 L[2\sigma_{v_e}(w)-\sigma_{v_e}(2w)]+o(L).
$$
因每条边上所取段数为 $r|e|/((1+\epsilon)L)+O_P(1)$，先令 $r\to\infty$，再令 $\epsilon\downarrow0$ 和 $w\to\infty$，得到
$$
 \liminf_{r\to\infty}\mathscr S(rP)/r\ge\mathcal L(P). \tag{5}
$$

## 从剪切矩形到凸多边形

对[剪切矩形](angle.md)及其坐标置换、反射，(1) 已由该页式 (2) 得到，因为两条斜边每条长 $b\sqrt{1+t^2}$，两条横边每条长 $a$。对任意固定凸多边形，可沿各支撑边的支撑直线分别取一张很大的剪切矩形。边的单位切向经坐标置换反射总可写成 $(t,1)/\sqrt{1+t^2}$，$|t|\le1$。每张矩形有一边沿所取支撑线，另三边足够远而不切到原多边形。它们的交恰为原多边形，取开闭边的差别在平移平均中无影响。可小幅改变各张矩形的远边，避免相邻步骤出现重合的反向边。

若 $P,Q$ 已满足 (1)，且共有内部点，则由次模性和 (5)
$$
 \limsup_{r\to\infty}\mathscr S(r(P\cap Q))/r
 \le \mathcal L(P)+\mathcal L(Q)-\mathcal L(P\cup Q)
 =\mathcal L(P\cap Q).
$$
最后一式只需把各条边按交点分段计数。相交后的并集可有凹角，故下界 (5) 在这里确有需要。结合 (5) 对交集的应用，有限归纳得到 (1)。

## 圆周薄带及圆盘下界

固定 $w$，在半径 $r$ 的圆周上如前取弧段，改用 $L=r^{1/3}$，间隔 $\epsilon L$。每段先取其内侧宽 $w$ 和外侧宽 $w$ 的扇形薄带。与同长、同宽、沿中点切向的小矩形相比，对称差面积至多 $C_w(L^3/r+L^2/r+1)$。这是因为弧相对切线的最大偏移至多 $C L^2/r$，两端短边旋转角为 $O(L/r)$。全周误差合计为 $o(r)$。对各段的轴向正方形分隔仍成立，近邻按切向投影，中心间弧距大于 $10L$ 的两段直接用弦长估计。最后一段若有余长就留空。

进行上述取段时，先将初始角作一次均匀平均，使每个矩形方向均匀。这样只需对有限长度条带率用支配收敛，固定 $w$ 时有单点熵乘以宽度的上界。由 (4) 及次可加性，外侧薄带并的熵除以 $2\pi r$ 趋于 $\bar\sigma(w)/(1+\epsilon)$。补回遗漏的薄带至多产生 $O_w(\epsilon r+L)$ 的平移平均熵差，故令 $\epsilon\downarrow0$ 得 (3) 的第一式。与内侧合并使用相同的边界比较也得
$$
 \liminf_{r\to\infty}\mathscr S(D_r)/r\ge \pi\bar\sigma.
$$

## 旋转平均与层集

还需上界。先证明 $\mathscr S(D_r)$ 随 $r$ 不减。对固定平移按距圆心次序逐点相加，除零测平移外没有并列。对所有平移积分，再把格点求和换成平面积分，得到
$$
 \mathscr S(D_R)-\mathscr S(D_r)=
 \int_r^R u\int_0^{2\pi}
 \big[S(B_{u,v}\cup\{0\})-S(B_{u,v})\big]d\theta\,du,
$$
其中 $v=e^{i\theta}$，$B_{u,v}=(D_u-u v)\cap\mathbb Z^2$ 是与原点相切的开圆盘格点集。$B_{u,v}$ 随 $u$ 增大，故中括号由强次可加性不增。方向积分若有一次为负，以后一直不大于同一负数，与圆盘熵非负矛盾。于是所求单调性成立。

令 $P_m$ 为内切圆半径一的正 $m$ 边形。对固定 $r$，均匀选取 $N$ 个转角得到 $P_1',\ldots,P_N'$，它们都是 $rP_m$ 的旋转像。对次模函数有
$$
 \frac1N\sum_j \mathscr S(P_j')
 \ \ge\ \int_0^1
 \mathscr S\left(\left\{x:\frac1N\sum_j\mathbf1_{P_j'}(x)\ge t\right\}\right)dt . \tag{6}
$$
确实，把比较排序中的一对集合同时换成并、交，每一点处的两个指示数即完成一次降序排列，熵和不增。用任一固定的比较排序程序，最后的各集合正是逐层的重数集，给出 (6)。

让 $N\to\infty$。平均的指示函数在 $L^1$ 中收敛到角向平均，因旋转像在对称差距离下连续。两个指示函数平均值相差的 $L^1$ 范数正是其各层集对称差面积的积分，故 (6) 右侧也收敛。因正多边形相对中心星形，角向平均是径向非增函数，每个正的非空层集都是圆盘且含 $D_r$，边界零测不影响熵。由圆盘单调性推得
$$
 \mathscr S(D_r)\le \int_0^{2\pi}\mathscr S(r e^{i\theta}P_m)\,\frac{d\theta}{2\pi}.
$$
对每个固定 $m$，右边除以 $r$ 可用支配收敛。一个统一上界由上述有限个剪切矩形覆盖的交集表达式和熵非负给出，转动时每张剪切矩形都可取边长 $O_m(1)$，用其面积律。由 (1) 取极限得
$$
 \limsup_{r\to\infty}\mathscr S(D_r)/r\le m\tan(\pi/m)\bar\sigma .
$$
最后令 $m\to\infty$ 即得 (2)。将两个圆盘和薄带的主项相减，结合[条带率差](angle.md)，得到 (3) 的其余断言。
