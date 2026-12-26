# 由层谱的扩散上界控制真实质量的场和温度增量

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$。采用[扩散上界](diffusion.md)的实际横向二点 $T$、$\chi$、轴向指数质量 $\tau>0$，置 $\lambda=\min(1,\tau)$、$B=\chi\lambda$。考虑两种参数 $v$。

* 逆温度固定，在正场取 $v=h$。
* 严格零场，在磁化率有限的开集取 $v=\beta$，这时 $T$ 为点积二点除以 $N$。

常数在正紧逆温区间及 $0\le h\le1$ 上取。

## 结论

这两类参数的各自开区间内，$\tau$ 局部 $2/3$-Hölder 连续。更具体地，设 $v,v'$ 间的闭段上 $\lambda$ 均在 $\lambda_0$ 的半倍至二倍，$B\le B_0$，$B_0\ge1$。则
$$
 \boxed{\qquad
    |\tau(v')-\tau(v)|\le C
           \left(\frac{B_0 |v'-v|}{\sqrt{\lambda_0}}\right)^{2/3}
                    \log^{1/3}(2+B_0).
       \qquad}                                                       \tag{1}
$$
固定 $v$ 时还有
$$
                   [\tau(v')-\tau(v)]_+=o_v(|v'-v|^{2/3}).
                                                                    \tag{2}
$$
若最慢层谱原子的大小在 $v$ 连续，则 (2) 也可用绝对值。这里没有将磁化率有限的区间延至端点，也未得到温度变化的符号。

## 场腿的三角形

先在有限周期图加非负同向场。写 $G_{ij}=\langle Y_iY_j\rangle$，$Y$ 为横轴。记 $W(ai\mid bj)$ 为四枚有标号横向腿按指定方式互连的归一配对权。对非负轴场加任意有号的 $t Y_f$，用[实场协方差与配对路 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，有
$$
          \operatorname{Cov}_t(Y_a,Y_b)^2
            +\operatorname{Cov}_t(X_a,Y_b)^2\le (G^\circ_{ab}(t))^2 .
$$
右侧记号指两腿直接相连的标记路比较量。零点第一项取等。由[有号横场的二次变分](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一次有号的横场检验)同一逐路消去，
$$
 \begin{aligned}
   R_{ab}(f)&:=G(a,f)G(b,f)-W(af\mid bf)\ge0,\\
   |\operatorname{Cov}(X_a,Y_bY_f)|^2&\le 2G_{ab}R_{ab}(f).
 \end{aligned}                                                       \tag{3}
$$
该消去只用场外保留 $Y$ 这一轴。确实 $G^\circ_{ab}(t)-\operatorname{Cov}_t(Y_a,Y_b)$ 的二次系数中，新增两腿相连的项在两侧抵消，新增两腿分开时有两种接法，余下的乘积来自两个均值。得到第一式，再展开平方得到第二式。故对各个 $N$ 均有
$$
   |\partial_{h_i}G_{uv}|\le \sqrt{2G_{uv}G_{ui}G_{vi}}.             \tag{4}
$$

## 零场的实际普通键

在严格零场取四枚外腿 $u,v,i,j$，允许标号位置重合。令
$$
   I=G_{uv}G_{ij},\qquad J=G_{ui}G_{vj},\qquad K=G_{uj}G_{vi},
$$
以及 $A=W(uv\mid ij)-I$，$B',C'$ 分别为另两种指定配对权减去对应的 $J,K$。由 (3) 第一式对 $f$ 极化，
$$
       |A+B'|\le2\sqrt{I J},\qquad
       |A+C'|\le2\sqrt{I K},\qquad
       |B'+C'|\le2\sqrt{J K}.
$$
例如第一式固定 $a=u,b=j$，让 $f$ 在 $v,i$ 上变化，两个对角至多分别为 $G_{uv}G_{jv},G_{ui}G_{ji}$。按零场各向同性配对，
$$
  |\operatorname{Cov}(Y_uY_v,s_i\cdot s_j)|
        =|NA+B'+C'|
        \le C_N\big(\sqrt{I J}+\sqrt{I K}+J+K\big).                 \tag{5}
$$
这一步使用零场，未将同一普通键式直接移到非零场。

## 按平面求和

以下取体极限，写 $f_l=\sum_y T(l,y)$，$y\in\mathbb Z^2$。两种参数上对足够大的 $l\ge8/\lambda$ 均有
$$
     |\partial_v \log f_l|\le C B l^{3/2}/\sqrt\lambda .             \tag{6}
$$
可先理解成局部绝对连续函数在几乎处处的导数估计。固定正场紧段上用[统一指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)，严格零场则用[可和区指数尾](../disorder/stable.md)，两者在参数附近及充分大的偶周期上一致。因而 (4)、(5) 的右边按相对位置绝对可和，在有限图先积分再送体极限即能使用。局部收敛取相应周期极限。$\chi$ 和各 $f_l$ 连续，$\lambda$ 在这些小段上离零。按[谱边原子](pole.md#结论)，$e^{\tau l}f_l$ 在 $c$ 与 $\chi$ 之间，故 $-l^{-1}\log f_l$ 局部一致逼近 $\tau$，这也给出 $\tau$ 的连续性。

定义
$$
   A_j=e^{\tau |j|/2}\sqrt{f_j},\qquad
   D_j=e^{\tau |j|/2}\sum_y\sqrt{T(j,y)}.
$$
在 $|j|\ge1/\lambda$，有 $A_j\le C\sqrt B$ 和
$D_j\le C\sqrt{B|j|/\lambda}$。后者由[横向矩 (2)](diffusion.md#结论)用四次权 $(1+\lambda |y|^2/|j|)^2$ 作 Cauchy 得到。在较小指标上有
$$
          \sum_{|j|<1/\lambda} A_j\le C\sqrt B/\lambda,\qquad
          \sum_{|j|<1/\lambda} D_j\le C\sqrt B/\lambda^2 .
$$
首式用 $\sum f_j=\chi$，次式用 $\sum_x e^{c\lambda|x|}T(x)\le C\chi$ 及 Cauchy。这里和下文 $B$ 随当前参数取值。

在 (4) 取 $u=0,v=(l,y)$，对所有 $y$ 及插入位置求和。固定插入点 $(j,w)$，对两枚含 $y$ 的平方根作 Cauchy，得到
$$
     C e^{-\tau l} A_l
                 \sum_j D_j A_{l-j}
                      e^{-\tau(|j|+|l-j|-l)/2}
           \le C e^{-\tau l} A_l B\, l^{3/2}/\sqrt\lambda .
$$
确实在两端的 $1/\lambda$ 宽带各用一次小指标和，大指标在 $0\le j\le l$ 直接求和，区间外按指数尾。本式除以 $f_l=e^{-\tau l}A_l^2$，由 $A_l\ge c$ 即得 (6) 的场版本。

在 (5) 对全部最近邻键求和，$G_{ij}\le1$，两平方根项同样估计，只把 $l-j$ 平移至多一步，常数一致。余下两项需估计
$$
        \sum_j f_j f_{l-j+\sigma}\le C e^{-\tau l}B^2 l,
                    \qquad |\sigma|\le1 .
$$
同样在短段用 $\chi$、长段用 $C B e^{-\tau |j|}$。由[红外界与二阶矩](../../../ising-to-o-n/work/continuity/density-energy.md#四三次量级的下界出现频率)，$\chi\lesssim1+\xi^2$，并由正层谱 $\xi\le1/\tau$，故 $B\lesssim1/\lambda$。所以 $B^2 l\lesssim B l^{3/2}/\sqrt\lambda$，得 (6) 的温度版本。

## 取层距

由 (6) 与[端点原子](pole.md)，在 (1) 的区间上对任意 $l\ge16/\lambda_0$ 都有
$$
        |\tau(v')-\tau(v)|
              \le C\left[\frac{\log(2+B_0)}l+
                   B_0 |v'-v|\sqrt{l/\lambda_0}\right].
$$
取 $l$ 为 $(\sqrt{\lambda_0}\log(2+B_0)/(B_0|v'-v|))^{2/3}$ 附近的整数即得 (1)。若所选层距小于 $16/\lambda_0$，则右侧目标已至少为 $\lambda_0$ 的固定正倍数，直接用 $\tau$ 一致有界及 $\tau\asymp\lambda$ 即可。

对固定点的 (2)，令 $l\to\infty$，$v'\to v$，允许两者任意耦合。函数 $e^{\tau(v') l}f_l(v')$ 随 $l$ 递减，故其上极限不超过 $\omega_v(\{\tau(v)\})$，先控制在任意固定层距再送该距离趋于无穷即可。因此
$$
          \tau(v')-\tau(v)
              \le o(1)/l+C_v|v'-v|\sqrt l.
$$
取 $l$ 为 $\eta |v'-v|^{-2/3}$ 附近的整数，送 $v'\to v$ 再送 $\eta\downarrow0$ 得 (2)。谱重连续时，因同一函数有自身原子作下界，极限在任意耦合下相等，故也可取绝对值。
