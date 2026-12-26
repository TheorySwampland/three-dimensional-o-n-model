# 按实际一次矩选切面与相邻层的角响应

**研究推导，待复核。** 三维各向同性最近邻单位球面，取 $0<h\le1$ 的齐次场 $hX$，记 $T_h(x)=\langle Y_0Y_x\rangle_h$ 为一根横轴的二点，$\chi=M/h$。定义
$$
   J(h)=\frac{h^2}{2}\sum_x |x_1| T_h(x),\qquad
   \rho(h)=\frac{h^2}{2}\sum_x x_1^2 T_h(x).
$$
$J$ 计算一对横向端点之间隔着多少层。下文先取体极限再看场强，常数可依赖固定有限分量数及正紧逆温区间。

## 结论

对于 $N\ge3$，
$$
  \boxed{\qquad
        \rho(h)\lesssim J(h)^{3/2}/h,\qquad
        \beta\in\mathcal D_N\quad\Longrightarrow\quad
                           J(h)\gtrsim h .
           \qquad}                                                \tag{1}
$$
第二条由第一条和[正场刚度的平方根下界](../response/scale.md#同号平方根和不能小)得到。对 $N=2$，第二条也成立，证明另给。以下对一切 $N\ge2$，若 $\beta\in\mathcal D_N$，则
$$
       \boxed{\qquad
            \frac{J(h)}{P_\beta(h)}
                    \gtrsim \max\{M^{-1},\sqrt\chi\}
                    \gtrsim P_\beta(h)^{-1/4}.
             \qquad}                                              \tag{2}
$$
另外在所有温度 $J(h)\le\sqrt{hM\rho(h)/2}$，由 Cauchy。一次矩与二次矩之间尚未证明一般温度下的反向同阶关系。

## 在第一矩给出的宽度内收缩

记 $r=|x|_\infty$，
$$
       D=\left(\sum_x |x|_\infty T_h(x)\right)^{1/2}
                     \asymp \sqrt{J(h)}/h .
$$
比较来自三维格轴对称。$T_h(e_1)$ 有一致正下界，给定各点 $Y$ 的绝对值及其它分量后，用条件符号 Ising 的最近邻下界，再保留两端绝对值都大于 $1/2$ 的事件即可。因此 $D$ 离零。取 $l=\lceil C_0 D\rceil$。在半径 $l/2$ 到 $l-1$ 的壳中，有一层满足
$$
      C_*\sum_{i\in U,j\notin U,i\sim j}T_h(i)
                      \le C D^2/l^2\le1/2 ,
$$
其中 $U$ 是到该层为止的立方体，$C_*$ 取自[同一正场下的切面式 (3)](../disorder/overlap.md#正场尺度)。确实这段壳上 $T_h$ 总和至多 $2D^2/l$，每点出边至多六条，平均选一层即可。宽度 $l$ 与[用步数控制距离](../disorder/span.md#先用一次矩)的不同处是未用总步数上界代替实际位移。

对 $k\ge1$，以 $F_k=\sum_{r>kl} T_h(x)$ 记尾量。由一次矩 $F_1\le D^2/l$。对 $F_{k+1}$ 在原点用已选的切面，出边末端距原点至多 $l$，故 $F_{k+1}\le F_k/2$。于是
$$
          \sum_x |x|_\infty^2 T_h(x)
               \le l D^2+ l^2\sum_{k\ge1}(k+1)^2 F_k
               \lesssim D^3 .
$$
乘以 $h^2$ 即 (1) 的第一项。实际上把二次幂换成任意固定 $p\ge1$ 时，上界为 $C_p D^{p+1}$。该切面输入要求两根空轴，这一步不用于 XY。

## 横向质量所在的最小半径

由[最大相关估计](../../../ising-to-o-n/work/continuity/density-energy.md#四三次量级的下界出现频率)，$T_h(x)\lesssim (1+|x|_\infty)^{-1}$ 对小正场一致。故 $\chi$ 充分大时，半径 $c\sqrt\chi$ 内的质量至多 $\chi/2$，其中 $c>0$ 充分小。其余情形用最近邻的正下界。于是
$$
         J(h)\gtrsim h^2\chi^{3/2}=h M\sqrt\chi .
$$
对于 $N=2$ 的发散点，[自由磁化率的弱场下界 (2)](../../../ising-to-o-n/work/lee/transverse.md#结果)给 $M\gtrsim h^{1/3}$，故也有 $J(h)\gtrsim h$。这里使用[两分量阈值识别](../../input/README.md)及自由二点的温度单调性。用 $P\le hM\le2P$ 及 $\sqrt\chi=M/\sqrt{hM}$，得 (2)。

## 穿过一次还是多次

在两个相邻时间层之间的所有竖边上，同时将一端在 $XY$ 平面转动角 $s$。其负对数配分的零点二阶导按横截面积归一，在无限柱和大横截面的极限恰是 $J(h)$。具体地，先固定偶周期横截面，时间方向两端取自由边界，将转角移至切面右侧的全部场腿。由[相位二阶型](phase.md#结论)，二阶导数等于
$$
                h^2\sum_{i_1\le0<j_1}T_h(i,j).
$$
先把切面两边时间长度送到无穷，再送横向两个周期到无穷，按一条给定位移 $x$ 有 $(x_1)_+$ 种时间原点，除以横截面积即得结论。固定正场的[统一指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)用于上述取极限，局部极限取相同的正场态。等价地可在大周期图把两处相反切面相隔半周期，取两切面曲率之和；场腿公式按最短周期位移计数给同一极限。

在场腿之间的实自旋配对图中，$J$ 计每条开路的首末点所隔的时间层数。记
$$
       a_1(h)=\langle X_0 X_{e_1}-Y_0Y_{e_1}\rangle_h ,
          \qquad T_0(e_1)=\pi_\beta(s_0\cdot s_{e_1})/N.
$$
则有
$$
        0\le J(h)\le \beta a_1(h),\qquad
        \beta d=J(h)+[\beta a_1(h)-J(h)]
                              -N\beta[T_0(e_1)-T_h(e_1)].          \tag{3}
$$
事实上[开迹的真实步数](../disorder/duration.md#确定一次矩)按每个顶点给出的竖向步数为 $\beta a_1$。也可在环面先对所有有向端点对取 $h^2 T_h(i,j)/2$ 的开路权，一半用来去掉重复方向。每条路的时间方向步数至少为端点最短时间距离。直接在竖边删下一个有标号的副本，所得两枚腿必须各连场，正好给 $\beta a_1$。取体极限得到第一式，后式由分量求和。如此 $J$ 与第一项余量都非负。最后的横向最近邻差没有由 (1) 控制。

## 对数平均

在 $P_\beta(h)=t$ 的线上，任取 $0<\gamma<3/8$ 和 $k>0$。对所有发散点，
$$
     \boxed{\qquad
          \int_u^{u^\gamma} t^{1-2k/3}\,
                  \frac{J(h)^k}{hM}\,\frac{dt}{t}
                         \gtrsim_{k,\gamma}\log(1/u).
             \qquad}                                              \tag{4}
$$
确实 $0\le T_h-H_h\le\min(M^2,2T_h)$，$H_h$ 为纵向协方差。对 $\delta=1-hM'/M$ 按半径 $r\ge1$ 切分，
$$
      \delta=\frac1\chi\sum_x(T_h-H_h)
                 \lesssim r^3 hM +\frac{J}{r hM}.
$$
在[对数平均的场段](stiffness.md#单点与对数平均)有固定正比例的场满足 $\delta\ge c_\gamma$。此处取 $r$ 为充分小固定数乘 $(hM)^{-1/3}$，得 $J\gtrsim_\gamma t^{2/3}$，即 (4)。

因此[等增压的有符号恒等式 (3)](stiffness.md#短键比较所需的幂)也可用 $J^k$ 代替 $\rho^k$，其中条件 $k<3$ 改为 $k<3/2$。例如在一段 $m=0$ 的发散区间，若有 $d+C(\beta)hM\ge w(\beta)J^k$，其中 $0<k<3/2$，$C,w\ge0$ 可积且 $\int w>0$，就会与 (4) 矛盾。尚缺 (3) 末项的反向估计，不能把竖向位移的正下界直接当作短键增量。
