# 逐条开路扣去常量与全尺度盒和的对数增益

研究推导，待复核。三维最近邻单位球面铁磁，$N=3,4$。对齐次场 $hX$，取横向轴 $Y$，写
$$
       M=\langle X_o\rangle_h,\qquad T(x)=\langle Y_oY_x\rangle_h,
       \qquad \chi=M/h=\sum_x T(x).
$$
正场取周期极限。令 $\xi_2^2=\chi^{-1}\sum_x |x|_\infty^2T(x)$。若 $\beta\in\mathcal D_N$，则 $h\downarrow0$ 时
$$
        \boxed{\qquad \xi_2\le C\frac{\chi}{\sqrt{\log\chi}} .\qquad}  \tag{1}
$$
于是零场点积 $G$ 的盒和对**所有** $R\ge2$ 满足
$$
        \boxed{\qquad X_R=\sum_{|x|_\infty\le R}G(x)
                         \ge c R\sqrt{\log R} .\qquad}                \tag{2}
$$
这与[无界尺度列上的严格幂](stiff.md)各有侧重。无需假定不同尺度的增长规律相同，或原模型在温度方向单调。

思路是把两个转动平面的代价之差保留成每条开路上的线积分平方。对时间切出来的近处，只数在这段里实际发生的位移。路在短距离内的许多重访可以相消。另一个要点是时间截断在原点附近须严格为一，故先做两种不同的平滑窗，再用配对图内的 Cauchy。

## 两个转动的差

先在边长为 $L$ 的偶环面上。取第三根轴 $Z$，对有向正向格边 $e=ij$ 写
$$
      J_e^{AB}=\beta(A_iB_j-B_iA_j),\qquad
            B_e^{AB}=\beta\langle A_i A_j+B_i B_j\rangle_h
$$
以及
$$
      P_{AB}(b)=\sum_e B_e^{AB}|b_e|^2-
                \left\langle\left|\sum_e b_e J_e^{AB}\right|^2\right\rangle_h .
$$
给边表补上反向时取负号。将指数作实配对展开，普通边保留各自的副本，单点每个 $hX$ 保留一枚场腿，真空配分归一化所得图律记为 $\mathbb P$。除闭路外，有若干从一枚场腿到另一枚的开路 $\gamma$，暂任意定向。则
$$
    P_{XY}(b)-P_{ZY}(b)
           =\mathbb E\sum_{\gamma}\left|\int_\gamma b\right|^2,
      \qquad \int_\gamma b=\sum_{e\text{ 按次序走过}} b_e .          \tag{3}
$$
为证此先取实 $b$。沿每边在指定平面内转过角 $u b_e$，反向通行时角度亦变号。负二阶配分导数除以原配分恰为相应 $P$。不指定颜色先按球面矩配对，每条闭路原来的因子 $N$ 换成 $N-2+2\cos(u\int b)$，两种转动中相同。开路的两个终点轴均为 $X$，在 $XY$ 转动下多出 $\cos(u\int b)$，在 $ZY$ 下不变。一次导数均为零，故得 (3)。复表取实部与虚部相加即可。

还要用两次标记的上界。对一个顶点 $v$，令 $n_v(\gamma)$ 为该开路在 $v$ 的普通边端总数。则
$$
      \mathbb E\sum_\gamma n_v(\gamma)n_w(\gamma)
              \le C M^2 \sum_{|z|_1\le2} T(v-w+z).                 \tag{4}
$$
事实上若标记同一个副本，取下它后仅余两条通场的路，故相应权是 $\beta$ 乘两枚同号标记的矩，至多 $\beta M^2$。这时 $v,w$ 相邻或相同，$T(0)$ 有统一正下界，由一次局部 Gibbs 更新。若标记不同副本，按开路的次序和方向取下它们，留下两条通场路和中间连接路。标记消去副本阶乘，即使两副本在同一条物理边上也如此。指定三段的四枚新端点 $i,j,k,l$ 后，所得配对权除以真空配分正是
$$
                \langle (X_i X_k-Z_i Z_k)Y_jY_l\rangle_h
                           \le M^2 T(j-l).
