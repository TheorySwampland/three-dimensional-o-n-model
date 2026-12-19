# 体磁化起点的临界纯态

取三维、最近邻、零场的单位球面铁磁，固定整数 $2\le N<\infty$。令
$$
 m_*(\beta)=\max_{\nu\in\mathcal G_\beta}|\nu(s_0)|,\qquad
 \mathcal O=\{\beta>0:m_*(\beta)>0\},\quad
 \beta_{\rm ord}=\inf\mathcal O ,
$$
其中 $\mathcal G_\beta$ 为平移不变 Gibbs 态集合。另记[周期磁化率端点](endpoint.md)为 $\beta_*$。有
$$
 N/6\le\beta_*\le\beta_{\rm ord}<\infty .
$$
前两个不等式用周期磁化率高温界和[可和核的压力比较](../os/vector/fixed.md#可和二点核的压力比较)。对最后一个，从[周期高斯支配](endpoint.md#周期盒的穿越)得每个分量在格点减去全盒平均后的方差至多为 $C/\beta$。对固定小盒的平均也一样，故任一周期极限中小盒平均自旋的平方范数期望至少为 $1-C N/\beta$。这里有限周期盒的全盒均值与其差正交，由平移不变性可知。再令小盒增大，均值遍历定理表明所有充分大的 $\beta$ 都属于 $\mathcal O$。

## 边界点

更一般地，取任意 $\beta_0\in\partial\mathcal O\cap(0,\infty)$，从补集中取 $\beta_j\to\beta_0$。若 $\beta_0\notin\mathcal O$ 也允许常值列。在每个 $\beta_j$ 先取偶周期立方体的无限体积极限 $\nu_j$，然后取任一局部弱聚点 $\nu$。则 $\nu$ 是平移不变、尾平凡、内部 $O(N)$ 不变的 $\beta_0$ Gibbs 态，且有
$$
 g_\nu(x)=\nu(s_0\cdot s_x),\qquad
 0\le g_\nu(x)\le \frac{C}{1+|x|},\qquad
 X_R=\sum_{x\in Q_R}g_\nu(x)\ge c R .
$$
特别在 $\beta_{\rm ord}$ 可直接从严格下侧取极限。对这一定义的临界纯态，[端点的方差归一与重构](endpoint.md#方差单位和场)全部适用。任意格距列可抽共同收敛子列，有非零欧氏场和 OS 性质，至少一列得到非零 Wightman 重构。

**证明。** 由[支撑面唯一性](face.md)，$\nu_j$ 唯一，平移遍历且内部不变。由[尾平凡性](glue.md)及[统一块混合](maximal.md)，局部极限仍平移混合，故也是纯态。有限图逼近、内部对称和非负二点沿对角列保留。二点上界由块混合即得。

事实上，在 $\overline{\mathcal O}$ 的任意正温度参数 $\gamma$，**每个平移不变可逼近态的点积二点均不可和**。否则由[压力比较](../os/vector/fixed.md#可和二点核的压力比较)得 $m_*(\gamma)=0$，进而平移不变态唯一。任取 $\gamma_i\in\mathcal O$ 趋向 $\gamma$，在各 $\gamma_i$ 取任一偶周期无限体积聚点 $\pi_i$。这些态的二点均不可和，否则同一压力比较给出 $m_*(\gamma_i)=0$。但 $\pi_i$ 的一切聚点在 $\gamma$ 都是上述唯一态，所以 $\pi_i$ 局部收敛到它。非负可和二点在某个固定半径满足[切面收缩式 (5)](cut.md#切面)，常数可在 $\gamma$ 的紧邻域一致取定。有限个局部读数的严格不等式传到 $\pi_i$，迫使其二点指数衰减，矛盾。

据此，$\nu$ 不满足任何半径的切面收缩，故有 $X_R\ge cR$。同理对趋向 $\overline{\mathcal O}$ 中任意固定正点的温度列以及任意趋于无穷的偶周期边长，磁化率均趋于无穷，否则 Fatou 给出可和的平移不变可逼近态。对于前述 $\nu$，另有所需的内外尺度上界
$$
 X_R/R^2\le C X_r/r^2\qquad(1\le r\le R)
$$
及非接触纪录子列，由[端点证明](endpoint.md)中磁化率下界以后的论证即可。所用格点输入只依赖这个态的可逼近性、平移混合、反射正性与 $X_R\ge cR$，不再依赖取 $\beta_*$ 的方式。

## 选态的范围

以上证明独立于磁化长度的全温度分类。再用[磁化长度连续性](sphere.md)，即得所有有限 $N\ge2$ 均有 $m_*(\beta_{\rm ord})=0$。故可固定该温度，取偶周期立方体的全列极限，得到上文同一个临界纯态。由[正场的局部收敛与去边](../ising-ii/positive.md#回到零场)，$N\le4$ 时普通自由盒在深内点也给相同极限。对一般 $N$，这里可用[内部移点](../os/vector/root.md)。上述选择不认定 $\beta_{\rm ord}=\beta_*$，也不需要 $\mathcal O$ 是区间。
