# 路径上的弱场可以产生体磁化

取有限图零场自由边界铁磁 $XY$，写 $X_i=\cos\theta_i$、$C_{ij}=\langle X_iX_j\rangle$。也允许改取零场 Ising，届时 $X_i=\sigma_i$。以下先在任意有限图上证明一个弱场下界，再说明在三维临界模型的哪些尺度上，它允许把任意**确定**穿越路径作为磁源。末节区分这件事和从随机簇中选取路径。

## 一个只用三点直径的界

取概率权 $f_i\ge0$，$F=\sum_i f_iX_i$，$c_y=\langle X_y F\rangle$。在 $\operatorname{supp} f$ 上选任意整数值度量 $d$，直径为 $D$。可用任意非增序列 $q_0,\ldots,q_D\ge0$，只要求
$$
 C_{ij}\le q_r\qquad (i,j\in\operatorname{supp}f,\ 2d(i,j)\ge r).
$$
令 $q_{D+1}=0$，并记
$$
 L(f)=\sup_{i\in\operatorname{supp} f}\,
       \sum_{r=0}^D(q_r-q_{r+1})
                 \left(\sum_{j:d(i,j)\le r}f_j\right)^2.
$$
对所有顶点 $y$，包括不属于支撑的点，以及所有 $s\ge0$，有
$$
 \boxed{\quad
 0\le-\kappa(X_y,F,F,F)\le 3c_y L(f),\qquad
 \frac{s c_y}{1+s^2L(f)/2}\le m_y(sf)\le s c_y .
 \quad} \tag{1}
$$
这里 $m_y(sf)$ 是加上 $sF$ 后的 $X_y$ 均值。$L(f)$ 中出现球质量的**平方**，所以可以比 $\operatorname{Var}F$ 小很多。允许用 $f$ 的支撑自带的层号距离，无需给外部观测点 $y$ 定义距离。

证明时把 $i,j,k$ 看成带标号的三个点，允许重复，记三者直径为 $a$。重排使 $j,k$ 是距离最近的一对，故 $2d(i,j),2d(i,k)\ge a$。用[单色 Wick 上界与正关联](../cluster.md)，
$$
 0\le -\kappa(X_y,X_i,X_j,X_k)
 \le C_{yj}C_{ik}+C_{yk}C_{ij}
 \le q_a(C_{yi}+C_{yj}+C_{yk}).
$$
中间这一步使用 $\langle X_yX_iX_jX_k\rangle\ge C_{yi}C_{jk}$。对 $f_i f_j f_k$ 求和，固定 $i$ 后有
$$
 \sum_{j,k}f_j f_k q_a
 =\sum_{r=0}^D(q_r-q_{r+1})
               \sum_{j,k}f_j f_k\mathbf1_{\{a\le r\}}
 \le L(f).
