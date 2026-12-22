# 在普通端点嵌套小壳消掉额外一粒子方向

**研究稿，待复核。** 在[中间位置上界](edge.md)的条件下，证明
$$
                      \boxed{\quad F(r)=\alpha^2 G(r)\quad(r>0).\quad} \tag{1}
$$
这里还用[去对角条件](window.md#格点的去对角)对每个固定的端点外壳成立。不同于[前一个小壳](pivot.md)，现在所有小壳都围绕一个磁端点，另在固定正距有一个实际时间标记。仅需一到三次时间，三次的同壳碰撞用截断避开。

## 两个不同普通端点

普通桥端点先用平滑非负联合概率密度混合，权记为 $\eta(a,b)$，有界紧支。全程按未归一的普通桥积分，记号 $\mathbb E$ 表示这个正积分。空间坐标平移至第一个端点 $a=0$，下文写 $b$ 表示第二端点的相对位置。分离核中下述公式对每一实际端点适用，最后按 $\eta$ 平均。取 $\nu$ 为任意非负光滑概率密度，支在不含 $0$ 的紧环区，选第二端点在离该环区和原点均有正距的更远处。

用 $dL(x)$ 表实际时间测度，极限计算中记 $\int f(x)dL(x)$ 为 $L(f)$。只需用其矩，从有限格点先作积分再取限。令
$$
      P=L\left(\frac{\nu(x)}{\alpha G_xG_{xb}}\right),\qquad
      W_s=L\left(\frac{\sigma_s(y)}{\alpha g_s}\right),
$$
这里 $\nu,\sigma_s$ 也表示密度，按[壳的规范](edge.md#来自中心时间取等的零方向)取 $g_s=\int G_y\,d\sigma_s(y)$。各固定 $s$ 下标记和端点支撑有正距。用一、二次公式得
$$
 \begin{aligned}
    \mathbb E P&=1,\\
    M_2(x,y;0,b)&=(G_xG_{yb}+G_yG_{xb}) F(|x-y|),\\
    \lim_{s\downarrow0}\mathbb E(P W_s)&=\int A(|x|)\,d\nu(x).
 \end{aligned}                                                       \tag{2}
$$
在最后一式，第一项除以 $g_s$ 后消失，第二项用 $F(|x-y|)\to F(|x|)$ 即得。

另有沿所选壳
$$
                       \mathbb E W_s^2\lesssim1 .                    \tag{3}
$$
确实，[局部球平均 (4)](star.md#小球上的界)及[中心的统一界](pivot.md#记号及统一界)也适用于半径 $c s$ 的归一球密度，$c$ 固定。对远处的固定非负磁窗 $h$，有 $C_{0y}(h,h)=F(|y|)p_0(h)p_y(h)\gtrsim F(|y|)$。因此
$$
                \int_{|y|\le 6s} F(|y|)dy\lesssim s^3 g_s .
$$
将 (2) 的第二式按两个壳积分，第一项用 $\int G_x d\sigma_s(x)=g_s$，对 $y$ 的积分用 $\|\sigma_s\|_\infty\lesssim s^{-3}$ 和刚才的球界，另一项相同。得 (3)。这里先在每个固定 $s$ 用去对角，再对 $s$ 一致估计。没有在 $\mathbb E(PW_s^2)$ 中积分可能不可积的 $K$。

## 不同小壳上的三次上界

定义
$$
                b_t=\iint b_0(y,z)\,d\lambda_t(y)d\nu(z).
$$
则有
$$
       \limsup_{s\downarrow0}\mathbb E(PW_sW_t)
                       \le b_t+o_{t\downarrow0}(1).                  \tag{4}
$$
取 $D=E_{11}-E_{22}$ 的张量场和第一色磁端。真实三次时间不超过全矩，因单独张量和三个实张量留在余图都给零，仅余两张量的非负项。由[颜色式 (2)](color.md#前三阶的颜色形状)极化并用[两外腿的因子化 (1)](edge.md)，全矩是
$$
 \begin{aligned}
    &\alpha^3\sum_{(i,j,l)}
                G_iG_{ij}G_{jl}G_{lb}\,b_j(i,l)
         +\tfrac12\sum_i\alpha G_iG_{ib}K_{jl},
                  \qquad \{i,j,l\}=\{x,y,z\}.
 \end{aligned}                                                       \tag{5}
$$
首和为六个有序排列，后一和对三个 $i$ 各一次。这里 $x$ 取 $\nu$，$y,z$ 分别取内壳 $s$ 和外壳 $t$。式 (5) 包含的 $b_j$ 只是张量位置系数，不读磁端。

先固定 $t$，让 $s\downarrow0$。以 $G_y$ 起始的项以外均趋零，因为其余几何在固定紧分离区，$g_s\to\infty$。第二和中余下的一项在除以 $g_t$ 后为 $O(1/g_t)$。首和中 $y,x,z$ 的项也是 $O(1/g_t)$。这里 $b_x(y,z)$ 在 $y,z$ 同趋 $0$ 时仍有一致上界，由[源比 (3)](star.md#不需要高次时钟公式)取 $n=2$，两外点均远离中间点 $x$，再用 (1) 型因子化。只剩次序 $y,z,x$，其极限贡献为
$$
       \iint \frac{G_{zx}}{G_x}\,
                     b_z(0,x)\,d\lambda_t(z)d\nu(x).
$$
改变量 $x'=x-z$，$b_z(0,x)=b_0(-z,x')$。$\lambda_t$ 对中心反射不变。平移后的密度和 $G$ 比值的改变量至多 $O(t)$ 乘包住全部平移的一张光滑紧环窗。由[端部上界后的绝对积分](edge.md#来自中心时间取等的零方向)，此替换代价为 $O(t)$。故得到 (4)。

## 截断中心的一枚时间

在[中心取等子列](edge.md#来自中心时间取等的零方向)上再依 (4) 逐次选壳，使对 $i>j$，
$$
      \mathbb E(PW_{s_i}W_{s_j})\le b_{s_j}+\epsilon_j+1/i,
                                      \qquad\epsilon_j\longrightarrow0 .
$$
取极限时可以只用上极限。设 $\bar W_n=n^{-1}\sum_{i=1}^n W_{s_i}$，$P_H=P\wedge H$。对固定 $H$，用 Cauchy 及 (3)，在极限下有
$$
 \begin{aligned}
      (\mathbb E(P_H\bar W_n))^2
       &\le \mathbb E(P_H)\mathbb E(P_H\bar W_n^2)\\
       &\le O(H/n)+
            \frac2{n^2}\sum_{i>j}\big(b_{s_j}+\epsilon_j+1/i\big).
 \end{aligned}
$$
$P$ 的二次矩尾一致小，因为其支撑固定且远离两端，[分格条件](window.md#格点的去对角)给某个更高矩的一致界。结合 $\mathbb E\bar W_n^2\lesssim1$，左边换回 $P$ 的误差随 $H\to\infty$ 一致消失。上述写法也可完全在有限格点上用，固定 $H,n$ 先取格距上极限并在左边用未截断读数减统一尾误差。这样不需要先构造路径极限。

由[交叉上界 (4)](edge.md#来自中心时间取等的零方向)有 $\limsup_n n^{-1}\sum_{j\le n} b_{s_j}\le\int A\,d\nu$，所以按 $2(n-j)/n^2$ 的加权上极限也不超过此值。确实这是前缀和再取一次平均。先送 $n\to\infty$，再送 $H\to\infty$，由 (2) 得
$$
                        \left(\int A\,d\nu\right)^2\le\int A\,d\nu .
$$
而 $A\ge1$，$\nu$ 可任取，故 $A\equiv1$。这就证明 (1)。
