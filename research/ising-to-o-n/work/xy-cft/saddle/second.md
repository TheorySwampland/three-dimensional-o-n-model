# 临界原格的两步正源补偿

**原格定理，研究推导待复核。** 三维最近邻自由零场 XY，单位自旋 $z_j=e^{\mathrm i\theta_j}$，点积核 $G$，取 $\beta=\beta_\chi$。也允许任意有限子图及任意边削弱。以下只用磁化率端点，不要求它与有序端点相等。

记 $T_{ij}=J_{ij}/2$，$\mathcal Z_i(q)$ 是把 $i$ 处所有边强同时乘 $\sqrt q$ 的配分，定义
$$
        m_i=\sum_j T_{ij}G_{ij},\qquad
        a_i=\int_0^1\frac{\mathcal Z_i(q)}{\mathcal Z_i(1)}\,dq,\qquad
        Q_{xy}=\mathbf1_{x\ne y}\sum_b T_{xb} a_b T_{by}.
$$
无限格取自由极限。$Q$ 是对称非负系数表，只沿不立即折返的两步路转移，第二步之后允许普通桥反复返回。对任何非负有限支撑源 $u$，取 $w=Qu$。有
$$
 \boxed{\begin{aligned}
           G(w,g)&\le2G(u,g)         &&(g\ge0),\\
           G(u,v)&\le G(w,v)         &&(v\ge0,\ \operatorname{dist}(u,v)\ge2),\\
           2G(u,v)&\le 2G(w,u+v)-G(w,w)
                                        &&(v\ge0,\ \operatorname{dist}(u,v)\ge2).
 \end{aligned}}                                                       \tag{1}
$$
距离按正边图及支撑计算，先限于有限支撑的测试。第二式对无限非负测试也可单调取极限。第三式由前两式取 $g=w$ 即得。特别地，单点源的补偿支撑完全落在第二层。多点源并不要求各自的两步邻域不交，若指定分隔面，需其包含所用的两步出口。

