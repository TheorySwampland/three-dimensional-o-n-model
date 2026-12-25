# 带迹应力的二点分离与严格自旋二信号

**条件推导，待复核。** 取[带迹应力的条件及归一化](tensor.md)，$\mathcal U=-2\operatorname{tr}T$，$A\ge0$ 由 $\langle\mathcal U(x)\mathcal U(0)\rangle=A|x|^{-6}$ 定义。不要求 $A=0$。下文中的 $T$ 允许换为[连续伸缩轨道](dilation.md)内任意保持平移 Ward 归一化的实张量。写
$$
 P_{ij}=\partial_i\partial_j-\delta_{ij}\nabla^2,\qquad
 S_{ij}=T_{ij}-\tfrac12\delta_{ij}\operatorname{tr}T,
 \qquad C_{ijk}=\partial_i S_{jk}-\partial_j S_{ik}.
$$
$C$ 是局部磁观测的分离导数，由[多槽极限](../stress/trace.md)取得。

* 互离处的混合二点满足
$$
          \langle T_{ij}(x)\mathcal U(0)\rangle
                                  =\frac A{48} P_{ij}|x|^{-4}.      \tag{1}
$$
从 $\langle T_{ij}(x)T_{kl}(0)\rangle$ 减去 $\frac A{384}P_{ij}P_{kl}|x|^{-2}$ 后，余项在两端都对称无迹、守恒。
* 此余项一定非零，允许对数混合。设 $e_0$ 为时间正向，$\|\cdot\|_{\rm OS}$ 按张量反射取镜像范数，则
$$
          \boxed{\quad
          \inf_{r>0}r^8\sum_{i,j,k}
                   \|C_{ijk}(r e_0/2)\|_{\rm OS}^2>0 .
          \quad}                                                    \tag{2}
$$
这个检验消去了全部标量二点部分。
* 若取到维数三精确伸缩的代表，写 $n=x/|x|$，$I_n=I-2nn^{\mathsf T}$，则有某个 $B>0$，
$$
 \begin{aligned}
 \langle T_{ij}(x)T_{kl}(0)\rangle
   ={}&\frac A{384}P_{ij}P_{kl}|x|^{-2}\\
      &+B|x|^{-6}\left(
        \frac{(I_n)_{ik}(I_n)_{jl}+(I_n)_{il}(I_n)_{jk}}2
                              -\frac{\delta_{ij}\delta_{kl}}3\right).
 \end{aligned}                                                       \tag{3}
$$
此处 $B$ 只表示带迹应力二点的横向无迹系数，并非共形磁场定义的四磁腿自旋二投影。式 (1)–(3) 没有在碰撞点定义任何接触项。

## 标量二点部分

令 $r=|x|$。空间正交协变性使左侧 (1) 是 $a(r)\delta_{ij}+b(r)n_i n_j$。迹与守恒给
$$
      3a+b=-\tfrac A2 r^{-6},\qquad
                  a'+b'+2b/r=0.
$$
解为 $b=\tfrac A2 r^{-6}+c r^{-3}$，$a=-\tfrac A3 r^{-6}-\tfrac c3 r^{-3}$。由伸缩轨道的有限性，沿 $r=b_0^m$（$b_0=256$）这两个系数乘 $r^6$ 后至多按 $m$ 的固定次幂增长，故 $c=0$。用 $P_{ij}r^{-4}=r^{-6}(24n_i n_j-16\delta_{ij})$ 即得 (1)。

因 $\operatorname{tr}P=-2\nabla^2$ 且 $\nabla^2 r^{-2}=2r^{-4}$，减去的四阶导数项与原二点的两端迹均相同。$P$ 的散度为零。对一个形如 $P_{ij}f$ 的张量，$S_{ij}$ 正是 $\partial_{ij}f$，故在任一端取 $C$ 将此项消去。这里只从二点提取一个导数核，并没有推出存在局部的维数一标量场 $f$。