$$
由对称性得到累积量界。由[逐点的 Lee–Yang 表示](../../lee/response.md#单点谱表示)，若 $c_y>0$，$m_y(sf)/(s c_y)$ 是 $1/(1+s^2 u)$ 关于均值为 $-\kappa(X_y,F,F,F)/(6c_y)$ 的非负随机变量 $u$ 的期望。Jensen 不等式给出 (1)。$c_y=0$ 时响应为零。全格自由极限上的任意有限支撑 $f$ 都可由有限图趋近。

### 两个非负源

在原图加两个自由角幽灵点 $a,b$，分别用耦合 $sf,tg$ 连向原图，其中 $f,g$ 都是概率权。对 Ising 则加两枚自由符号。记两幽灵点的点积为 $\tau_{s,t}$ 的被平均量，令 $B=\sup_{i\in\operatorname{supp}f}(Cg)_i$，$d_0=2$ 对应 $XY$，$d_0=1$ 对应 Ising。则
$$
 \boxed{\qquad
 \tau_{s,t}\ \ge \frac{s t\,f^{\mathsf T} C g}
 {d_0(1+t^2 L(g)/2)
      (1+s^2[L(f)+t^2 B^2/d_0]/2)} .
 \qquad} \tag{2}
$$
左右交换给另一界。

先只加入 $b$，新图的单分量二点记为 $C'_{ij}$。固定 $b$ 为第一轴正方向，便是原图加场 $tg$，故旋转或符号对称给出 $C'_{bi}=m_i(tg)/d_0$。在 $XY$ 中，[正场响应比较](../../lee/response.md#正场与分离源)表明纵向中心化协方差和横向二点均不超过 $C_{ij}$。Ising 中对中心化协方差使用 GHS。于是对 $i,j\in\operatorname{supp} f$，
$$
 C'_{ij}\le C_{ij}+m_i(tg)m_j(tg)/d_0
            \le C_{ij}+t^2 B^2/d_0.
$$
故在新图给 $f$ 的 $q_0,\ldots,q_D$ 每项加上 $t^2 B^2/d_0$ 即可，$L(f)$ 增加同一数值。将 (1) 分别用于原图场 $tg$ 与新图场 $sf$，后一次观测 $b$，得到 (2)。整个证明没有对两个源同时作小场 Taylor 截断。

## 层与路径

以下取三维最近邻零场自由态，$G(z)$ 表示点积，$g(n)=G(ne_1)$，$X_R=\sum_{z\in Q_R}G(z)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。写
$$
 Y_R=\sum_{n=0}^R(n+1)g(n),\qquad a_R=(X_R/R^3)^{1/2}.
$$
若一组点有第一坐标 $0,1,\ldots,R$ 各一点，令 $f$ 为它们的均匀测度。其余坐标任意。由[轴向反射比较](../../infrared/scale.md)，可取层号距离及 $q_r=g(\lceil r/2\rceil)/d_0$。球质量至多 $(2r+1)/(R+1)$。分部求和给
$$
 L(f)\le C R^{-2} Y_R. \tag{3}
$$
将层号改为其他坐标或平移也成立。任一最近邻连通集若 $\ell^\infty$ 直径至少 $R$，必包含这样的一组点。若这些点都距 $y$ 的 $\ell^1$ 距离至多 $K R$，由 $G(z)\ge g(|z|_1)$ 和 (1)，
$$
 m_y\left(\frac{R}{\sqrt{Y_R}} f\right)
 \ge c\frac{R g(\lceil K R\rceil)}{\sqrt{Y_R}}. \tag{4}
$$
这条估计不需要曲率或临界假设。

### 曲线能作体磁源的尺度

对固定 $K$ 和一列尺度，假设
$$
 Y_R\le C X_R/R,\qquad
 g(\lceil K R\rceil)\ge c X_R/R^3. \tag{5}
$$
那么 (3) 给 $L(f)\lesssim a_R^2$，故 (1) 取 $s=a_R^{-1}$ 就有
$$
 m_y(s f)\gtrsim a_R.
$$
每点所用场仅为 $1/((R+1)a_R)$。例如对位于一个固定倍数盒中的穿越路径，可在另一个同尺度盒的每个位置同时使用这一结论，只需 $K$ 覆盖全部相关距离。由增场单调性，将整条路径锁为正向后下界保持。对任意两条这样的路径，若两者距离至少 $\epsilon R$，所有跨路径距离均至多 $K R$，则 $B\lesssim_\epsilon a_R^2$ 由轴向比较和球内求和得到。由 (2) 有
$$
 \tau_{1/a_R,1/a_R}\ge c'>0.
$$
在 $XY$ 中，[相对角曲率比较](../../lee/phase/angle.md#反向控制与等价判据)遂给两条弱场路径间的一致正曲率下界。

在 $XY$ 的 $\beta_\chi\le\beta\le\beta_m$ 区间，若[标准柱角曲率](../../lee/spectrum.md)一致有界，则有无穷多满足 (5) 的共同尺度，任意固定 $K$ 均可取。下面给出选择细节。

* 由[体积下界](../../large-charge/mass.md)，$X_R\gtrsim R^{3/2}$。固定 $1<\alpha<3/2$，选择 $X_R/R^\alpha$ 的严格二进纪录，故 $X_r\lesssim (r/R)^\alpha X_R$ 对所有 $1\le r\le R$ 成立。
* 每一二进尺度 $r$ 上 $r^2g(r)\lesssim X_r/r$。对 $r\le R$ 求和，因 $\alpha>1$ 得 $Y_R\lesssim X_R/R$。
* 取小常数 $\delta>0$，有 $X_{\lfloor\delta R\rfloor}\le X_R/2$。因而 $g(\lfloor\delta R\rfloor)\gtrsim X_R/R^3$。同理在半径 $\lfloor\delta R/2\rfloor$ 由球内求和有 $g(\lfloor\delta R/2\rfloor)\lesssim_\delta X_R/R^3$。用轴向二点的对数凸性向右外推到 $\lceil K R\rceil$ 即得第二条。

更一般地，只要某概率权的球质量至多 $A((r+1)/R)^\eta$，支撑直径至多 $K R$，取最大坐标距离，则 $L(f)\lesssim_{K,A,\eta} R^{-2\eta}\sum_{n\le K R}(n+1)^{2\eta-1}g(n)$。特别地，当 $\eta\ge3/2$ 时 $L(f)\lesssim X_R/R^3$，因为 $\sum_{n\le K R}(n+1)^2g(n)\lesssim_K X_R$，由轴向比较和块方差的固定倍数界可得。这时无需 (5) 的第一条。

## 从定路径到随机簇的差别

上述结论在每个给定的确定集合上成立。把一条路径整体锁为第一方向正自旋后，路径外第一分量投影的 Edwards–Sokal 簇到正边界的连接质量期望，在一个体盒上求和至少为 $cR^3a_R$。这是因为固定投影幅度后，与正边界相连的簇为正，其余簇的符号均值为零。

若先抽取无场自由簇，再根据穿越事件选出一条路径，选择规则还可能揭示路径外的闭边。并且对 $XY$，给定某些投影边开放也没有把每点投影幅度锁到一。故这里的磁化下界不能直接当成自由穿越簇的条件质量下界。另一个需区分的问题是，(5) 给出了无穷多可用尺度。若 $X_{\lfloor bR\rfloor}/X_R\to1$ 对每个 $b>0$ 成立，则 $g(\lceil K R\rceil)=o(X_R/R^3)$，这列尺度并不符合 (5)。尚须解决随机簇选择和跨尺度传输，才能据此排除纯接触子列。
