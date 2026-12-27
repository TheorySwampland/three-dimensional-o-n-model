# 三分量的双侧涨落只余一份有号二次量

**研究推导，待复核。** 在[两份正态涨落](twins.md#结论)的条件中改取三分量。即三维零场最近邻单位球面、偶周期磁化率端点同温周期极限、W、$3/2<\rho<2$ 宽二荷纪录和合格图或完整盒。先取格距极限。仍按开路内标 $\chi(x)dL(x)$ 的未归一测度 $\mathbb E_\chi$ 读数，总质量 $m$，$n$ 个合格壳的最小半径至少 $e^{-C_*n}$。写
$$
        A_n=(\ell_--n)/\sqrt n,\qquad B_n=(\ell_+-n)/\sqrt n .
$$

## 结论

可在不动原联合律时增记一份实数 $Y_n$，使三者联合紧，且对任意固定 $a,b\in\mathbb R$，
$$
 \boxed{\quad
    \mathbb E_\chi \exp\!\left\{
       \mathrm i(aA_n+bB_n)-\frac{a^2+ab+b^2}{3}Y_n
                       \right\}
         = m\,\exp\!\left(-\frac{a^2+b^2}{2n}V_n\right)+o(1).
         \quad}                                                      \tag{1}
$$
$\exp(C(Y_n)_-)$ 对每个固定 $C$ 在 $n$ 充分大时一致可积。$V_n$ 是[参考方差](../forecast/variance.md#结论)。因此沿 $V_n/n\to v$ 的任一聚点 $(A,B,Y)$ 有 (1) 对应的精确等式。若 $Y_n\to0$ 依概率，则与四分量同样有两侧的独立正态极限。未证明这个条件。

## 锚加三枚同圈时间的统一上界

用[位移随机化](arcclock.md#先将势中心略作随机平移)，在刀位 $x$ 附近取独立均匀位移 $d$，$|d|\le e^{-C n}r_*/10$，中心为 $u=x+d$。仍以 $\mathbb E_\chi$ 包括这份平均。写
$$
        x_{\gamma i}=L_\gamma(w_i(\cdot-u)),\qquad
        x_\gamma=\sum_i x_{\gamma i}.
$$
有
$$
    \mathbb E_\chi\sum_\gamma x_{\gamma i}^3\le C,\qquad
    \mathbb E_\chi\sum_\gamma x_{\gamma i}x_{\gamma j}
                  \le C\,2^{-|i-j|}\qquad(i\ne j),                 \tag{2}
$$
按半径排序。常数与最小半径无关。各层可用稍大的固定剖面上盖，半径档的固定内外边带与相邻层仍有间隙，故先把中心改回 $x$ 证明即可。

为证第一项，令 $U_{ij}=E_{ij}+E_{ji}$ 为矩阵单位的对称组合。在 $x$ 放 $U_{12}$，在同一壳的三个时间点放 $U_{12},U_{23},U_{31}$，起终轴分别为一、二。所有路由系数非负。只有 $x$ 上开路而另外三枚在同一圈的系数为 $1/N$，因为上述三个不同矩阵按任一循环次序的乘积迹为一。所以上界只须计算[路由的参考式](../harmonic/detector.md#每种路由的正测度)。沿本壳尺度 $r$ 缩放，三层权各付 $C/U(r)$，四处标签一共恰有三条内边，距刀位的每条以 $C U(r)$ 支付。余边在缩放坐标 $z,w$ 上以
$$
                        C U(r)|z-w|^{-\sigma},
                            \qquad \rho<\sigma<2
$$
支付，因为半径合格。对于可能相遇的三个壳内标签，没有两点小圈，因任意两个所放矩阵的迹内积均为零。故只须在有界区域积分三角或几条链，前者由[三次迹界](../frame/ring.md#壳算子)，后者由行和。首行 $h$ 可先对整体平移积分，终窗的势有界。交替标签在同一圈上的所有次序均可保留，因[等高消失](height.md#非负标记表)。

第二项用[第 $N$ 阶共同余量](../harmonic/rankword.md#一条主路及其余圈)。两枚壳标记 $y,z$ 分居半径 $r<R$，主路只在刀位 $x$。参考的同圈项只付 $C U(R)^2$；误差正部用有序主路 $y,z,x$ 上控，仍只付 $C U(R)^2$。具体仍先对首行作整体平移积分。两者乘壳权后至多 $C U(R)/U(r)\lesssim r/R$。这里[跨区二访 (1)](wake.md#结论)容许直接用可见圈。若只要求上界，二访余量的非负性也足够。

## 大圈二阶和与三阶尾

由 (2)，
$$
     \mathbb E_\chi\sum_{x_\gamma>1}x_\gamma^2\lesssim n,
          \qquad n^{-3/2}\sum_\gamma x_\gamma^3\longrightarrow0
                                  \quad\text{依测度}.              \tag{3}
$$
第一项对每个圈分两种。若最大的一层超过总量一半，用该层三次项的八倍。否则二次和中异层项至少占一半，用 (2) 次行即可。

第二项先将 $\sum_\gamma x_\gamma^3$ 展成有序的三个壳号。跨度至多 $l$ 的部分，按算术几何平均及 (2) 首行总期望至多 $C n(l+1)^2$。在 $\max_{\gamma,i}x_{\gamma i}\le n$ 时，跨度更大的部分总和至多
$$
             6n^2 \sum_{j-i>l}\sum_\gamma x_{\gamma i}x_{\gamma j}.
$$
确实中间一层至多付 $n$，其位号至多 $n$ 种。所限事件的补集质量至多 $C/n^2$，用 (2) 首行。于是取 $l=\lceil5\log_2(n+1)\rceil$，由 (2) 次行及 Markov 得证。这里三次尾只取依测度消失，没有使用三分量下带刀的任意阶单壳指数矩。

## 在虚轴比较共同补偿

取[三轴传递式 (1)、(5)](sectorprice.md#单刀和双刀)的 $\Delta$，按上述随机中心读，令
$$
            Y_n=\frac1n\left(\Delta+\sum_{x_\gamma>1}x_\gamma^2\right).
$$
由[位移以后 (3)](arcclock.md#先将势中心略作随机平移)，
$$
            \mathbb E_\chi e^{c(|\Delta|+M)}\le C e^{Cn},
             \qquad M=L(v_u)+\sum_\gamma\min(x_\gamma^3,x_\gamma).
                                                                    \tag{4}
$$
因此 $(|\Delta|+M)/n$ 在每个固定正参数有统一指数矩界，只须在 (4) 取 $O(1/n)$ 次幂。结合 (3) 得 $Y_n$ 紧且负部有陈述中的上界。$A_n,B_n$ 的紧性由[两侧时间尾界](arcclock.md#时间与方向)。

在单刀公式中用 $D=\operatorname{diag}(a,b,-a-b)$，$q_D=(a^2+ab+b^2)/3$，$z=\mathrm i/\sqrt n$。其公共圈乘子 $C$ 满足
$$
                  C-e^{-q_D Y_n}\longrightarrow0
                                      \quad\text{于一次均值}.       \tag{5}
$$
事实上 $|w_D(\mathrm i t)|\le1$，故大圈乘子逐个至多一，小圈扣除二次的对数绝对值至多 $C_{a,b} n^{-3/2} x_\gamma^3$。于是 $|C|$ 由 (4) 给出固定二阶界。又由 (3) 次行，$\max_\gamma x_\gamma/\sqrt n\to0$ 依测度，所以在渐近全测度的部分，大圈也可用原点处的对数展开。扣二次项后余量总和趋零，便给出 (5)。

在单刀两端另乘 $e^{-\mathrm i(a+b)\sqrt n}$。右边的圈指数是 $O(n|z|^3)=O(n^{-1/2})$，两条参考链如[四分量公式 (5)](twins.md#令两条主轴的系数任取)，使用[参考方差 (2)](../forecast/variance.md#结论)得 (1) 右侧。这里先固定 $d$，在两份相对位移中各平移 $d$。由[首边相对误差 (4)](arcclock.md#先将势中心略作随机平移)，与零位移之差至多 $C e^{-C' n}$ 乘以两份正参数绝对级数，后者至多 $C e^{C_{a,b}\sqrt n}$。仍可先把 $h$ 的平移移到 $\chi$ 和 $p$。

左边的时间指数模为一，因此可用 (5)。从 $x+d$ 返回 $x$ 的误差在时间指数上依测度趋零，因为稍宽剖面的时间均值是 $O(n)$，按[返回真实中心](arcclock.md#返回真实中心)即可。乘 $e^{-q_D Y_n}$ 后仍是一次小量。这给出 (1)。注意 $Y_n$ 原样留用随锚平移过的版本；没有假设能在未平移的每个固定锚上选取一份同样的补偿。

## 每一侧都保留严格方差

在 $m>0$ 时将聚点除以 $m$，以下用 $\mathbb E'$ 表这份概率。由 (3)、(4)，$\mathbb E'|Y|<\infty$。$A,B$ 则有所有固定指数矩。记 $\xi=-\mathbb E'Y/3$。从 (1) 在零点读取二次，有
$$
      \mathbb E'A=\mathbb E'B=0,\qquad
      \operatorname{Cov}'\big((A,B)^\top\big)=
        \begin{pmatrix}v+2\xi&\xi\\ \xi&v+2\xi\end{pmatrix}.
$$
确实沿两参数同时乘 $t$，把 $Y$ 的指数因子减去一再除以 $t^2$，正部用 $C Y_+$ 支配，负部用负部指数矩。故即使 $Y$ 的二阶矩未知，仍可读取这个系数。由半正定性，
$$
         \xi\ge-v/3,\qquad
         \operatorname{Var}'(A),\operatorname{Var}'(B)\ge v/3,\qquad
                       \operatorname{Var}'(A-B)\ge 4v/3.            \tag{5}
$$
因此在共同角直径至多 $\pi/3$ 的壳上，每一侧和两侧之差均有严格方差下界。这里 $v>0$ 由[参考方差 (1)](../forecast/variance.md#结论)给出。结合两侧指数矩，即使未确定联合极限律，刀前刀后之差的两个符号都各有定正概率达到 $\sqrt n$ 量级。具体由四阶上界和 (5) 得其归一绝对值均值有正底，归一均值趋零，则正、负部分的均值分别有正底，再用二阶上界即可。

唯一可能使和的极限方差为零的情形满足 $A+B=0$ 且 $Y=v$ 几乎处处。确实此时在 (1) 中令 $a=b$，得 $\mathbb E'e^{-a^2Y}=e^{-a^2 v}$，而 $\mathbb E'Y=v$，所以严格凸性给出取等。再令 $b=0$ 可得 $A$ 为方差 $v/3$ 的正态，$B=-A$。尚未排除这个分支。