## 球面通量给出正下界

对任一实伸缩轨道线性组合 $Y$，按相同公式定义 $S(Y),C(Y)$。令
$$
              p(Y)^2=\sum_{i,j,k}
                        \| C_{ijk}(Y)(e_0/2)\|_{\rm OS}^2 .
$$
这是[有限维轨道空间](dilation.md#一次有限线性组合)上的半范数。若 $p(Y)=0$，所有 $C_{ijk}(Y)$ 与远处任意磁窗乘积的分离配对为零。给出传播细节。反射 Cauchy–Schwarz 先给单远半空间中的零值。由[镜像二点的半空间检测](../stress/scalar.md#二点零值检验)，将球外光滑磁窗分片、平移，再沿每一步的有隙解析区间倒回。此处插入多一个中心导数，局部近似的上界仍是固定次幂，配对误差仍按几何速度下降，见[多槽导数](../stress/trace.md)。因此同样的解析极限有效。最后对每一固定分离配对，用[轨道的整数倍移位多项式](dilation.md#一次有限线性组合)将任意正间距归到远域。中心微分只把原归一化的维数三改为四。

特别地，对两枚同分量的互离磁窗 $F$，在隔开两窗的球环上令 $H_{jk}(x)=\langle S_{jk}(Y)(x) F\rangle$。可将两窗取在小球中，使中间留有完整球环。$\partial_i H_{jk}=\partial_j H_{ik}$。三维球环单连通，故有光滑向量 $a$，$H_{jk}=\partial_j a_k=\partial_k a_j$。由 $Y=S(Y)-I\operatorname{tr}S(Y)$，
$$
       \langle Y_{jk}(x)F\rangle
        =\partial_k a_j-\delta_{jk}\partial_l a_l
        =\partial_l(\delta_{kl}a_j-\delta_{jk}a_l).
$$
所以每一列在球面上的通量都是零。确实，先截断 $a$ 至球环内，保留球面邻域不动，再把该散度表达式延拓到球内，双重散度因 $j,l$ 反对称为零。用一条在该环内变化的径向截断乘固定平移，就得 $Y$ 的平移 Ward 配对为零。

取使平移响应非零的两窗，将这个固定配对除以 $T$ 的响应，得到线性泛函 $\ell$。于是 $\ker p\subset\ker\ell$。有限维性给 $|\ell(Y)|\le C p(Y)$。对 $Y=R_{\log r}T$，$\ell(Y)=1$，故有统一正下界。按伸缩定义与反射平面的不变性，
$$
         p(R_{-\log r} T)^2=r^8\sum_{i,j,k}
                       \| C_{ijk}(r e_0/2)\|_{\rm OS}^2 .
$$
即得 (2)。等价地，$\epsilon_{lij} C_{ijk}/2$ 是自旋二读数。它的迹因 $S$ 对称而为零，反对称部分的对偶正比于 $\partial_jS_{kj}-\partial_k\operatorname{tr} S=\partial_jT_{kj}=0$，散度也为零。

## 精确伸缩的情形

前述余项精确按 $r^{-6}$ 齐次。按[对称无迹二点的三个角系数](dilation.md#最高阶项的二点函数)及守恒，它只能是 (3) 的第二项。为了确定符号，对时间轴上间距一的两点，取两个空间方向为 $1,2$。有
$$
                   \|C_{121}(e_0/2)\|_{\rm OS}^2=5 B .
$$
确实，标量项已被消掉。记 (3) 的第二项除去 $B$ 后为 $G_{ij,kl}$，在 $x=e_0$ 处直接求导，
$$
   -\partial_1^2 G_{21,21}=5,\qquad
   -\partial_2^2 G_{11,11}=4,\qquad
          2\partial_1\partial_2 G_{21,11}=-4 .
$$
两个端点的微分方向相反，这里所有指标是纯空间指标。相加即得所称等式。由正性 $B\ge0$，又 (2) 排除零值，故 $B>0$。
