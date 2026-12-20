# 自由端、层间乘积和共同旋转不保证分数步保正

针对[细网判据](fine.md)，给定 $N\ge2,\beta>0$，存在 $\alpha_0>0$，使任意整数 $m\ge0$ 和 $0<\alpha<\alpha_0$ 下，存在有限正方形横层和共同 $O(N)$ 不变的正光滑函数 $b$，使
$$
 C(s,t)=e^{\beta\sum_{i}s_i\cdot t_i},\qquad
 T=M_b C M_b,\qquad T^{m+\alpha}b
$$
的最后一个向量在正测度集上为负。$M_b$ 是乘法算子，参考测度 $d\sigma$ 是各点均匀球面概率的乘积。这里允许层内势 $2\log b$ 为全层的函数。这个例子没有实现最近邻铁磁边，也没有控制所需层宽随 $m$ 的增长率。它只排除由这几项结构直接推出统一的分数步保正起点。

## 平面点组

取高斯核 $K(x,y)=e^{-|x-y|^2}$。在 $(0,0),(1/100,\pm1/10)$ 三点上取 Gram 矩阵 $G$，第四点 $z=(-3,0)$ 对前三点的行记为 $g$。则
$$
 G=\begin{pmatrix}1&a&a\\a&1&c\\a&c&1\end{pmatrix},\quad
 g=e^{-9}(1,d,d),\quad
 a=e^{-101/10000},\quad c=e^{-1/25},\quad d=e^{-701/10000}.
$$
于是
$$
 gG^{-1}\mathbf1=e^{-9}\frac{1+c-2a+2d(1-a)}{1+c-2a^2}<0.
$$
由五、六阶交替 Taylor 夹逼，分子在 $(-0.000375,-0.000374)$，分母在 $(0.000784,0.000785)$。核在任意有限不同点上严格正定，因为展开 $e^{2x\cdot y}$ 得坐标幂内积，且多项式可插值。

令 $P_{ij}=K(x_i,x_j)w_j$，在以正权 $w$ 加权的二阶空间自伴正定。取前三点权一，第四点权正且趋零，得到
$$
 (P^\alpha\mathbf1)(z)\longrightarrow gG^{\alpha-1}\mathbf1 .
$$
极限矩阵是 $\begin{pmatrix}G&0\\g&0\end{pmatrix}$，零本征值单纯，小本征值的谱投影连续且对应的 $\alpha$ 次幂趋零，正谱部分可用解析分支和下三角相似变换计算。因此在充分小的固定 $\alpha>0$ 时取足够小的正权即得负号。

若最左点 $z$ 已有 $(P^p\mathbf1)(z)<0$，则在横轴负向加入足够远的新点 $z'$。令新权趋零，由同一分块计算，
$$
 (P_{\rm new}^{p+1}\mathbf1)(z')
 \longrightarrow\sum_i K(z',x_i)w_i(P^p\mathbf1)(x_i).
$$
任一其它旧点相对 $z$ 的核比 $K(z',x_i)/K(z',z)$ 都趋零，因其横坐标严格更大。因此新点也可取严格正权使上式左端为负。迭代 $m$ 次得到所需指数 $p=m+\alpha$。最后将所有权同时归一化。

## 嵌入给定耦合的球面横层

对平面点 $(x_i,y_i)$，给 $k$ 个点赋方向
$(\cos(\delta x_i),\sin(\delta x_i),0,\ldots,0)$，再用 $y_i$ 赋另 $k$ 点，$\delta=\sqrt{2/(\beta k)}$。记此构形为 $\tau_i$。层间核除以其对角值后，
$$
 e^{\beta k(\cos(\delta(x_i-x_j))+\cos(\delta(y_i-y_j))-2)}
 \longrightarrow e^{-(x_i-x_j)^2-(y_i-y_j)^2}.
$$
故取充分大 $k$ 后，在前述严格正权下仍有幂读数的负号。

各构形再加相同的 $N$ 个标准基方向各 $h$ 份。现在用共同转动后的各个构形的 Haar 轨道概率，以 $w_i$ 混合为 $\mu$。轨道不交，因为这些额外点已固定整体旋转。$C$ 关于 $\mu$ 的积分算子记为 $P_\mu$。限制在各轨道上的常值函数，除去一个公共正因子后其矩阵元为
$$
 w_j\frac{\int_{O(N)}e^{\beta h\operatorname{Tr}R}
  \exp\{\beta\sum_{a=1}^{2k}[(\tau_i)_a\cdot R(\tau_j)_a-1]\}\,dR}
 {\int_{O(N)}e^{\beta h\operatorname{Tr}R}\,dR}.
$$
令 $h\to\infty$，因迹在单位元唯一最大，得到上一段的加权矩阵。若须补齐正方形，取额外的 $O_N(\sqrt h+\sqrt k)$ 个共同标准基方向，集中结论不变。取充分大且固定的 $h$，即使 $P_\mu^p\mathbf1$ 在最后一个轨道为负。

取非负连续函数 $\chi$，在最后轨道为一，其余为零。用共同旋转下不变的正光滑密度 $\mu_j$ 弱逼近 $\mu$，例如给定旋转后的构形再按各点独立的球面指数核集中。对任意固定多项式 $Q$，$\langle\chi,Q(P_{\mu_j})\mathbf1\rangle_{\mu_j}$ 收敛，因为只用连续核的有限乘积。所有这些正算子范数至多 $e^{\beta |B|}$，其中 $B$ 是已固定横层，故一致多项式逼近 $t^p$ 得
$$
 \langle\chi,P_{\mu_j}^p\mathbf1\rangle_{\mu_j}<0
$$
对大 $j$ 成立。最后令 $b^2=d\mu_j/d\sigma$。乘 $b$ 是从 $L^2(\mu_j)$ 到原空间的酉映射，把 $P_{\mu_j}$ 变为 $T$，常数一变为 $b$。所以 $\langle b\chi,T^p b\rangle_\sigma<0$，命题得证。
