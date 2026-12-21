# 临界自由半空间的贴边层严格越过树上阈值

**研究推导，待复核。** 三维最近邻单位圆 XY 模型，零场，取自由磁化率端点 $\beta=\beta_\chi$。在半空间 $\mathbb H=\{x_1\ge1\}$ 用自由盒穷竭得到 $G^{\mathbb H}$，写
$$
 u=I_1(\beta)/I_0(\beta),\qquad k=u/(1-u^2),\qquad
 c=k(1-u)=u/(1+u),\qquad
 b=\sum_{z\in\mathbb Z^2}G^{\mathbb H}((1,0),(1,z)).
$$
允许 $b=+\infty$。则存在只依赖 $\beta$ 的显式常数 $0<\eta<c$ 使
$$
           \boxed{\qquad b\ge\frac1{c-\eta}>1+\frac1u .\qquad}    \tag{1}
$$
第二个不等号中的严格间隔来自割边附近的一张方片。这个结果也说明，即使只研究一个平面割，[按割边构造的正向量条件](feedback.md#由一个正权推出全部块系数)中的传播矩阵 $V'A V^{\mathsf T}B$ 在大盒上确实有谱半径严格大于一。它未判定[正源延拓 (15)](../../large-charge/positiveobstacle.md#与随机删点的关系)本身的真假。

## 一条有源净流上的方片

先在有限自由图上取统一强度 $\beta>0$。设边 $e$ 属于一张四边形，取任意两点 $i,y$，允许重合。沿用[全图整数流](bethe.md#全图净流)，$m$ 的散度为 $i-y$，权为 $\prod_f I_{m_f}(\beta)$，按有源配分归一。若 $G_{iy}=0$，下文乘 $G_{iy}$ 的项直接取零。固定读取方向，令
$$
 r_l=I_{l-1}(\beta)/I_l(\beta),\qquad
 d(l)=k(r_l-u)-l.
$$
由[单边严格离散凸性](feedback.md#单边比值的两个差分)，$d(l)$ 非负，零点只有 $0,1$。下面证明
$$
                   \mathbb E_{i-y}d(m_e)\ge\eta.               \tag{2}
$$

对任意边 $f=ab$，净流绝对值不超过正、反两向的箭头总数。其均值由提出一枚箭头给出，故
$$
 \mathbb E_{i-y}|m_f|
 \le \frac{\beta}{2G_{iy}}
        \left(M(i-y+a-b)+M(i-y-a+b)\right)
 \le \beta(1+1/u).
$$
这里 $M$ 是归一化字期望。第二步用[普通配对](../../large-charge/feedback.md#一个指定端头的配对)分别得到 $G_{iy} G_{ab}+G_{ib}G_{ay}$ 和 $G_{iy}G_{ab}+G_{ia}G_{by}$。由[单点投影后逐项非负](ratio.md#强割上的多点预测)，$G_{ib}G_{ba}G_{ay}\le G_{iy}$，且 $G_{ba}\ge u$，反向同理。

取整数 $L\ge\max(1,8\beta(1+1/u))$。则方片全部净流绝对值不超过 $L$ 的概率至少一半。在该事件内，若 $m_e\notin\{0,1\}$ 就原样保留，否则沿使 $m_e$ 增加的方向给整个方片加两单位环流。输出满足 $|m_e|\le L+2$ 且 $m_e\notin\{0,1\}$，散度不变，每个输出至多有两个原像。令
$$
 \gamma=\min_{\substack{|l|\le L\\t=0,2,-2}}
                  I_{l+t}(\beta)/I_l(\beta)>0,\qquad
 \eta=\min\left\{\frac c2,
       \frac{\gamma^4}{4}
        \min_{\substack{|l|\le L+2\\l\notin\{0,1\}}}d(l)\right\}>0 .
$$
四边权的比至少为 $\gamma^4$，故 (2) 成立。上述常数未作优化。

## 对称割面

取 $\Lambda=[1-n,n]\times[-n,n]^2$，$n\ge1$，关于 $x_1=1/2$ 反射。两侧为 $D=\Lambda\cap\mathbb H$ 和 $S=\Lambda\setminus D$，反射记作 $\theta$。正侧的贴边层记作 $I$。割边恰好为 $i\theta i$，$i\in I$，每条都属于盒内一张方片。记 $G$ 为当前全盒核，$B=G^D$。对 $x\in D$、任意 $y\in\Lambda$ 有
$$
 \begin{aligned}
 G_{xy}\le \mathbf1_{y\in D}B_{xy}
    +\sum_{i\in I} B_{xi}
       \big( k G_{\theta i,y}-(ku+\eta)G_{iy}\big).
 \end{aligned}                                                     \tag{3}
$$
右边第一项在外侧按零延拓。

这是[分块精度 (2)](block.md#两个逐项符号)中 $M\ge0$ 的定量版本。具体地，对[保留侧的净流展开](block.md#保留侧)保留
$\lambda_i(n)-p_i=d(n_{i\theta i})$，只对 $p_i$ 用带符号配对。对 $y\in D$ 保留的和式为
$$
 \frac1Z\sum_{\sigma(n)=0}
       b(n)\sum_{i\in I} B_{xi} d(n_{i\theta i})
                      M_D^0(i-y-p)M_S^0(q).
$$
对 $y\in S$ 改用 $\sigma(n)=1$ 和 $M_D^0(i-p)M_S^0(q-y)$。在每一项都保持割上整数表不变，补回两侧内部流后，其总和正是
$$
          \sum_{i\in I} B_{xi} G_{iy}\,
                   \mathbb E_{i-y}d(m_{i\theta i}).
$$
由 (2) 得到 (3)。这个严格余量是在同一张全图有源流上取平均，不需要把有源流的边际换成真空律。

## 贴边层的谱半径

令 $B_\partial=B_{II}$，$H_n=(G_{xy}+G_{x,\theta y})_{x,y\in I}$。由 (3) 在 $y,\theta y$ 处相加，反射对称给出逐项比较
$$
                   H_n\le B_\partial+(c-\eta) B_\partial H_n .
$$
这些矩阵逐项非负。记 $\chi_n=\|H_n\|_{\rm op}$，$b_n=\|B_\partial\|_{\rm op}$，由算子范数的三角不等式和对非负元的单调性，
$$
                    b_n\ge\frac{\chi_n}{1+(c-\eta)\chi_n}.         \tag{4}
$$

现在取 $\beta=\beta_\chi$。全空间自由态在一层内的二点行和必为无穷。否则设它为 $a<\infty$，将两张平行层上相同方窗的自旋和用 Cauchy–Schwarz 比较，再除以窗面积并令窗趋于全层，由非负性知每层对原点的行和都至多 $a$。于是 $X_R\le (2R+1)a$，由[平方泡图的壳增量 (4)](../../large-charge/positiveobstacle.md#两次相邻放大)在二进半径求和就得 $\mathcal B_\infty<\infty$，与同处引用的临界折叠下界矛盾。

在 $I$ 的任意固定方窗上以常向量试验 $H_n$，先令盒穷竭再令方窗变大，常向量的归一化二次型由上述行和发散而无界。因此 $\chi_n\to\infty$。又 $b_n\le b$ 由自由二点随区域递增即得，(4) 证明 (1)。

在这一割上，$V,V'$ 都是单边点积 $u$ 乘贴边层之间的反射对应矩阵。故 $V'A V^{\mathsf T} B$ 的非零谱来自贴边层上的 $u^2 B_\partial^2$，特别
$$
              \liminf_{n\to\infty}\rho(V'A V^{\mathsf T}B)
                   \ge u^2/(c-\eta)^2>(1+u)^2 .
$$
对于带上[两侧对角修正](block.md#对正源的用法与限制)的迭代，沿 $B_\partial$ 的 Perron 方向其单侧系数为 $k b_n/(1+ku b_n)$。由 (4) 它的下极限也严格大于一。这些结论只排除了靠相应线性传播作收缩的办法。带符号配对本身的剩余量和真实最优线性预测仍有待利用。