与只在一侧作[弱割比较](../winding/weak.md)不同，此处不要求两张自由子图沿割的算子范数小。下文也给出[两个接线点的版本](#两个接线点)。本页的层距是固定的两个格步，迭代尚无统一常数。

## 有限图的两步算子

暂取任意有限铁磁 XY 图。只要在 $u$ 的支撑上及其全部邻点有
$$
                         m_i\le5/8 ,                                \tag{2}
$$
就有 (1)。这里 $Q$ 仍可用在非二分图上，不另要求所有两步出口都与源相距二。

先证明第二式，这一步不用 (2)。取 $u=\delta_x,v=\delta_y$ 且距离至少二。固定 $z_x=1$ 后用[单点横向核](../../embedding/association/port-sine.md#删去其余出口的充分条件)
$$
    K^x_{by}=G_{by}-\mathbb E[z_b z_y\bar z_x^2],\qquad
                   G_{xy}=\sum_b T_{xb}K^x_{by}.
$$
这里 $K^x$ 是原图真空下不经过 $x$ 的普通开迹质量，等式也可由 $x$ 处的角分部直接得到。因为 $b\ne y$，从 $b$ 出发必须先走一步。只读[第一份停留](../../non-gaussianity/fock/mass.md#端点公式)，去掉到 $x$ 的步，随后放开避点要求。得到
$$
  K^x_{by}\le \sum_{j\ne x} T_{bj}\int_0^1
       \frac{\mathcal Z_b(q)}{\mathcal Z_b(1)}\,G^{b,q}_{jy}\,dq
       \le a_b \sum_{j\ne x}T_{bj}G_{jy}.
$$
$G^{b,q}$ 只在 $b$ 处削弱，剩余端点 $j,y$ 均非 $b$。第二步用 Ginibre。对 $b$ 加权即证。

为证第一式，对每个点 $i$ 和每个 $g\ge0$ 由[单点比较 (2)](site.md#两个局部比较)有
$$
              \sum_j T_{ij}G(j,g)\le (1+m_i)G(i,g).
$$
当 $g=\delta_i$ 时左边正是 $m_i$，故无需限制支撑。又由[首步时间的指数界](site.md#两个局部比较)，
$$
           a_i\le\frac{1-e^{-m_i}}{m_i},\qquad
           (1+m_i)a_i\le\frac{16}{13}\quad\text{在 (2) 下}.
$$
第一式零处取一。第二式只需用 $1-m/2+m^2/6$ 上控第一式的右端，乘 $1+m$ 后在 $[0,5/8]$ 上递增，末端小于 $16/13$。于是
$$
 \begin{aligned}
    G(Q\delta_x,g)&\le\sum_b T_{xb}a_b(1+m_b)G(b,g)\\
       &\le \tfrac{16}{13}(1+m_x)G(x,g)\le 2G(x,g).
 \end{aligned}
$$
按 $u_x$ 求和即得。先固定 $x$ 来读最后一次离开它的一步，使第一式与第二式可用同一张表，无须恢复 $x$ 与 $b$ 间任意多次来回的级数。

## 扰动前的局部能量

现在回到三维最近邻原格。证明
$$
                  \beta_\chi<51/100,\qquad m_x\le3/5.               \tag{3}
$$
按单调性只须估计全格自由态。先取 $0<\beta<\beta_\chi$，令
$$
    \phi(p)=\sum_{j=1}^3\cos p_j,\qquad
    R=\int_{[-\pi,\pi]^3}\frac{1}{1-\phi(p)/3}\,\frac{dp}{(2\pi)^3}.
$$
由[切面收缩](../../infrared/scale.md)可取固定立方体使其自由切面和小于一，在所有足够大的偶周期图平移迭代，故周期磁化率一致有界。也可在每个平移后的切面上把 Simon–Lieb 对终点求和，内项至多为小立方体体积，外项至多为该收缩因子乘整环面行和。

周期图用[周期高斯支配](../../continuity/endpoint.md#周期盒的穿越)，复二点在非零频率的上界为 $1/[\beta(3-\phi)]$。零频率对固定局部二次型的贡献随周期趋无穷而消失。在下面两个乘子 $1,\beta^2\phi^2$ 上取 Riemann 和极限即可，原点半径 $\epsilon$ 内非零频率的归一和是 $O_\beta(\epsilon)$。记 $V=\sum_{j\sim x}(\beta/2)z_j$，由自旋长度和 $|V|^2$ 中非负的二点系数，周期图包含任何固定自由盒的副本，故
$$
        1\le R/(3\beta),\qquad
        \mathbb E_{\rm free}|V|^2
           \le\beta\int\frac{\phi^2}{3-\phi}\frac{dp}{(2\pi)^3}
           =3\beta(R-1).
$$
第二式先对固定自由盒用 Ginibre，再扩大自由盒。令 $\beta\uparrow\beta_\chi$，用[自由二点的左连续性](../../infrared/scale.md#自由态与两个方向的反射)即可，未把端点处的周期态换作自由态。

下一节给 $R<153/100$，所以 $\beta_\chi<51/100$ 且 $\mathbb E|V|^2\le R(R-1)<8109/10000$。固定 $x$ 外的自旋，用单点条件期望，
$$
  m_x=\mathbb E\left[|V|\frac{I_1(2|V|)}{I_0(2|V|)}\right],\qquad
  \sqrt t\frac{I_1(2\sqrt t)}{I_0(2\sqrt t)}
                      \le \frac{t(6+t)}{6+4t}.
$$
第二式在 $t>0$ 用 $I_{k-1}=kI_k/\sqrt t+I_{k+1}$，从 $I_3/I_2\le\sqrt t/3$ 倒推两次。右边递增且凹。由 Jensen 在 $t=8109/10000$ 处取值，小于 $3/5$，得 (3)。$a_i$ 的自由极限也存在，因为对固定 $q$，配分比是原图中一个有界局部连续函数的期望。

## 一个积分的有理上界

用 $p_{2n}=\int(\phi/3)^{2n}dp/(2\pi)^3$。平移所有角 $\pi$ 得对称性，故 $R=\sum_{n\ge0}p_{2n}$。按每个坐标的正步数计数，
$$
       p_{2n}=36^{-n}\binom{2n}{n}\sum_{i=0}^n
                           \binom ni^2\binom{2i}i .
$$
前 $257$ 项之和介于 $1.48726$ 与 $1.48727$。用以下整数核算即可。
```python
from math import comb
N = 256
s = sum(comb(2*n, n) * 36**(N-n) *
        sum(comb(n, i)**2 * comb(2*i, i) for i in range(n+1))
        for n in range(N+1))
assert 148726 * 36**N < 100000 * s < 148727 * 36**N
```

在 $\phi\ge0$ 的一半积分后乘二。所有 $|p_j|\le1$ 时用 $1-\cos p_j\ge11p_j^2/24$，否则 $3-\phi\ge11/24$，故对 $n>0$，
$$
       p_{2n}\le\frac{54}{(11\pi n)^{3/2}}+2e^{-11n/36}
                  \le \frac{3}{10}n^{-3/2}+2(4/5)^n .
$$
从 $n=257$ 求和小于 $0.038$，给出所用的 $R$ 上界。

## 两个接线点

在有限原格子图上另添两个自旋 $a,c$ 并用任意铁磁边接到原图，边可以是任意非负强度。以 $G^*$ 表示新图核。若从源支撑出发到第二层内的格点均满足
$$
                G^*_{ia},\ G^*_{ic}\le 1/12 ,
$$
且源点及其第一层没有直接连到这两个新点的边，则在新图上仍有 (1)。这里对支撑和层距用原图，$u$ 只取格点源，$v,g$ 可以含新点。表 $Q$ 改用新图计算。

确实对任意格点 $i,j$，
$$
        G^*_{ij}\le G_{ij}+G^*_{ia}G^*_{aj}+G^*_{ic}G^*_{cj}.
$$
连续两次用[单点横向核](../../embedding/association/port-sine.md)不超过删点后的自由核，再用该页的同汇点界及 Ginibre 即得。因此 (2) 中每处的 $m_i$ 至多增加 $3\beta_\chi\cdot2/144<1/40$，由 (3) 仍可应用 (2)。

[Ising 的球壳响应](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Wiring/Separator.lean#L27)需要从接线点本身走到直径可增长的分隔面。这里的接线结论只在受控的格点上开始两步转移，不能直接把接线点当成 $u$。