$$
见[正场的两类路径 (3)](stiff.md#正场下的两类路径)。这里 $j,l$ 是中间一段的两端，分别离 $v,w$ 至多一步。邻边及定向只有有界种选择，故得 (4)。本证明的分量数限制主要在这一步。每点场腿的期望数则为 $hM$，由对该点的场微分得到。

## 只对一根时间轴开窗

取第一格轴 $e_1$ 为转角方向，第三格轴为时间，$k=2\pi/L$。令
$$
   b_{x,x+e_1}=e^{\mathrm i kx_1},\qquad b_e=0
             \quad\text{在其余正向边上}.
$$
对 $AB=XY,ZY$ 写 $C_{AB}(x)=\langle J_{0,e_1}^{AB}J_{x,x+e_1}^{AB}\rangle_h$。
由[单个频率 (5)](stiff.md#单个频率)，有
$$
      \frac{P_{XY}(b)-P_{ZY}(b)}{L^3}
          =\frac{h^2}{2-2\cos k}\sum_x (1-\cos(kx_1))T(x)
          \ge c h^2\sum_x |x_1|^2 T(x).
$$
取 $2\le n\le L/40$。令 $a$ 为时间上非负帽函数 $(1-|s|/n)_+$，$c$ 在 $|s|\le2n$ 取一，在 $|s|\ge3n$ 取零，中间线性。绝对值用周期距离。置
$$
    W(s)=\frac{\sum_r a(r)c(r+s)}{\sum_r a(r)} .
$$
则 $W$ 偶，$0\le W\le1$，$W(s)=1$ 当 $|s|\le n$。按时差求和有
$$
          \sum_x(1-W(x_3))C_{XY}(x)\cos(kx_1)\ge0 .
$$
这只需取第三轴为时间时每对层的同一读数相关非负，同[切向反射 (7)](stiff.md#两根切向坐标的截断)，不要求 $W$ 有非负 Fourier 系数。另一方面 $|C_{ZY}(x)|\le C\sum_{|z|_1\le2}T(x+z)^2$，见同文 (4)。因此远处至多付 $C\sum_{|x|_\infty>n}T(x)^2$，这里实际平移只沿第一轴。

近处保留 $B^{XY}-B^{ZY}$ 和带 $W$ 的两种角流差。由平移不变与 (3) 的极化，它恰为
$$
   \frac{1}{L^2\sum_r a(r)}
       \operatorname{Re}\mathbb E\sum_\gamma
             \left(\int_\gamma a b\right)
                        \overline{\left(\int_\gamma c b\right)}.
$$
乘法按边所在时间层读取。以两个平方之和的一半为上界。下节同时估计两份。

## 每条路单独扣去常量

$w$ 取 $a,c$ 中任一个。对某条开路令 $V(\gamma)$ 为其普通边端中位于 $|x_3|\le5n$ 的点列，保留重数。以 $B(\gamma)$ 计其两枚场腿中落在同一时间窗的数目。则
$$
       \left|\int_\gamma w b\right|^2
        \le C n^2 B(\gamma)
          +C \sum_{v,u\in V(\gamma)}
                        \min(1,|v-u|_\infty/n)^2 .                 \tag{5}
$$
空点列时左边为零。否则固定其中任一点 $u$。记
$$
    F(x)=\frac{e^{\mathrm i k x_1}}{e^{\mathrm i k}-1},
    \qquad b_{xy}=F(y)-F(x).
$$
取 $\rho$ 在距 $u$ 至多 $n/2$ 时等于一，距 $u$ 至少 $n$ 时等于零，中间线性。对最大模距离作周期解释。减去势
$$
       \widetilde F(x)=\rho(x) w(x_3)(F(x)-F(u))
$$
的逐边差。势有绝对值上界 $Cn$，且在 $|x_3|>4n$ 为零，故在线积分中只花 $C n B(\gamma)$。余项中每一步至多花
$C\min(1,|v-u|_\infty/n)$，按这一步的端点 $v$ 收费。的确横向步因 $w$ 不变，在 $\rho=1$ 的内部严格相消；竖直步换层时，用 $|F(v)-F(u)|\le3|v-u|_\infty$，且 $w,\rho$ 的 Lipschitz 常数至多 $C/n$。截断过渡处可以按较远的端点收费。所有非零项都落在所选点列。于是平方后对点列作 Cauchy，第二项暂为
$$
        C |V(\gamma)|\sum_{v\in V(\gamma)}
                   \min(1,|v-u|_\infty/n)^2 .
$$
对 $u$ 在同一点列中平均即得 (5)。

按 (4) 及每点场腿均数对 (5) 求和。时间窗各点的总数至多 $C n L^2$，平移至零后两点时差至多 $10n$。用 $hM=M^2/\chi$，将距离的有限移动吸收到 $1+|x|_\infty$，得到
$$
 \begin{aligned}
     \frac1{\chi^2}\sum_x |x_1|^2 T(x)
      \le C\bigg[
         &n^2/\chi+
         \sum_{|x_3|\le 12n}
                   \min\big(1,(1+|x|_\infty)/n\big)^2 T(x)\\
         &+ M^{-2}\sum_{|x|_\infty>n}T(x)^2\bigg].                  \tag{6}
 \end{aligned}
$$
固定 $h,n$ 后送偶环面至全格。[正场二阶矩 (9)](stiff.md#正场二阶距离矩)的有限体积论证已给出一致紧性，故右边直接过极限，左边用 Fatou。再由立方对称，可将 $|x_1|^2$ 换为 $|x|_\infty^2$ 并相应增大常数。

## 各窗口的总和

写 $\tau(r)=T(r e_1)$。由反射正性有 $T(x)\le \tau(|x|_\infty)$ 且
$$
                         \sum_{j\ge0}2^{3j}\tau(2^j)\le C\chi .     \tag{7}
$$
为明确最后一步，在[轴向局部平均 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)的证明中只对距 $r e_1$ 至多 $\delta r/10$ 的内侧点平均，给出
$$
        r^3\tau(r)
         \le C\delta^{-3}\!\!\sum_{r/2\le |x|_\infty\le r}T(x)
                       +C\delta r^3\tau(\lfloor c r\rfloor).
$$
任意齐次场不影响该证明的坐标、面对角反射。对有限多项二进 $r$ 求和，后项取较小二进半径，以 $C'\delta$ 乘所求的部分和为上界，有限个小半径用 $\chi\ge T(0)$。固定 $\delta$ 充分小即得 (7)。

(6) 右边中间一项对所有二进 $n\ge2$ 的和至多为 $C\chi$。确实对 $D\le |x|_\infty<2D$ 这一壳，限定时间窗后至多有 $C D^2\min(n,D)$ 个点，故其贡献至多
$$
        C D^3\tau(D)\min(n/D,(D/n)^2).
$$
先对 $n$ 求和，再对二进 $D$ 用 (7)，另加原点即可。又由 (7) 得
$$
               \sum_{|x|_\infty>n}T(x)^2
                       \le C \chi^2 n^{-3}.
$$

现在 $\beta\in\mathcal D_N$，故 $\chi\to\infty$ 且 $M\ge c\chi^{-5/6}$，见[弱场幂次下界](average.md)。在 (6) 上取 $\chi^{19/20}\le n\le\chi^{49/50}$ 内所有二进数求和。第一项的和至多 $C\chi^{24/25}$，末项的和至多 $C\chi^{11/3-57/20}$。左边重复了至少 $c\log\chi$ 次，得
$$
                   \sum_x |x|_\infty^2 T(x)
                              \le C\chi^3/\log\chi ,
$$
即 (1)。

最后 $T\le G/N$，见[正场横向比较 (2)](stiff.md#正场下的两类路径)。任给充分大的 $R$，取 $h$ 使 $\chi(h)=2X_R$。这是可行的，因 $\chi(h)$ 在正半轴连续且在零点发散、大场趋零，而 $X_R\ge cR$。因此 $|x|_\infty>R$ 上至少有一半的横向质量，$\xi_2\ge R/\sqrt2$。代回 (1) 即得 (2)。

上述求和中，一般分量数的[再切一次 (3)](tube.md#四个同号端点)若代替 (4)，会多出半径 $D$ 的 $D^2\tau(D)$ 一类因子。没有对所有尺度使用这项为有界量的假设。
