# 用弱轴压强同时改进所有偶谐波报告

**研究推导，待复核。** 取[弱轴压强](weakpressure.md)的三维零磁化点与 $N\ge5$。沿用 $\alpha\le1/5$、$a=\alpha/(1+\alpha)$。直接依赖该文 (1)、[按支集的整行费用](orderedrow.md)、[高阶谐波支集和分批](axispressure.md)、[高斯报告](weakreport.md)。

## 结论

对每个点的报告核另假定在 $s\mapsto-s$ 下不变，可给出整根无向轴、平面长度或任意固定投影长度。则[独立采点 (1)](axispressure.md#结论)和[全表高斯 (1)](weakreport.md#结论)中的 $\gamma$ 可取
$$
                      \boxed{\qquad \gamma<(1+2\alpha)/3 .\qquad}
$$
全表高斯要求其信号 $h_i$ 为偶。特别在原图 $\gamma$ 可任取严格低于 $149/405$ 的数，独立采点的相对熵系数为 $C_\gamma U n^{-\gamma}$，高斯报告的系数为 $C_\gamma t n^{1-\gamma}$。输入改权无额外要求。与只去掉一次谐波的报告相比，这里利用了完整的逐点偶性。

## 同一个方向密度生成所有偶阶

以 $e$ 表一根固定单位轴。取 $0<\epsilon<1/3$，写
$$
      L(v\cdot s)=\frac1{1+\epsilon(v\cdot s)^2}
                  -\int\frac{d\sigma(y)}{1+\epsilon(v\cdot y)^2},
                   \qquad v\in S^{N-1}.
$$
这是[弱轴压强 (1)](weakpressure.md#结论)覆盖的单点测试。记
$$
           P_l(e\cdot s)=E_{u\perp e}\big((e+\mathrm i u)\cdot s\big)^l ,
$$
$u$ 为与 $e$ 垂直的均匀单位向量。它是轴对称球谐，模至多一且在 $s=e$ 时为一。球面卷积给
$$
     \int L(v\cdot s)P_{2l}(e\cdot v)\,d\sigma(v)
        =\lambda_l P_{2l}(e\cdot s),\qquad
           \lambda_l=\int L(e\cdot v)P_{2l}(e\cdot v)\,d\sigma(v).
$$
由旋转不变和球谐不可约性即可，也可先在给定 $v\cdot s$ 时平均 $P_{2l}$。

每个 $l\ge1$ 有 $(-1)^l\lambda_l\ge c^l$。事实上把未中心化的 $L$ 展开为
$$
       \frac1{1+\epsilon}\sum_{k\ge0}
          \left(\frac{\epsilon}{1+\epsilon}\right)^k
                              (1-(e\cdot v)^2)^k .
$$
在第 $k$ 项与 $P_{2l}$ 的球面矩中，每枚零向量腿都必须配向垂直于 $e$ 的实腿。把 $1-(e\cdot v)^2$ 写成其余坐标平方之和，剩余实腿要逐色偶配，故每一色与零向量相接的腿数也是偶数。于是非零项的符号全为 $(-1)^l$。只取 $k=l$ 时，绝对值为
$$
                \frac{(2l)!}{\prod_{j=0}^{2l-1}(N+2j)},
$$
因为全部实腿都接到零向量，逐组对实色求和给 $|u|^2=1$。计入这一项系数即得所需指数下界。

取 $\delta>0$ 足够小，则
$$
      w(v)=1+\sum_{l\ge1}\delta^{2l}\lambda_l^{-1}P_{2l}(e\cdot v)
$$
是一致正的概率密度。因此
$$
             D_*(s)=\sum_{l\ge1}\delta^{2l}P_{2l}(e\cdot s)
                           =\int L(v\cdot s)w(v)\,d\sigma(v).
$$
对全部位置共用同一个 $v$，Jensen 及 (1) 给
$$
           \log\mu\exp\left(u\sum_{i\in S}D_*(s_i)\right)
                         \le C n u^{1/(1-2a)},\qquad 0\le u\le1 .
                                                                    \tag{1}
$$

## 返回支集

按[收集高阶项](axispressure.md#用一个光滑函数收集全部高阶项)的证明，把 $H_E$ 换成各点先去掉常数和全部奇谐波后的二阶范数。相应的 $d_E$ 换成 $\mu\prod_{i\in E}D_*(s_i)$。保持支集上的次数均为正偶数，该文的零向量比较和局部阶乘上界给
$$
                    H_E^2\le C_\theta^{|E|}d_E^{1-\theta}
                                      \qquad(0<\theta<1).
$$
所有 $D_*$ 的位置词矩都非负，包括重复位置。故在 (1) 左侧的指数级数只留 $m$ 个不同位置，取 $u=(m/n)^{1-2a}$，便有
$$
              \sum_{|E|=m} d_E\le [C(n/m)^{1-2a}]^m .
$$
不需要 (1) 的负侧。于是[两个阶数范围](axispressure.md#两个阶数范围)的 $b$ 可取任意 $0<b<2a$。随机排序的估计仍成立，因 $H_E$ 缩小了。插值得 $\gamma<(2+2a)/(3(2-2a))=(1+2\alpha)/3$。所有后续使用的密度与熵论证只经过这些支集，得结论。
